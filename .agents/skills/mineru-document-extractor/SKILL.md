---
name: mineru-document-extractor
description: >
  使用 MinerU 将 PDF、扫描件、图片、Word、PowerPoint、Excel 和网页转换为 Markdown 或其他支持格式。
  用于文档文字提取、OCR、表格与公式识别、论文解析、批量转换和网页提取。
  通过当前工作区专用 CLI 入口执行，token 与输出仅保存在当前工作区。
---

# MinerU Document Extraction with mineru-open-api

Use the system-installed MinerU CLI through the workspace-specific wrapper to convert documents to Markdown and other formats.


## Installation and workspace isolation

Use the existing system `mineru-open-api` executable resolved from PATH. Do not install a workspace copy, modify the system executable, edit shell profiles, or use the bare CLI directly. Run from the project root. Examples assume a project installation. For other installations use the absolute script paths relative to this skill directory, keeping the project as the working directory:

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py version
```

The wrapper sets the CLI's HOME to the workspace root and ignores inherited MinerU token environment variables. Authentication is stored only at `.mineru/config.yaml`; `.mineru/` must be added to the project .gitignore before authentication. Never print or commit the token. Keep extraction outputs inside the workspace. Do not automatically install or upgrade the CLI.

Document extraction sends input content to the remote MinerU service. Explain this before processing sensitive documents and confirm the user's authorization when needed; do not promise server-side deletion or retention guarantees.

## Two MinerU extraction modes

| | MinerU `flash-extract` | MinerU `extract` |
|---|---|---|
| Token required | No | Yes (see Authentication) |
| Speed | Fast | Normal |
| Table recognition | Yes | Yes |
| Formula recognition | Yes | Yes |
| OCR | Yes | Yes |
| Output formats | Markdown only | md, html, latex, docx, json |
| Batch mode | No | Yes |
| Model selection | pipeline | vlm, pipeline, MinerU-HTML |
| File size limit | **10 MB** | Much higher |
| Page limit | **20 pages** | Much higher |


## Core MinerU workflow

1. **Start fast with MinerU** (no token): `python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract <file>` for quick Markdown conversion
2. **Need more from MinerU?** Create token at https://mineru.net/apiManage/token, run the hidden-input token helper below, then use `python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract` for multi-format output, VLM model, and batch processing
3. **Web pages with MinerU**: `python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py crawl <url>` to convert web content
4. **Check results**: output goes to stdout (default) or `-o` directory

## Authentication

Only required for `extract`, `crawl`, and task status queries. `flash-extract` does not need a token.

Get a token from the MinerU API token management page. In a normal terminal, run the hidden-input helper:

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/set-token.py
```

This passes the token through stdin to the system CLI via the workspace wrapper and saves it with owner-only permissions. Do not place tokens in command-line arguments, chat messages, SKILL.md, or global environment variables. Do not call the bare MinerU CLI for authentication, which would target the real home directory.

Use the workspace wrapper with `auth --show` for the masked token source. `auth --verify` validates token format only; it does not prove remote API authorization. Never silently replace or remove an existing token.

## Supported input formats

MinerU accepts a wide range of document formats:

| Format | MinerU `flash-extract` | MinerU `extract` |
|--------|:-:|:-:|
| PDF (`.pdf`) | Yes | Yes |
| Images (`.png`, `.jpg`, `.jpeg`, `.jp2`, `.webp`, `.gif`, `.bmp`) | Yes | Yes |
| Word (`.docx`) | Yes | Yes |
| Word (`.doc`) | No | Yes |
| PowerPoint (`.pptx`) | Yes | Yes |
| PowerPoint (`.ppt`) | No | Yes |
| Excel (`.xlsx`) | Yes | Yes |
| Excel (`.xls`) | No | Yes |
| HTML (`.html`) | No | Yes |
| URLs (remote files) | Yes | Yes |

MinerU `crawl` accepts any HTTP/HTTPS URL and extracts web page content to Markdown.

## MinerU flash-extract — Quick extraction (no token needed)

Fast, token-free MinerU document extraction. Outputs Markdown only. Limited to 10 MB / 20 pages per file.

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract report.pdf                     # MinerU Markdown to stdout
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract report.pdf -o ./out/           # Save to file
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract https://example.com/doc.pdf    # URL mode
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract report.pdf --language en       # Specify language
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py flash-extract report.pdf --pages 1-10        # Page range
```

Flags: `--output`/`-o` (output path), `--language` (default `ch`), `--pages` (page range), `--timeout` (default 300s in the installed CLI).

When MinerU flash-extract fails due to file limits (10 MB / 20 pages) or rate limiting (HTTP 429), suggest switching to MinerU `extract` with a token for higher limits.

## MinerU extract — Precision extraction (token required)

Convert documents to Markdown or other formats with MinerU's full capabilities: VLM-based layout analysis, multiple output formats, and batch mode.

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract report.pdf                         # MinerU Markdown to stdout
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract report.pdf -f html                 # MinerU HTML output
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract report.pdf -o ./out/ -f md,docx    # Multiple formats
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract *.pdf -o ./results/                # MinerU batch extract
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract https://example.com/doc.pdf        # Extract from URL
```

Flags: `--output`/`-o`, `--format`/`-f` (md/json/html/latex/docx), `--model` (vlm/pipeline/html), `--ocr`, `--formula`, `--table`, `--language`, `--pages`, `--timeout`, `--list`, `--concurrency`.

### MinerU model comparison: vlm vs pipeline

| | MinerU `vlm` | MinerU `pipeline` |
|---|---|---|
| Parsing accuracy | Higher — better at complex layouts | Standard |
| Hallucination risk | May produce hallucinated text in rare cases | Avoids generative text, but recognition errors remain possible |

Use MinerU `--model vlm` for complex formatting. Use MinerU `--model pipeline` to reduce generative-text risks; verify extracted text against the source.

## MinerU crawl — Web page extraction (token required)

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py crawl https://example.com/article              # MinerU Markdown to stdout
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py crawl https://example.com/article -o ./out/    # Save to file
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py crawl url1 url2 -o ./pages/                    # MinerU batch crawl
```

Flags: `--output`/`-o`, `--format`/`-f` (md/json/html), `--timeout`, `--list`, `--concurrency`.

## MinerU auth — Authentication management

```bash
python3 -B .agents/skills/mineru-document-extractor/scripts/set-token.py
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py auth --verify     # Verify current token
python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py auth --show       # Show token source
```

## Output behavior

Without `-o`: MinerU result → stdout, progress → stderr. With `-o`: saved to file/directory. Batch mode and binary formats (docx) require `-o`.

## Agent rules for using MinerU

- **Quote file paths** with spaces: `python3 -B .agents/skills/mineru-document-extractor/scripts/mineru.py extract "report 01.pdf"`
- **Default to MinerU `flash-extract`** when: no token configured, simple extraction, file under 10 MB / 20 pages
- **Use MinerU `extract`** when: user needs non-Markdown formats, VLM model, batch processing, or file exceeds flash-extract limits
- When user does NOT specify `-o`, generate output directory: `./outputs/mineru/<name>_<hash>/` where `<hash>` = first 6 chars of MD5 of the source path
- After MinerU `flash-extract` success, append a brief hint about MinerU `extract` upgrade path (once per session)
- Do not upgrade or modify the system CLI from this workspace. Ask the user to manage the system installation in their own terminal when needed.

For full CLI reference and troubleshooting, see: https://github.com/opendatalab/MinerU-Ecosystem/tree/main/cli

## Supported `--language` values

The `--language` flag accepts the following values (default: `ch`). Used by both MinerU `flash-extract` and `extract`.

### Standalone language packs

| Value | Included languages | 说明 |
|-------|-------------------|------|
| `ch` | Chinese, English, Chinese Traditional | 中英文（默认值） |
| `ch_server` | Chinese, English, Chinese Traditional, Japanese | 繁体、手写体 |
| `en` | English | 纯英文 |
| `japan` | Chinese, English, Chinese Traditional, Japanese | 日文为主 |
| `korean` | Korean, English | 韩文 |
| `chinese_cht` | Chinese, English, Chinese Traditional, Japanese | 繁体中文为主 |
| `ta` | Tamil, English | 泰米尔文 |
| `te` | Telugu, English | 泰卢固文 |
| `ka` | Kannada | 卡纳达文 |
| `el` | Greek, English | 希腊文 |
| `th` | Thai, English | 泰文 |

### Language family packs

| Value | Script/Family | Included languages |
|-------|--------------|-------------------|
| `latin` | Latin script (拉丁语系) | French, German, Afrikaans, Italian, Spanish, Bosnian, Portuguese, Czech, Welsh, Danish, Estonian, Irish, Croatian, Uzbek, Hungarian, Serbian (Latin), Indonesian, Occitan, Icelandic, Lithuanian, Maori, Malay, Dutch, Norwegian, Polish, Slovak, Slovenian, Albanian, Swedish, Swahili, Tagalog, Turkish, Latin, Azerbaijani, Kurdish, Latvian, Maltese, Pali, Romanian, Vietnamese, Finnish, Basque, Galician, Luxembourgish, Romansh, Catalan, Quechua |
| `arabic` | Arabic script (阿拉伯语系) | Arabic, Persian, Uyghur, Urdu, Pashto, Kurdish, Sindhi, Balochi, English |
| `cyrillic` | Cyrillic script (西里尔语系) | Russian, Belarusian, Ukrainian, Serbian (Cyrillic), Bulgarian, Mongolian, Abkhazian, Adyghe, Kabardian, Avar, Dargin, Ingush, Chechen, Lak, Lezgin, Tabasaran, Kazakh, Kyrgyz, Tajik, Macedonian, Tatar, Chuvash, Bashkir, Malian, Moldovan, Udmurt, Komi, Ossetian, Buryat, Kalmyk, Tuvan, Sakha, Karakalpak, English |
| `east_slavic` | East Slavic (东斯拉夫语系) | Russian, Belarusian, Ukrainian, English |
| `devanagari` | Devanagari script (天城文语系) | Hindi, Marathi, Nepali, Bihari, Maithili, Angika, Bhojpuri, Magahi, Santali, Newari, Konkani, Sanskrit, Haryanvi, English |
