---
name: youtube-content
description: "YouTube transcripts to summaries, threads, blogs. | Birleştirilen tetikleyici: Read RSS, Atom, JSON feeds; discover feeds behind a page."
version: 1.0.0
author: Teknium (teknium1), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [YouTube, Video, Transcripts, Media]
    related_skills: []
---

# YouTube Content Tool

## When to use

Use when the user shares a YouTube URL or video link, asks to summarize a video, requests a transcript, or wants to extract and reformat content from any YouTube video. Transforms transcripts into structured content (chapters, summaries, threads, blog posts).

Extract transcripts from YouTube videos and convert them into useful formats.

## Setup

Use `terminal` with the Python from a PM-prepared Hermes source checkout. The
`youtube` extra declares the helper's dependency; do not install packages into
Hermes with raw pip or project-discovering `uv run`.

From that checkout, first follow the isolated development-home setup in
[Package Management](https://hermes-agent.nousresearch.com/docs/reference/package-management#developer-workflow),
then prepare the extra and reactivate before running the helper:

```bash
source ./activate
python -c "import pm; pm.sync_venv(['youtube'], explicit=True)"
source ./activate
python -c "import youtube_transcript_api; print(youtube_transcript_api.__file__)"
```

On Windows, use `. .\activate.ps1` instead of `source ./activate`. If the terminal
runs on a different host or in a sandbox, use an explicitly isolated helper
environment there, not the agent's production environment. Run every command
below with the interpreter whose import check succeeded.

## Helper Script

`SKILL_DIR` is the directory containing this SKILL.md file. The script accepts any standard YouTube URL format, short links (youtu.be), shorts, embeds, live links, or a raw 11-character video ID.

```bash
# JSON output with metadata
python SKILL_DIR/scripts/fetch_transcript.py "https://youtube.com/watch?v=VIDEO_ID"

# Plain text (good for piping into further processing)
python SKILL_DIR/scripts/fetch_transcript.py "URL" --text-only

# With timestamps
python SKILL_DIR/scripts/fetch_transcript.py "URL" --timestamps

# Specific language with fallback chain
python SKILL_DIR/scripts/fetch_transcript.py "URL" --language tr,en
```

## Output Formats

After fetching the transcript, format it based on what the user asks for:

- **Chapters**: Group by topic shifts, output timestamped chapter list
- **Summary**: Concise 5-10 sentence overview of the entire video
- **Chapter summaries**: Chapters with a short paragraph summary for each
- **Thread**: Twitter/X thread format — numbered posts, each under 280 chars
- **Blog post**: Full article with title, sections, and key takeaways
- **Quotes**: Notable quotes with timestamps

### Example — Chapters Output

```
00:00 Introduction — host opens with the problem statement
03:45 Background — prior work and why existing solutions fall short
12:20 Core method — walkthrough of the proposed approach
24:10 Results — benchmark comparisons and key takeaways
31:55 Q&A — audience questions on scalability and next steps
```

## Workflow

1. **Fetch** the transcript using `terminal` and the prepared Python with `--text-only --timestamps`.
2. **Validate**: confirm the output is non-empty and in the expected language. If empty, retry without `--language` to get any available transcript. If still empty, tell the user the video likely has transcripts disabled.
3. **Chunk if needed**: if the transcript exceeds ~50K characters, split into overlapping chunks (~40K with 2K overlap) and summarize each chunk before merging.
4. **Transform** into the requested output format. If the user did not specify a format, default to a summary.
5. **Verify**: re-read the transformed output to check for coherence, correct timestamps, and completeness before presenting.

## Error Handling

- **Transcript disabled**: tell the user; suggest they check if subtitles are available on the video page.
- **Private/unavailable video**: relay the error and ask the user to verify the URL.
- **No matching language**: retry without `--language` to fetch any available transcript, then note the actual language to the user.
- **Dependency missing**: repeat PM preparation and reactivation above, then verify the helper uses that Python. Do not repair the selected generation with pip.

## Birleştirilen kaynak: `rss-feeds`
> Önceki B/C becerisinden korunan benzersiz talimatlar ve tetikleyiciler.

# RSS Feeds Skill
Reads any RSS 2.0, RSS 1.0/RDF, Atom, or JSON Feed URL into a clean, date-sorted list of
entries, and discovers the feed behind an ordinary page URL (`<link rel="alternate">` or
the usual `/feed`, `/rss.xml`, `/atom.xml` paths). Standard library only, nothing to
install. It does not fetch full article bodies — pass an entry's link to `web_extract` for
- "What's new on <blog/site>", "latest releases of <GitHub repo>", "recent posts in
<subreddit>", "read this feed", "does this site have an RSS feed".
- Building a recurring digest with `cronjob_manage` (feeds are cheaper and more stable than
scraping the HTML front page every run). For a persistent read/unread database across
many feeds install the optional `blogwatcher` skill; this skill is the zero-install read.
- Anything where a structured list of `title / link / date / author / summary` beats a
rendered page: podcasts, changelogs, YouTube channels, newsrooms, forum categories.
## Prerequisites
None. Python 3.10+, network access to the feed host.
## How to Run
Run through `terminal` with the skill-relative script path:
python3 scripts/feed.py read https://hnrss.org/frontpage --limit 10
python3 scripts/feed.py read https://simonwillison.net/            # page URL → discovers the feed
python3 scripts/feed.py read URL --since 2026-09-01 --json          # only newer entries, machine-readable
python3 scripts/feed.py discover https://example.com/               # list candidate feed URLs
## Quick Reference
| Source | Feed URL pattern |
| GitHub releases / commits / tags | `https://github.com/OWNER/REPO/releases.atom`, `…/commits/BRANCH.atom`, `…/tags.atom` |
| Subreddit / Reddit search | `https://www.reddit.com/r/NAME/.rss`, `https://www.reddit.com/search.rss?q=…` (1 req/min anon; see `reddit-reading`) |
| YouTube channel | `https://www.youtube.com/feeds/videos.xml?channel_id=UC…` |
| Hacker News | `https://hnrss.org/frontpage`, `https://hnrss.org/newest?q=TERM` |
| arXiv category | `https://rss.arxiv.org/rss/cs.CL` |
| Substack / Medium / WordPress / Ghost | `SITE/feed`, `medium.com/feed/@user`, `SITE/rss/` |
| Podcasts | the show's RSS URL from its hosting page (`discover` finds it) |
Output fields per entry: `title`, `link`, `published` (UTC ISO 8601), `author`, `summary`
(HTML stripped, ≤ 2000 chars). Entries are sorted newest-first.
## Procedure
① If you only have a site URL, run `read` on it directly; the script discovers the feed
and reports which URL it used (`discovered_from`). Use `discover` when you want to choose
between several advertised feeds (comments feed vs posts feed, per-category feeds).
② Bound the request: `--limit` for "latest N", `--since YYYY-MM-DD` for "since last
check". For a cron digest persist the last-seen `published` value and pass it as
`--since` next run.
③ For full text, hand the entry `link` to `web_extract`; feed summaries are frequently
truncated or the first paragraph only.
④ Cite the entry `link`, not the feed URL, when the result feeds a report
(`grounded-citations`).
- A 200 response with HTML means the URL is a page, not a feed; the script falls through
to discovery automatically, but a site with no `<link rel="alternate">` and none of the
common paths reports `no feed found` — check the site's footer or `/sitemap.xml` before
concluding there is none.
- Reddit feeds share Reddit's anonymous throttle (about one request per minute per IP).
Chain them through `reddit-reading`, which waits out the window, when you need more
than one Reddit call.
- Dates: RSS `pubDate` is RFC 822 and Atom uses ISO 8601; the script normalises both to
