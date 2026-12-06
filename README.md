# Document Signer — the AI skill

**Teach your AI assistant to sign PDFs for you — free and locally, instead of uploading contracts to a paid signing service.**

This is an installable [agent skill](SKILL.md) built on [Document Signer](https://github.com/shanstud/document-signer), the free open-source signer that runs in your browser: https://shanstud.github.io/document-signer/

Install the skill once, then just ask your assistant:

> "Sign this contract PDF with my name and today's date"
> "Merge these three PDFs into one"
> "Split pages 1–3 out of this PDF"

Your assistant signs locally with the bundled scripts (typed signature or a signature image, plus merge/split), or opens Document Signer so you can sign by hand — drawing, typing, or a photo of your signature, with several signatures on the same document on the same device.

## Also available as an MCP connector

Prefer connectors over skills? The same tools run as an MCP server — sign, merge and split PDFs from Claude Desktop, Claude Code, Cursor, ChatGPT (remote) and any MCP client: https://github.com/shanstud/document-signer-mcp

## Privacy — stated accurately

- Document contents are processed locally (in your browser, or wherever your agent itself runs) and are **not intentionally uploaded** to a signing server.
- The web app loads libraries/fonts from public CDNs and sends anonymous usage-event pings (a visit, a download click) to a public counter. Those providers may receive standard network information such as your IP address and browser details.
- If your AI assistant is cloud-hosted, a document you give it is in that cloud environment — for documents that must never leave your machine, use the browser app or run the scripts locally yourself.

## Install

**Fastest — the skills CLI (tested, works with Claude Code, Codex, Cursor and 40+ agents):**

```bash
npx skills add shanstud/document-signer-skill
```

**Or manually** — copy the whole skill folder (SKILL.md, scripts/, references/, requirements.txt) into your assistant's skills directory:

```bash
# Muse (personal)
git clone https://github.com/shanstud/document-signer-skill ~/.muse/skills/document-signer

# OpenAI Codex (personal)
git clone https://github.com/shanstud/document-signer-skill ~/.agents/skills/document-signer
```

For other assistants (ChatGPT, Gemini, Muse), add `SKILL.md` plus the `scripts/` folder wherever that assistant reads skills or project instructions — it's the open Agent Skills format, plain markdown, no lock-in.

Then install the Python dependencies once:

```bash
cd ~/.muse/skills/document-signer   # or wherever you put it
python3 -m pip install -r requirements.txt
```

Command-line use on its own, no assistant needed:

```bash
python3 scripts/sign_pdf.py contract.pdf --name "Your Name" --date -o contract-signed.pdf
python3 scripts/pdf_tools.py merge a.pdf b.pdf -o merged.pdf
```

Run the smoke tests any time: `python3 tests/test_sign_pdf.py`

## Is anyone actually using it?

Usage of the web app is counted as anonymous events and the totals are **public** — they count visits and download clicks, not verified unique people:

- Visits: https://abacus.jasoncameron.dev/get/document-signer-shanstud-v1/visits
- Downloads: https://abacus.jasoncameron.dev/get/document-signer-shanstud-v1/downloads
- Signed downloads: https://abacus.jasoncameron.dev/get/document-signer-shanstud-v1/signed-downloads

## Honest limits

A signature placed by this skill/app is a **visual signature image** on the page — not a certificate-based digital signature. It doesn't verify identity, create an audit trail, or seal the document against tampering. For high-value or regulated documents, check whether a certified e-signature service is required. Password-protected PDFs aren't supported by the scripts.

## Licence

MIT — use it, share it, build on it. If it saved you paying for a signing service, a ⭐ on this repo and on [document-signer](https://github.com/shanstud/document-signer) helps other people find it.
