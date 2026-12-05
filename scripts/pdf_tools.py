#!/usr/bin/env python3
"""Everyday PDF tools, locally — part of the Document Signer skill.

  merge   combine several PDFs into one, in the order given
  split   extract a page range, or save every page as its own PDF

Nothing is uploaded anywhere. Requires: pip install pypdf

Examples:
  python3 pdf_tools.py merge a.pdf b.pdf c.pdf -o merged.pdf
  python3 pdf_tools.py split big.pdf --pages 1-3,5 -o part.pdf
  python3 pdf_tools.py split big.pdf --each -o pages_out/
"""
import argparse
import os
import sys

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    sys.exit("Missing dependency. Run: pip install pypdf")


def parse_ranges(spec, total):
    pages = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.extend(range(int(a), int(b) + 1))
        else:
            pages.append(int(part))
    bad = [p for p in pages if not 1 <= p <= total]
    if bad:
        sys.exit(f"Page(s) out of range: {bad} — the PDF has {total} page(s).")
    return [p - 1 for p in pages]


def main():
    ap = argparse.ArgumentParser(description="Merge/split PDFs locally (Document Signer skill).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("merge", help="combine PDFs into one")
    m.add_argument("inputs", nargs="+", help="input PDFs, in order")
    m.add_argument("-o", "--output", required=True)

    s = sub.add_parser("split", help="extract pages from a PDF")
    s.add_argument("input")
    s.add_argument("--pages", help='ranges like "1-3,5" (1-based)')
    s.add_argument("--each", action="store_true", help="save every page as its own PDF into the -o directory")
    s.add_argument("-o", "--output", required=True)

    args = ap.parse_args()

    if args.cmd == "merge":
        writer = PdfWriter()
        for path in args.inputs:
            reader = PdfReader(path)
            if reader.is_encrypted:
                sys.exit(f"{path} is password-protected — decrypt it first, this tool does not handle encrypted PDFs.")
            for page in reader.pages:
                writer.add_page(page)
        with open(args.output, "wb") as f:
            writer.write(f)
        print(f"Merged {len(args.inputs)} PDFs -> {args.output}")

    elif args.cmd == "split":
        reader = PdfReader(args.input)
        if reader.is_encrypted:
            sys.exit("This PDF is password-protected — decrypt it first, this tool does not handle encrypted PDFs.")
        total = len(reader.pages)
        if args.each:
            os.makedirs(args.output, exist_ok=True)
            base = os.path.splitext(os.path.basename(args.input))[0]
            for i, page in enumerate(reader.pages, 1):
                w = PdfWriter()
                w.add_page(page)
                out = os.path.join(args.output, f"{base}-page-{i}.pdf")
                with open(out, "wb") as f:
                    w.write(f)
            print(f"Split {total} pages -> {args.output}/")
        else:
            if not args.pages:
                sys.exit('Give --pages like "1-3,5", or use --each.')
            idx = parse_ranges(args.pages, total)
            writer = PdfWriter()
            for i in idx:
                writer.add_page(reader.pages[i])
            with open(args.output, "wb") as f:
                writer.write(f)
            print(f"Extracted pages {args.pages} -> {args.output}")


if __name__ == "__main__":
    main()
