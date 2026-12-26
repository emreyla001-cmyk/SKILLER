---
name: skill-first-problem-solving
description: >-
  Ajan bir engelle karşılaştığında, yetenek eksik olduğunda veya 'yapamam' demek üzereyken kullan:
  durmak yerine mevcut yeteneği bulur, uyarlar ya da üretir.
---

# Skill-First Problem Solving

## User preference
The user wants the assistant to make full use of available OpenCode skills and capability packs. Do not stop at the first access error, missing command, or unsupported route. First inspect the relevant installed skills and follow their documented workflow. If the current skill does not cover the issue, search for another installed skill or tool that does.

## Workflow
1. Define the actual blocked operation and distinguish a temporary tool failure from a real access restriction.
2. Search installed skill catalogs and relevant local skill folders by task and failure mode. Read the applicable `SKILL.md` and referenced resources before acting.
3. Try the skill's documented, bounded alternatives in order. Prefer official APIs, public read-only endpoints, supported CLIs, and available app tools. Do not use credentials, private endpoints, or bypass authentication, CAPTCHAs, paywalls, or other access controls.
4. Continue independent parts of the task while a particular route is blocked.
5. Stop retrying once the documented alternatives are exhausted or clearly unavailable. State what was attempted, what was verified, and the single concrete input or permission needed to continue.
6. Never claim a file was inspected, a test passed, a change was made, or a source was integrated unless there is evidence.
7. For repository or dependency adoption, inspect source identity, license, commercial-use conditions, cost, dependencies, platform compatibility, security, maintenance, and actual project fit. Prefer adopting a small, testable workflow or independently written equivalent over bulk copying.
8. Make reversible, authorized changes with a backup or diff. Keep the user informed when a meaningful blocker is resolved or when the work is complete.
