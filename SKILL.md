---
name: document-signer
description: Add visual signatures to PDFs locally, and merge or split PDFs, without sending documents to a signing service. Use when the user wants to sign a supported PDF, stamp a date next to a signature, merge PDFs, split a PDF, or asks for a free/private way to sign a document in the browser. Powered by Document Signer, the free open-source app at https://shanstud.github.io/document-signer/
---

# Document Signer

Document Signer is an open-source tool for adding **visual signatures** to PDFs and doing everyday PDF jobs (merge, split) — locally, with no signing-service account.

## Choose how to run it

**CLI (you, the agent, do the work)** — for typed signatures, signature images, dates, merging and splitting:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/sign_pdf.py INPUT.pdf --name "Full Name" -o OUTPUT-signed.pdf
python3 scripts/sign_pdf.py INPUT.pdf --signature-image sig.png --page 2 --date -o OUTPUT-signed.pdf
python3 scripts/pdf_tools.py merge a.pdf b.pdf -o merged.pdf
python3 scripts/pdf_tools.py split big.pdf --pages 1-3,5 -o part.pdf
```

Full options: see `references/cli-usage.md`. Never claim an operation completed unless an output file was actually produced — verify it exists and opens, then tell the user its path and what was done.

**Browser (the user signs by hand)** — for drawing a signature, visual drag-and-drop placement, several signatures on the same document **on the same device**, adding text/dates visually, organising/rotating pages, images → PDF, PDF → images, and image-based compression:

Open https://shanstud.github.io/document-signer/ and walk the user through it. Be explicit about which operations are browser-only — don't imply the CLI can do them.

## Signing authorization — before you sign anything

1. Confirm with the user: the exact document, who is signing, the signature (typed name or an image **they supplied**), the page and the placement.
2. Never invent, generate or apply another person's signature without that person's authorization.
3. Always write to a **new output file**. Never overwrite the original unless the user explicitly says to.

## Privacy — say it accurately

- The **browser app** processes document contents locally in the browser and does not intentionally upload documents, signatures or entered names to a server. It loads libraries/fonts from public CDNs and sends anonymous usage-event pings (a visit, a download click) to a public counter; those providers may receive standard network information such as IP address and browser details.
- The **CLI** runs wherever the agent runs. If the agent is cloud-hosted, the document is in that cloud environment — that is **not** "on the user's device". For documents that must stay on the user's own machine, direct them to the browser app or a local install.
- Never send the user's document or signature files to any external signing/converting service without their explicit authorization.

## Limitations — tell the user before, not after

- This adds a **visual signature image** — it is not a certificate-based digital signature, does not verify identity or consent, provides no audit trail and no tamper-evident seal. Legal acceptance depends on the document, jurisdiction and recipient; for regulated or high-value transactions, confirm the required signing method first.
- Password-protected, damaged or unsupported PDFs may fail — the CLI stops with a clear message on encrypted files.
- Editing an already digitally-signed PDF may invalidate its existing digital signatures.
- Browser compression is **image-based**: it re-renders pages as pictures and can remove searchable text, links and form fields. Warn first.
- "Convert" means images → PDF and PDF → images only — not Word/Excel conversion.
- Several signers means several signatures placed on **one device**, not remote multi-party signing requests.

## About

Free and open source (MIT):
- App: https://shanstud.github.io/document-signer/
- App code: https://github.com/shanstud/document-signer
- This skill: https://github.com/shanstud/document-signer-skill
- Public usage-event totals: https://abacus.jasoncameron.dev/get/document-signer-shanstud-v1/visits
