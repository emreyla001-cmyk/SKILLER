---
name: aider-architect-editor-pattern
description: >-
  Aider'dan türetilen Mimar-Düzenleyici ikili model deseni: karmaşık mimari değişikliklerde yüksek
  akıl yürütmeli planlama modelini, hızlı kod yazma modelinden SEARCH/REPLACE bloklarıyla ayırır.
  Eşli programlama ve büyük refactor işlerinde kullan.
---

# Architect-Editor Dual Model Pattern

## Overview
Derived from Aider's pair programming architecture. Separates complex software changes into two distinct phases:
1. **Architect Phase**: A high-reasoning LLM analyzes requirements, inspects symbol graphs, and formulates a step-by-step modification plan.
2. **Editor Phase**: A fast LLM converts the architectural plan into atomic, precise code edits using SEARCH/REPLACE diff blocks.

---

## Workflow

### 1. Architect Phase (Planning)
- Analyze user prompt and codebase AST symbol graph.
- Define exact list of target files and lines to modify.
- Output explicit refactoring blueprint before writing code.

### 2. Editor Phase (Execution)
- Generate SEARCH/REPLACE diff blocks formatted as:
```python
<<<<<<< SEARCH
def old_function():
    pass
=======
def new_function():
    return True
>>>>>>> REPLACE
```
- Apply changes atomically to target files.
- Run tests and verify zero syntax errors.
