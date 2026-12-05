#!/usr/bin/env python3
"""Sign a PDF locally — part of the Document Signer skill.

Places a signature onto a PDF page and writes a new PDF. Nothing is
uploaded anywhere: this runs entirely on your own machine, the same
privacy promise as the Document Signer web app
(https://shanstud.github.io/document-signer/).

Signature sources (pick one):
  --signature-image sig.png   an image of a handwritten signature
  --name "Jane Smith"         a typed signature, rendered in an italic font

Placement:
  --page last                 page number (1-based) or "last" (default: last)
  --position bottom-right     bottom-right | bottom-left | top-right | top-left
                              or explicit --x / --y in PDF points from bottom-left
  --width 180                 signature width in PDF points (default 180)
  --date                      also stamp today's date next to the signature

Examples:
  python3 sign_pdf.py contract.pdf --name "Jane Smith" -o contract-signed.pdf
  python3 sign_pdf.py contract.pdf --signature-image sig.png --page 2 -o out.pdf

Requires: pip install pypdf reportlab pillow
Note: this places a signature image on the page, like signing on paper.
It is not a certified digital signature — for regulated documents, check
whether a certified e-signature service is required.
"""
import argparse
import datetime
import io
import sys

try:
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont  # noqa: F401  (kept for clarity)
except ImportError:
    sys.exit("Missing dependencies. Run: pip install pypdf reportlab pillow")


def build_overlay(page_w, page_h, args):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(page_w, page_h))
    margin = 48
    width = args.width

    if args.signature_image:
        from PIL import Image
        with Image.open(args.signature_image) as im:
            iw, ih = im.size
        height = width * ih / iw
        sig_kind = "image"
    else:
        # typed signature: measure the text in an italic serif
        font_name = "Times-Italic"
        font_size = 28
        text_w = pdfmetrics.stringWidth(args.name, font_name, font_size)
        width = max(width, text_w + 8)
        height = font_size * 1.3
        sig_kind = "text"

    positions = {
        "bottom-right": (page_w - margin - width, margin),
        "bottom-left": (margin, margin),
        "top-right": (page_w - margin - width, page_h - margin - height),
        "top-left": (margin, page_h - margin - height),
    }
    x, y = positions[args.position]
    if args.x is not None:
        x = args.x
    if args.y is not None:
        y = args.y

    if sig_kind == "image":
        c.drawImage(args.signature_image, x, y, width=width, height=height,
                    mask="auto", preserveAspectRatio=True)
    else:
        c.setFillColor(HexColor("#14213d"))
        c.setFont("Times-Italic", 28)
        c.drawString(x + 4, y + 8, args.name)

    if args.date:
        c.setFillColor(HexColor("#333333"))
        c.setFont("Helvetica", 10)
        c.drawString(x + 4, y - 14,
                     datetime.date.today().strftime("%d %B %Y"))
    c.save()
    buf.seek(0)
    return buf


def main():
    ap = argparse.ArgumentParser(description="Sign a PDF locally (Document Signer skill).")
    ap.add_argument("input", help="input PDF")
    ap.add_argument("-o", "--output", required=True, help="output PDF")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--signature-image", help="PNG/JPG image of a signature")
    group.add_argument("--name", help="typed signature name")
    ap.add_argument("--page", default="last",
                    help='page number (1-based) or "last" (default)')
    ap.add_argument("--position", default="bottom-right",
                    choices=["bottom-right", "bottom-left", "top-right", "top-left"])
    ap.add_argument("--width", type=float, default=180, help="signature width in points")
    ap.add_argument("--x", type=float, default=None, help="explicit x (points, from left)")
    ap.add_argument("--y", type=float, default=None, help="explicit y (points, from bottom)")
    ap.add_argument("--date", action="store_true", help="stamp today's date under the signature")
    args = ap.parse_args()

    reader = PdfReader(args.input)
    n = len(reader.pages)
    page_idx = n - 1 if args.page == "last" else int(args.page) - 1
    if not 0 <= page_idx < n:
        sys.exit(f"Page {args.page} is out of range — the PDF has {n} page(s).")

    page = reader.pages[page_idx]
    page_w = float(page.mediabox.width)
    page_h = float(page.mediabox.height)

    overlay = PdfReader(build_overlay(page_w, page_h, args)).pages[0]

    # pypdf >= 6: merge onto the writer's copy of the page, not the reader's
    writer = PdfWriter(clone_from=args.input)
    writer.pages[page_idx].merge_page(overlay)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"Signed page {page_idx + 1} of {n} -> {args.output}")


if __name__ == "__main__":
    main()
