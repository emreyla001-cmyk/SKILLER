---
name: skill-report-generator
description: "ReportGenerator: olcum loglari ve tarama cikislarindan yapilandirilmis denetim/rapor ureten beceri; dosya metrikleri, fonksiyon tanimlari ve dogrulama durumunu markdown raporuna toplar."
---

# Skill: ReportGenerator

**Name**: `ReportGenerator`
**Description**: Simple skill that produces a structured audit/report based on existing measurement logs and auxiliary scan outputs. It aggregates file‑metric tables, function‑definition tables, and verification status into a markdown report. Future extensions can add custom sections, filtering, or export formats.

## Usage
- Invoke the skill with a brief prompt, e.g.:
  ```
  Generate a KOR V8.30 audit summary using the latest measurement log.
  ```
- The skill reads the artefacts in the current conversation’s artifact directory (`measure_full_safe_rollback_output.log`, `quick_error_scan_output.txt`, `KOR_V8_30_audit_report_tr.md`).
- It assembles a concise report and returns it as markdown.

## Implementation notes
- No external dependencies; operates read‑only on existing files.
- Designed to be extended with additional data sources or output formats.

**Future work**: Add parameters for selecting specific files, output formats (HTML, PDF), and integration with CI pipelines.
