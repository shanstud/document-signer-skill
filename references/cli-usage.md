# CLI usage — Document Signer skill

Setup (once):

```bash
python3 -m pip install -r requirements.txt
```

Tested versions are pinned in `requirements.txt` (pypdf 7.2.0, reportlab 5.1.3, pillow 13.0.0).

## Sign a PDF — scripts/sign_pdf.py

```bash
# typed signature
python3 scripts/sign_pdf.py INPUT.pdf --name "Full Name" -o OUTPUT-signed.pdf

# signature image, page 2, with today's date stamped under it
python3 scripts/sign_pdf.py INPUT.pdf --signature-image sig.png --page 2 --date -o OUTPUT-signed.pdf
```

Options: `--page N|last` (default last), `--position bottom-right|bottom-left|top-right|top-left` (default bottom-right), `--width POINTS` (default 180), `--x POINTS --y POINTS` for exact placement from the bottom-left corner, `--date`.

Rules:
- Output must be a **new file** — never overwrite the original unless the user explicitly says to.
- After signing, verify the output exists and opens, and tell the user the output path and which page was signed.
- Confirm document, signer, signature and placement with the user **before** signing (see SKILL.md, Signing authorization).

## Merge / split — scripts/pdf_tools.py

```bash
python3 scripts/pdf_tools.py merge a.pdf b.pdf c.pdf -o merged.pdf
python3 scripts/pdf_tools.py split big.pdf --pages 1-3,5 -o part.pdf
python3 scripts/pdf_tools.py split big.pdf --each -o pages_out/
```

Password-protected PDFs are not supported — the tools stop with a clear message instead of guessing.

## Browser-only operations

These are only in the web app (https://shanstud.github.io/document-signer/), not the CLI: drawing a signature by hand, visual drag-and-drop placement, several signatures on one device, organise/rotate/delete pages visually, images → PDF, PDF → images, and image-based compression (which re-renders pages as pictures — it can remove searchable text and form fields, warn the user first).
