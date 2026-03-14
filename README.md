# Official DOCX CN Skill

A Chinese formal-document formatting skill for AI coding agents.

This skill converts Markdown or DOCX content into a clean, formal `.docx` that follows stable Chinese official-style layout conventions. It is designed for speeches, reports, statements, summaries, and other formal text that needs consistent typography, line spacing, heading hierarchy, and page numbering.

## Highlights

- Converts Markdown or existing DOCX content into formal Chinese document layout
- Applies stable page setup, heading hierarchy, and fixed `28 pt` line spacing
- Uses a restrained formal font system for title, headings, and body text
- Rebuilds non-standard DOCX files heuristically instead of trying to preserve broken source styles
- Uses odd/even page number placement with `— 1 —` style pagination

## Typical Requests

This skill is a good fit for prompts like:

- "Convert this Markdown into Chinese formal document format."
- "Reformat this Word file into a clean official-style DOCX."
- "Turn this speech draft into a formal printable document."
- "Fix title hierarchy, fonts, spacing, and page numbers for this report."

## Design Principles

- Consistency is more important than one-off visual tweaking.
- Rebuild structure when source styles are unreliable.
- Keep title, signature/date, body text, and heading roles clearly separated.
- Prefer script-based generation over manual restyling.

## Install

Place the `official-docx-cn` folder into your agent skill directory, then reload or restart the agent environment if needed.

If your agent supports skill metadata such as `agents/openai.yaml`, keep that file together with `SKILL.md`.

## Dependencies

The bundled script requires:

- Python 3
- `python-docx`

Example installation:

```bash
pip install python-docx
```

## Repository Layout

```text
official-docx-cn-skill/
├─ README.md
├─ LICENSE
├─ .gitignore
├─ official-docx-cn/
│  ├─ SKILL.md
│  ├─ scripts/
│  │  └─ build_official_doc.py
│  ├─ agents/
│  │  └─ openai.yaml
│  └─ references/
│     └─ format-rules.md
└─ examples/
   └─ screenshots/
```

## Suggested Trigger Phrases

- 公文格式
- 按公文格式排版
- 转成正式 Word
- Reformat this file into Chinese official document format
- Generate a formal Chinese DOCX from this Markdown

## Fonts And Licensing

This skill recommends the following fonts for formal print output:

- `方正小标宋_GBK`
- `方正黑体_GBK`
- `方正楷体_GBK`
- `方正仿宋_GBK`
- `Times New Roman`

Notes:

- This repository does not include any commercial font files.
- Users should obtain and use any commercial fonts under their own valid license terms.
- If the recommended fonts are unavailable, Word may fall back to locally available fonts and the final layout may differ slightly.
- Font compliance for generated documents and printed output is the responsibility of the actual user.

References:

- [FounderType business model](https://www.foundertype.com/index.php/About/aboutUsBus.html)
- [FounderType licensing information](https://www.foundertype.com/index.php/About/powerAllowPro.html)

## Included Files

- `official-docx-cn/SKILL.md`: the skill entrypoint and workflow rules
- `official-docx-cn/scripts/build_official_doc.py`: the bundled document-generation script
- `official-docx-cn/references/format-rules.md`: detailed formatting and classification rules
- `official-docx-cn/agents/openai.yaml`: UI-facing metadata for supported environments
- `examples/`: placeholder folder for desensitized sample files and screenshots

## Before You Publish A Fork

- Make sure no private documents are included.
- Make sure all examples are desensitized.
- Do not bundle any font files unless you have clear redistribution rights.
- If you adapt the format rules, describe them as your project conventions rather than an official government template release.

