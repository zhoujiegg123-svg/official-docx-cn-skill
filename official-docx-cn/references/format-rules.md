# Official DOCX CN Rules

## Scope

These are the default rules for this skill's formal Chinese Word output.

They are based on common Chinese formal-document conventions and the project's chosen formatting preferences. Treat them as the project standard unless the user explicitly asks for a different template.

## Page Setup

- Paper: A4
- Top margin: `3.7 cm`
- Bottom margin: `3.5 cm`
- Left margin: `2.8 cm`
- Right margin: `2.6 cm`
- Body line spacing: fixed `28 pt`
- Paragraph spacing before/after: `0 pt`

## Font Rules

- Main title: `方正小标宋_GBK`
- Second-level headings: `方正黑体_GBK`
- Third-level heading lead-ins: `方正楷体_GBK`
- Body text: `方正仿宋_GBK`
- Latin letters and digits: `Times New Roman`

If the preferred fonts are not available, the document may fall back to locally available fonts and the layout may differ slightly.

## Page Numbers

- Use odd/even different footers
- Odd pages: right-aligned
- Even pages: left-aligned
- Style: `— PAGE —`

## Source Structure Mapping

### Markdown input

Expected input:

- `# 标题`
- `## 署名` or `## 日期` for the first second-level line when it is a name/date line
- `## 一、二级标题`
- body paragraphs as plain text

### DOCX input

For `.docx` inputs, the current strategy is reconstruction rather than style repair:

- read non-empty paragraphs in order
- classify them using text patterns
- regenerate a fresh formal-style document

Default DOCX heuristics:

- first non-empty paragraph => main title
- next short name-like or date-like paragraph => author/signature/date line
- `一、……` => second-level heading
- `一是……` => third-level heading or heading+body mixed paragraph
- other paragraphs => body

## Classification Rules

### Main Title

- Source pattern: first `# ` heading
- Render centered
- If an author/signature line follows immediately, do not add a blank line between title and author

### Author/Signature/Date Line

- Source pattern: first `## ` heading immediately below the main title when it represents a name or date
- Common date patterns include `2026年3月12日` and `（2026年3月12日）`
- Render centered
- Keep one blank line after the author/signature/date line before the body starts

### Second-Level Headings

- Source pattern: `## 一、……`, `## 二、……` and similar
- Render as a standalone paragraph
- First-line indent is preserved per current house style

### Third-Level Lead-ins

Common pattern:

`一是在……方面。后面正文继续写。`

Render as one paragraph with mixed runs:

- `一是在……方面。` => third-level heading lead-in style
- `后面正文继续写。` => body style

Fallback:

- If a paragraph begins with `一是 / 二是 / 三是 ...` but cannot be split reliably, render the whole paragraph as a third-level item and inspect manually if needed.

## Editing Strategy

When the user reports a defect:

- first determine whether the problem is source classification or rendering
- prefer changing the bundled script
- avoid manual one-off restyling unless the user asks for a single emergency deliverable

