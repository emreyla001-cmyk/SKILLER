---
name: code-skeletonizer-ast-mapper
description: >-
  Tree-sitter ile sembol haritası çıkarır, PageRank ile sembol grafiğini puanlar ve kod iskeleti
  üretir. Büyük depolarda bağlam penceresini küçültmek için kullan.
---

# Code Skeletonizer & AST Mapper

## Overview
Derived from Aider's `repo-map` and Tree-sitter AST analysis. Extracts class, interface, and function signatures while stripping implementation bodies to reduce token consumption by 70-90% during architectural code reviews.

---

## Capabilities

### 1. Code Skeletonization
Converts code files into high-level AST structural skeletons:
```python
# Full Code -> Skeletonized Code
class UserAccountManager:
    def __init__(self, db_conn): ...
    def authenticate_user(self, username: str, password_hash: str) -> bool: ...
    def revoke_session(self, session_id: str) -> None: ...
```

### 2. PageRank Symbol Ranking
- Builds a reference graph of symbol definitions vs import/call usages across the repository.
- Computes PageRank scores to identify top 10% most critical entrypoints and core utility classes.
- Fits AST symbol maps dynamically within allocated token budgets (e.g., 1k-4k tokens).
