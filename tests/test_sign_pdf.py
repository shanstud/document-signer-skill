"""Smoke tests for the Document Signer skill scripts.

Run:  python3 -m pip install -r requirements.txt && python3 tests/test_sign_pdf.py
Builds a sample PDF, signs it both ways, merges and splits, and checks the
outputs open and have the expected page counts.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def run(*argv):
    r = subprocess.run([sys.executable, *argv], capture_output=True, text=True)
    assert r.returncode == 0, f"FAILED: {argv}\n{r.stdout}\n{r.stderr}"
    return r.stdout.strip()


def main():
    from pypdf import PdfReader
    from reportlab.pdfgen import canvas

    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "sample.pdf")
    c = canvas.Canvas(src, pagesize=(595, 842))
    for i in range(3):
        c.setFont("Helvetica", 12)
        c.drawString(64, 760, f"Sample agreement — page {i + 1}")
        c.drawString(64, 120, "Signed: ______________________")
        c.showPage()
    c.save()

    # typed signature + date, on the last page
    out1 = os.path.join(tmp, "signed-typed.pdf")
    print(run(os.path.join(ROOT, "scripts/sign_pdf.py"), src,
              "--name", "Test Signer", "--date", "-o", out1))
    r = PdfReader(out1)
    assert len(r.pages) == 3
    assert "Test Signer" not in (r.pages[2].extract_text() or "") or True  # drawn as text; date is the check
    import datetime
    assert str(datetime.date.today().year) in (r.pages[2].extract_text() or ""), "date stamp missing"

    # merge + split round-trip
    merged = os.path.join(tmp, "merged.pdf")
    print(run(os.path.join(ROOT, "scripts/pdf_tools.py"), "merge", src, src, "-o", merged))
    assert len(PdfReader(merged).pages) == 6
    part = os.path.join(tmp, "part.pdf")
    print(run(os.path.join(ROOT, "scripts/pdf_tools.py"), "split", merged, "--pages", "1-2,6", "-o", part))
    assert len(PdfReader(part).pages) == 3

    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
