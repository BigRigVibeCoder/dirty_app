# DirtyApp — PDF to Markdown Converter

Converts PDF files into clean Markdown text. Handles both normal PDFs (where you can select text) and scanned PDFs (pictures of text — uses OCR).

---

## Quick Start (Copy-Paste These)

Open a terminal. Every command below assumes you're in the project folder:

```bash
cd /home/bdavidriggins/Documents/dirty_app
```

### 1. Activate the virtual environment

You have to do this every time you open a new terminal:

```bash
source .venv/bin/activate
```

You'll see `(.venv)` appear at the start of your terminal prompt. That means it worked.

### 2. Convert a PDF to Markdown

There's a test PDF already in the project. Try this:

```bash
dirty-app convert tests/fixtures/sample_digital.pdf
```

That creates `tests/fixtures/sample_digital.md` right next to the PDF.

To convert your own PDF, just replace the path:

```bash
dirty-app convert /path/to/your/actual/file.pdf
```

### 3. Convert a PDF to HTML instead

```bash
dirty-app convert tests/fixtures/sample_digital.pdf -f html
```

Creates `your-file.html` in the same folder.

### 4. Save the output somewhere specific

```bash
dirty-app convert your-file.pdf -o /path/to/output.md
```

### 5. See what's happening (verbose mode)

```bash
dirty-app convert your-file.pdf --verbose
```

This prints extra info about what the tool is doing. Useful if something seems wrong.

### 6. Get help

```bash
dirty-app --help
dirty-app convert --help
```

---

## What It Does Behind the Scenes

When you run `dirty-app convert myfile.pdf`, here's what happens:

1. **Looks at the PDF** — Figures out if the text is selectable (digital) or if it's pictures of text (scanned)
2. **Extracts the text** — If digital, grabs the text directly. If scanned, runs OCR (reads the pictures)
3. **Figures out the structure** — Detects headings, bullet lists, and paragraphs
4. **Writes the output** — Saves it as a `.md` or `.html` file

---

## Using It as an API (for devs)

If you want to send PDFs to a web server instead of using the command line:

### Start the server

```bash
cd /home/bdavidriggins/Documents/dirty_app
source .venv/bin/activate
uvicorn dirty_app.api:app --reload
```

The server starts at `http://localhost:8000`.

### Send a PDF

```bash
curl -X POST http://localhost:8000/convert \
  -F "file=@your-file.pdf"
```

You get back JSON with the Markdown text and some metadata (page count, PDF type, etc).

### Check if the server is running

```bash
curl http://localhost:8000/health
```

Returns `{"status": "ok"}` if it's alive.

---

## Troubleshooting

**"command not found: dirty-app"**
→ You forgot to activate the virtual environment. Run `source .venv/bin/activate` first.

**"Tesseract OCR is not installed"**
→ The PDF is scanned and you need OCR software. Run:
```bash
sudo apt install tesseract-ocr poppler-utils
```

**"Cannot open PDF"**
→ The file is probably corrupted or password-protected. Try opening it in a normal PDF viewer first.

**Output looks weird / missing text**
→ Try running with `--verbose` to see what the tool detected. Scanned PDFs with bad image quality will produce bad OCR results.

---

## Running the Tests (if you care)

```bash
cd /home/bdavidriggins/Documents/dirty_app
source .venv/bin/activate
pytest tests/ -v
```

127 tests, takes about 4 seconds.
