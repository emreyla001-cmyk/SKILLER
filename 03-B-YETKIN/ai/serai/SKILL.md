---
name: serai
description: serai alanındaki tüm alt görevler; hangi alt skill'in okunacağını seçmek için bu dosyayı kullan.
---

# serai

Alt görevler `references/` altında. Göreve uygun olanı oku.

| Alt skill | Açıklama |
|---|---|
| `references/serai-agent-bootstrap` | Router for every Serai-governed session. Load FIRST in any Serai-wired repo (`.serai/config.json` exists, or CLAUDE.md/AGENTS.md/cursor rules mention Serai): it names the session contract (one-call `s |
| `references/serai-approvals` | Request and resolve Serai approval gates. Use on a `needs_approval` decision, before gated external/destructive/write calls, or when the user approves, denies, or asks what's pending sign-off. Approva |
| `references/serai-codex-fleet` | Spawning and steering Codex delegate lanes — the `codex exec` recipe, locked model/reasoning/sandbox defaults, conductor launch/attend/halt, lane claims, watch and answer. Load when delegating work to |
| `references/serai-delegation` | Hub-mediated orchestrator/delegate dialogue (ADR delegation-bridge.v1) — ask/answer with TTL defaults, acknowledged guidance, progress notes, blocking watch, lane claims, the delegation brief. Use whe |
| `references/serai-documents` | Create, search, line-edit, restore, and archive Serai documents (PRDs, ADRs, specs, runbooks, briefs, notes) in the hub's revision-tracked store. Use for doc lookup by title/content, line-precise edit |
| `references/serai-encryption-vault` | Inspect Serai's encryption posture and encrypt/decrypt payloads through the hub vault. Use when handling sensitive values or pasted secrets (API keys, OAuth tokens, .env lines, pems): store vault:// r |
| `references/serai-extensions-mcp` | Install and govern Serai extensions, MCP server connections, Composio connectors, and the ACP bridge. Use to add/register MCP servers, connect SaaS connectors (GitHub, Slack, Notion), browse the exten |
| `references/serai-goals` | Operate Serai's Goal context lens — named, versioned retrieval/surfacing profiles that bias the context frame for a task. Use for goals/OKRs/milestones, session focus ("this work is about X"), or link |
| `references/serai-handoffs` | Move work and resources across Serai seats, crews, and surfaces; share, promote, and credit resources; watch live activity in the war room. Use for handoffs, crew/workspace shares, policy-gated promot |
| `references/serai-memory` | Record, retrieve, and bootstrap durable Serai memory via the mem0 provider. Use for stable facts, preferences, decisions, repo gotchas ("remember this"), session-start mem0 bootstrap, first-run offloa |
| `references/serai-omp-fleet` | Oh My Pi (omp) delegate lanes instead of codex exec — codex-only provider lock (never OpenRouter), astra-decides/luna-reads model split, the omp -p spawn recipe, in-process subagent fan-out, hub --spa |
| `references/serai-projects-and-workspaces` | Operate Serai workspaces, projects, members, seats, agent identities, and hub tokens. Use for project/workspace switching or renames, member invites and role changes, agent bindings and revocations, t |
| `references/serai-receipts-versioning` | Inspect Serai's receipt audit trail and operate the version ledger / checkpoint rollback path. Use for "what happened / what changed" audit questions, checkpoints and rollbacks, harness reports, compa |
| `references/serai-skill-forge` | Create or update receipt-backed Serai skills from durable agent workflows. Use at the end of every Serai-governed session, after repeated tool sequences or integration/repo workflows, after recovering |
| `references/serai-souls-and-crew` | Load and evolve Serai persona continuity (Soul) and operating-on-behalf-of context (Crew / seat profiles). Use when tone or persona feels off or was lost to compaction, when the agent identifies itsel |
| `references/serai-tools-and-policy` | Discover, invoke, and govern Serai tools and recipes through the hub's Cedar policy engine. Use for "what tools can I use", allow/block/needs_approval questions, governed external calls (GitHub, Slack |
| `references/serai-triggers-events` | Register Serai triggers (webhooks, scheduled fires, code-managed triggers) and inspect inbound events. Use for "set up a webhook", "fire when X happens", recurring schedules, "what fired recently", or |
| `references/serai-workflows` | Operate Serai workflow runs, delegated subtasks, schedules, and diagnostics bundles. Use for starting/finishing/cancelling runs, run timelines, delegating to other agents, recurring schedules, and "wh |
| `references/serai-worklog` | Use when a durable Serai decision, milestone, or direction change should be logged or read through the cross-agent worklog. |