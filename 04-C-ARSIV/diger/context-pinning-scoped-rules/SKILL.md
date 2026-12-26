---
name: context-pinning-scoped-rules
description: >-
  Bağlam bütçesi optimizasyonu, glob tabanlı kapsamlı kural enjeksiyonu (.cursor/rules/*.mdc) ve
  bağlam sabitleme. Büyük depoların sistem istemini token sınırını aşmadan yönetmek için kullan.
---

# Context Pinning & Scoped Rules Engine

## Overview
Derived from Cursor `.cursor/rules/*.mdc` and Windsurf Context Pinning. Prevents prompt bloat by injecting workspace rules dynamically only when editing matching file types or modules.

---

## MDC Rule Format (.cursor/rules/*.mdc)

```yaml
---
description: "TypeScript & React Query conventions"
globs: "src/components/**/*.tsx,src/hooks/**/*.ts"
alwaysApply: false
---

# Rule Guidelines
1. Use React Query useQuery / useMutation hooks for API calls.
2. Prevent inline styling; use Tailwind CSS utility classes.
```

---

## Context Pinning Protocol
1. **Pinning Critical Files**: Keep high-priority files (e.g. database schema, API router, core system prompt) pinned in memory.
2. **Dynamic Unloading**: Exclude rule files when working outside their declared `globs` path matcher.
