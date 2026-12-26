---
name: prompt2video-preflight
description: >-
  Prompt2Video or Otopilot requests where a natural-language brief must become
  a grounded, production-ready video plan. Checks the available pipeline and
  providers, maps scenes and assets, estimates spend, and presents a review gate
  before generation. Use before creating or generating a video; do not use for
  editing an existing cut or for post-render quality review.
---

# Prompt2Video production preflight

Turn a video brief into a reviewable plan before assets are generated. The
preflight prevents the agent from promising unavailable capabilities, spending
without an approved budget, or producing a polished video whose scenes do not
deliver the brief.

This is a planning and approval workflow. It does not start automatically, run
paid generation, or publish anything. A user request to plan a video does not
authorize generation or publication. Follow project-local instructions and the
user's current brief where they are more specific.

## When to use

- A prompt is expected to produce a new video, short, trailer, explainer, or
  sequence of generated clips.
- The project needs a scene plan, provider choice, cost estimate, or approval
  checkpoint before production.
- A reference video is provided as inspiration for a new, original work.

Do not use this skill to edit existing footage. For reference-video inspection,
load `video-analiz`; for edit design, load `video-storytelling` or
`short-form-edit` as appropriate. Use the project’s existing render and audio
skills after a production plan is approved.

## Preflight workflow

### 1. Establish the brief and constraints

Read the active project instructions and the relevant source files before
planning. Record the requested audience, purpose, language, duration, aspect
ratio, tone, delivery format, must-include items, exclusions, and success
criteria. Keep unknowns visible; make reasonable assumptions only when they do
not alter the user's intent.

For the Otopilot / Prompt2Video project, carry these constraints into every
relevant plan:

- Keep auto-start disabled. Do not start production on app launch or simply
  because a brief has been saved.
- Do not publish automatically. A rendered file is a draft until the user
  explicitly approves publication.
- Exclude Katie Zacharia from prompts, scripts, likenesses, voice, examples, and
  generated or sourced assets.
- Preserve MOAB / Jailer 2 content and behavior. Do not remove or rewrite it as
  part of unrelated video work.

### 2. Verify the capability envelope

Inspect the project’s configured tools and provider documentation. Verify the
specific capability needed for each planned asset: text-to-video,
image-to-video, image generation, speech, music, stock footage, and rendering.
Check that local tools are installed and configured before claiming they are
available. Check whether a provider is local, free with a current quota, or
metered. Never print, copy, or include secret values in the plan or logs.

If a provider, model, quota, price, or API capability cannot be verified, label
it unknown and offer a verified fallback. Do not infer availability from a
repository example or from a remembered model list.

Prefer an available local or genuinely free route when it meets the brief. A
free account may still have limits, data-use terms, or queue delays; disclose
the relevant constraint. Do not add dependencies or install a separate video
production system just to complete the preflight.

### 3. Select a production route

Choose the smallest route that can meet the delivery promise. Consider existing
footage, properly licensed stock or public-domain sources, generated stills,
generated motion, and local animation. State which elements are real footage,
generated, or designed. Keep source URLs, license or usage notes, attribution
requirements, and asset identifiers with the plan.

When the user supplies a reference, use `video-analiz` to inspect it and record
observable mechanisms such as pacing, shot scale, hook structure, and tone.
Separate observation from interpretation. Carry over only abstract creative
principles; write original narration, prompts, compositions, and branding. Do
not reproduce distinctive text, logos, characters, or a creator's voice.

Present two or three meaningfully different concepts when the brief leaves the
creative direction open. Each concept must have a distinct visual approach,
not just a different title or color palette. If the user has already chosen a
clear direction, do not create needless alternatives.

### 4. Build a scene and asset ledger

For the recommended concept, prepare a scene-by-scene ledger with:

| Field | Record |
|---|---|
| Scene and duration | Order, approximate seconds, and total runtime |
| Story purpose | What the viewer learns, feels, or expects |
| Narration / on-screen text | Draft copy or an explicit no-text note |
| Visual source | User footage, licensed footage, generated image/video, or designed motion |
| Generation brief | Subject, action, setting, camera, continuity anchors, and exclusions |
| Acceptance check | What must be visible or true for the asset to be usable |
| Provenance | Source URL, license note, provider/model, or user-supplied path |

Check that scene durations add up to the requested runtime, every scene serves
the brief, and each required claim has a credible visual or source. Flag
unverified factual claims and do not fabricate evidence, people, quotes, or
product behavior.

### 5. Estimate spend before generation

Use current provider pricing and the planned number and duration of jobs. Show
the estimate by asset type and include expected retries, audio, rendering, and
any relevant taxes or credit usage when those are documented. Mark an estimate
as a range when provider pricing or generation outcomes vary. If pricing cannot
be verified, say “unknown” and do not make a paid request.

Offer a lower-cost route when practical, and state its quality or capability
trade-off. Set a proposed maximum spend. Do not treat a free tier as unlimited.

### 6. Present the approval gate

Show the brief summary, assumptions, selected route, scene ledger, source and
license notes, capability gaps, cost range, proposed spend limit, and delivery
checks. Ask the user to approve or revise the plan before external paid
generation or publication. Do not proceed on silence, a saved prompt, or an
earlier approval for a different concept or budget.

If the user approves only the plan, stop at the plan. If they approve
production, carry forward the approved concept, provider, budget ceiling, and
scope without silently expanding them. Pause again if a required provider is
unavailable, the cost would exceed the approved limit, or the plan needs a
material change.

## Handoff and completion

After approval, use the relevant existing project skills for script/story
development, composition, editing, and sound. Preserve the approved scene
ledger and provenance in the project. The final render must be reviewed using
the project's existing video quality workflow before it is described as
complete. Keep the output as a draft unless the user separately authorizes
publication.

## Source and adaptation note

This workflow is an independent synthesis of general production-planning
principles. OpenMontage was consulted as a reference for capability-aware
planning, budget visibility, and explicit creative approval checkpoints; no
source code or skill text was copied.

- Reference repository: https://github.com/calesthio/OpenMontage
- Repository license shown by GitHub: GNU AGPL v3.0
- Project README: https://github.com/calesthio/OpenMontage#readme
- OpenCode skill format: https://opencode.ai/docs/skills/
