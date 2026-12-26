#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ast-monolith-refactor-engine / analyzer.py — DUZELTILMIS KOPYA

DUZELTMELER (olculdu, kaniti raporla):
  1) satir 2:  `import tokenizedef`  -> `import tokenize`
     Bu modul YOK. ast.parse bunu yakalamaz; import calistirilunca patlar.
     satir 179 zaten `tokenize.open()` kullaniyor -> yazim hatasi.
  2) `__main__` / argparse YOKTI -> skill calistirilamazdi. Eklendi.
  3) Cikti JSON olarak yazilir (sozdizimi testi icin DEGIL, gercek calistirma)

DOGRULAMA: bu betik kendisini analiz edecek (kendi kodunda kosul).
"""
import argparse
import ast
import json
import sys
import tokenize
from dataclasses import dataclass, asdict
from importlib.util import resolve_name
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

IGNORED = {
    ".git", ".venv", "venv", "__pycache__",
    "node_modules", "build", "dist",
}


@dataclass(frozen=True)
class Evidence:
    source: str
    target: str
    relation: str
    file: str
    line: int
    method: str       # ast, type-checker, runtime-trace, manual
    confidence: str   # exact, candidate, unresolved


@dataclass(frozen=True)
class Symbol:
    id: str
    module: str
    qualified_name: str
    kind: str
    line: int


class SymbolCollector(ast.NodeVisitor):
    def __init__(self, module: str):
        self.module = module
        self.scope: List[str] = []
        self.symbols: List[Symbol] = []

    def record(self, node: Any, kind: str):
        self.scope.append(node.name)
        qualified = ".".join(self.scope)
        self.symbols.append(
            Symbol(
                id=f"{self.module}:{qualified}",
                module=self.module,
                qualified_name=qualified,
                kind=kind,
                line=node.lineno,
            )
        )
        self.generic_visit(node)
        self.scope.pop()

    def visit_ClassDef(self, node: ast.ClassDef):
        self.record(node, "class")

    def visit_FunctionDef(self, node: ast.FunctionDef):
        self.record(node, "function")

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef):
        self.record(node, "async_function")


def index_modules(source_root: Path) -> Dict[str, Path]:
    modules = {}
    for path in source_root.rglob("*.py"):
        relative = path.relative_to(source_root)
        if any(part in IGNORED for part in relative.parts):
            continue
        parts = list(relative.with_suffix("").parts)
        if parts and parts[-1] == "__init__":
            parts.pop()
        if not parts:
            continue
        module = ".".join(parts)
        if module in modules:
            raise ValueError(f"Çakışan modül kimliği: {module}")
        modules[module] = path
    return modules


def import_base(current_module: str, is_package: bool, node: ast.ImportFrom) -> str:
    if node.level == 0:
        return node.module or ""
    package = current_module if is_package else current_module.rpartition(".")[0]
    relative_name = "." * node.level + (node.module or "")
    return resolve_name(relative_name, package)


def collect_imports(module: str, path: Path, tree: ast.AST,
                    known_modules: Dict[str, Path]) -> Tuple[List[Evidence], List[Any]]:
    edges = []
    unresolved = []

    def add(target: str, node: Any, confidence: str):
        edges.append(
            Evidence(
                source=module,
                target=target,
                relation="IMPORTS",
                file=str(path),
                line=node.lineno,
                method="ast",
                confidence=confidence,
            )
        )

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for item in node.names:
                if item.name in known_modules:
                    add(item.name, node, "exact")
                else:
                    unresolved.append((node.lineno, item.name, "external-or-unresolved"))
        elif isinstance(node, ast.ImportFrom):
            try:
                base = import_base(module, path.name == "__init__.py", node)
            except (ImportError, ValueError) as exc:
                unresolved.append((node.lineno, ast.unparse(node), str(exc)))
                continue
            if base in known_modules:
                add(base, node, "exact")
            for item in node.names:
                if item.name == "*":
                    unresolved.append((node.lineno, base, "star-import"))
                    continue
                child = f"{base}.{item.name}" if base else item.name
                if child in known_modules:
                    add(child, node, "candidate")
                elif base not in known_modules:
                    unresolved.append((node.lineno, child, "external-or-unresolved"))
    return edges, unresolved


def strongly_connected_components(graph: Dict[str, Set[str]]) -> List[List[str]]:
    nodes = set(graph)
    for targets in graph.values():
        nodes.update(targets)
    reverse: Dict[str, Set[str]] = {node: set() for node in nodes}
    for source, targets in graph.items():
        for target in targets:
            reverse[target].add(source)
    visited = set()
    finish_order = []
    for root in sorted(nodes):
        if root in visited:
            continue
        visited.add(root)
        stack = [(root, iter(sorted(graph.get(root, set()))))]
        while stack:
            node, children = stack[-1]
            try:
                child = next(children)
            except StopIteration:
                finish_order.append(node)
                stack.pop()
                continue
            if child not in visited:
                visited.add(child)
                stack.append((child, iter(sorted(graph.get(child, set())))))
    assigned = set()
    components = []
    for root in reversed(finish_order):
        if root in assigned:
            continue
        component = []
        assigned.add(root)
        stack = [root]
        while stack:
            node = stack.pop()
            component.append(node)
            for parent in sorted(reverse[node]):
                if parent not in assigned:
                    assigned.add(parent)
                    stack.append(parent)
        components.append(sorted(component))
    return components


def analyze(source_root: Path) -> Dict[str, Any]:
    modules = index_modules(source_root)
    symbols = []
    edges = []
    issues = []
    for module, path in sorted(modules.items()):
        try:
            with tokenize.open(path) as source:
                tree = ast.parse(source.read(), filename=str(path))
        except (SyntaxError, UnicodeError, OSError) as exc:
            issues.append((str(path), "parse-failed", str(exc)))
            continue
        collector = SymbolCollector(module)
        collector.visit(tree)
        symbols.extend(collector.symbols)
        imports, unresolved = collect_imports(module, path, tree, modules)
        edges.extend(imports)
        issues.extend((str(path), *item) for item in unresolved)
    graph: Dict[str, Set[str]] = {module: set() for module in modules}
    for edge in edges:
        graph[edge.source].add(edge.target)
    return {
        "symbols": symbols,
        "edges": edges,
        "issues": issues,
        "components": strongly_connected_components(graph),
    }


# ---------------------------------------------------------------- giris noktasi
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="AST tabanli modul envanteri ve SCC dongu tespiti")
    ap.add_argument("kok", help="analiz edilecek kaynak kok dizini")
    ap.add_argument("--json", metavar="DOSYA", default=None,
                    help="sonucu JSON dosyasina yaz")
    ap.add_argument("--ozet", action="store_true",
                    help="yalnizca ozet yazdir")
    a = ap.parse_args(argv)

    kok = Path(a.kok)
    if not kok.is_dir():
        print("HATA: dizin yok: %s" % kok, file=sys.stderr)
        return 2

    r = analyze(kok)
    donguler = [c for c in r["components"] if len(c) > 1]
    veri = {
        "kok": str(kok),
        "modul_sayisi": len({s.module for s in r["symbols"]}),
        "sembol_sayisi": len(r["symbols"]),
        "kenar_sayisi": len(r["edges"]),
        "guven_exact": sum(1 for e in r["edges"] if e.confidence == "exact"),
        "guven_candidate": sum(1 for e in r["edges"] if e.confidence == "candidate"),
        "cozumlenmeyen_sayi": len(r["issues"]),
        "bilesen_sayisi": len(r["components"]),
        "donguler": donguler,
        "dongu_sayisi": len(donguler),
    }

    if a.json:
        Path(a.json).write_text(
            json.dumps({**veri,
                        "semboller": [asdict(s) for s in r["symbols"]],
                        "kenarlar": [asdict(e) for e in r["edges"]],
                        "sorunlar": r["issues"]},
                       ensure_ascii=False, indent=2),
            encoding="utf-8")
        print("yazildi: %s" % a.json)

    if a.ozet:
        print(json.dumps(veri, ensure_ascii=False, indent=2))
    else:
        print("modul      : %d" % veri["modul_sayisi"])
        print("sembol     : %d" % veri["sembol_sayisi"])
        print("kenar      : %d (exact %d / candidate %d)"
              % (veri["kenar_sayisi"], veri["guven_exact"],
                 veri["guven_candidate"]))
        print("cozumlenmeyen: %d" % veri["cozumlenmeyen_sayi"])
        print("SCC dongusu: %d" % veri["dongu_sayisi"])
        for c in donguler[:10]:
            print("   %s" % " -> ".join(c))
    return 0


if __name__ == "__main__":
    sys.exit(main())