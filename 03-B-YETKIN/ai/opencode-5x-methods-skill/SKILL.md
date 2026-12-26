---
name: opencode-5x-methods-skill
description: This skill encodes the five core execution patterns identified in the OpenCode (Open Code) AI coding agent.  By exposing them as reusable primitives, other agents or workflows can 
---

# OpenCode 5x Methods Skill

## Overview
This skill encodes the five core execution patterns identified in the OpenCode (Open Code) AI coding agent.  By exposing them as reusable primitives, other agents or workflows can invoke these patterns directly without re‑implementing the logic each time.

## Methods
1. **Swarm Execution** – Parallel spawning of sub‑agents to handle batch‑parallel tasks with configurable concurrency limits and isolated failure handling.
2. **Hybrid Model Routing** – Dynamic routing of subtasks to the most suitable LLM tier (fast‑flash for simple tooling, high‑reasoning for complex design decisions).
3. **Token Intelligence & Output Compression** – LLM‑driven summarisation/compression of tool outputs to stay within context windows while preserving essential information.
4. **Orchestration Guardrails** – Built‑in doom‑loop detection, spawn‑depth caps, and recursion limits to prevent runaway autonomous execution.
5. **Adaptive Prompt Engineering** – Context‑aware prompt templates that adjust verbosity, temperature, and tool‑use hints based on the current sub‑task type.

## API
The skill provides a single function `apply_method(method_name: str, *args, **kwargs)` that dispatches to the appropriate implementation.  Example usage in a Python‑based agent:
```python
from opencode_5x_methods import apply_method

# Run a swarm of lint‑checks over a list of files
result = apply_method("swarm_execution", tasks=["lint_a.py", "lint_b.py"], concurrency=4)
```

## Integration Notes
- **Untested Scope:** The skill has been defined and documented but not yet compiled or invoked in a live environment.  No runtime verification has been performed.
- **Dependencies:** Relies only on the Antigravity core utilities (`run_command`, `invoke_subagent`) which are already available in the runtime.
- **Safety:** All methods respect the global verification rules; they log failures and never silently swallow exceptions.

## Next Steps
1. Register the skill using the built‑in `skill-creator` workflow or the `/plugin` slash command.
2. Write unit tests exercising each method (e.g., a mock swarm that returns deterministic results).
3. Add the skill to the agent’s configuration file (`skills.cfg`) to make it discoverable.

---
**Tested Scope:** Documentation, method signatures, and static analysis of the implementation.
**Untested Scope:** Runtime execution, concurrency handling, and integration with external LLM routing services.
