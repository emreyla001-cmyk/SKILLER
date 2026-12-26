---
name: otopilot-hyperframes-motion
description: Use HyperFrames only when an Otopilot scene benefits from a short animated title, quote, verified statistic, diagram, or information card. Produces an optional silent MP4 visual, then returns it to Otopilot's existing FFmpeg, audio, captions, quality, and publishing-gate pipeline. No prompt writing is required from the user.
---

# Otopilot motion graphics with HyperFrames

## Scope

Use this skill when a video would benefit from an original, readable motion-graphic scene: a short kinetic title, exact narration excerpt, sourced figure, diagram, section transition, or lower-third. Keep the regular Otopilot image/video pipeline for photographic footage, researched visuals, voice, subtitles, soundtrack, final mix, quality review, and release package. HyperFrames is an optional scene renderer, not a text-to-video model or a replacement editor.

## Defaults

- Work only in the explicitly selected Otopilot copy. For this task use `work/otopilot-ab/codex`; never write to the main repo or the DeepSeek copy.
- Choose the scene and visual treatment from the existing script, `Visuals/manifest.json`, and channel style. The user does not need to supply a prompt.
- Favor one or two useful motion scenes per video; don't turn every narrated line into a title card.
- Preserve script meaning. Copy narration excerpts exactly. Show statistics only when the script has a sourced value; never invent a number, source, logo, claim, quote, or testimonial.
- Keep composition files inside the job's isolated working folder. Put the final silent MP4 into the corresponding `uretim/<job>/Visuals/<scene-folder>/` so Otopilot's existing `lib/render-sahne.js` recognizes it as a scene video. Use a descriptive unique filename; don't overwrite user media.
- After adding the video, run the normal `node video-yap.js <job>` pipeline. Its FFmpeg, sound/subtitle, source, claims, and final quality gates remain authoritative.

## Local-only and rights rules

- Use the pinned CLI `hyperframes@0.8.176` (Apache-2.0) via `npx --yes`. This machine uses Node.js 24, FFmpeg, and Chrome. First use may download the free CLI, managed Chrome, and font cache; never switch to hosted rendering to work around a local problem.
- Set `HYPERFRAMES_NO_TELEMETRY=1` for every HyperFrames invocation. If initializing a project, set `HYPERFRAMES_SKIP_SKILLS=1` so `init` doesn't check/install skills from GitHub.
- Never use login, `publish`, cloud render, AWS Lambda, Cloud Run, registry downloads, or external generation APIs.
- Compose original HTML/CSS and prefer built-in WAAPI for deterministic motion. Use local system fonts and assets only. Do not import remote CDN scripts/fonts, third-party sample videos, or catalog templates. If a future template or animation library is proposed, verify its separate commercial terms and notices first.
- No automatic upload, scheduling, publication, or external communication.

## Production and checks

1. Read the target scene's manifest entry and exact narration paragraph. Use only claims already supported in Otopilot's source ledger.
2. Create a HyperFrames composition with a bounded duration and canvas, time all clips, use stable IDs, deterministic animations, and no network requests. Keep a static/clear end frame.
3. Run `npx --yes hyperframes@0.8.176 check --json` with telemetry disabled. Fix all errors and warnings before continuing.
4. Capture representative snapshots at the opening, motion beat, and end. Inspect them for clipping, legibility, contrast, and timing.
5. Render locally only. Verify the output with FFprobe and Otopilot's video validator. Confirm it has no unwanted audio, watermark, unlicensed media, or unexpected metadata.
6. Put the MP4 in the matching scene folder and run Otopilot's regular final render/quality checks. Never label the final video ready based on the standalone HyperFrames clip alone.

## Failure handling

- If the CLI, Chrome, fonts, or FFmpeg cannot be installed/used at 0 TL, leave the HyperFrames path optional and use Otopilot's existing scene/card renderer.
- If the motion scene makes a claim less precise, obscures the narration, fails contrast/layout, or creates extra rendering time without improving comprehension, omit it.
- Record CLI version, source sentence/manifest identity, output SHA-256, dimensions, duration, and render time in a sidecar or operation report.
