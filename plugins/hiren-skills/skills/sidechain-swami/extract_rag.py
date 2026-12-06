#!/usr/bin/env python3
"""Extract plain text (with page markers) from the production PDFs so the
sidechain-swami skill can grep them. Run with:  ~/.venvs/audio/bin/python extract_rag.py
"""
import hashlib
import sys
from pathlib import Path

from pypdf import PdfReader

SRC = Path.home() / "Documents/RAG/production"
OUT = SRC / "_text"
OUT.mkdir(exist_ok=True)

seen = set()
for pdf in sorted(SRC.glob("*.pdf")):
    digest = hashlib.md5(pdf.read_bytes()).hexdigest()
    if digest in seen:  # skip duplicate copies like "... (1).pdf"
        print(f"skip duplicate: {pdf.name}")
        continue
    seen.add(digest)
    target = OUT / (pdf.stem + ".txt")
    if target.exists() and target.stat().st_mtime > pdf.stat().st_mtime:
        print(f"up to date: {target.name}")
        continue
    try:
        reader = PdfReader(str(pdf))
        parts = []
        for i, page in enumerate(reader.pages, 1):
            try:
                text = page.extract_text() or ""
            except Exception as e:  # noqa: BLE001
                text = f"[page extract failed: {e}]"
            parts.append(f"=== PAGE {i} ===\n{text}")
        target.write_text("\n".join(parts), encoding="utf-8")
        print(f"wrote {target.name} ({len(reader.pages)} pages)")
    except Exception as e:  # noqa: BLE001
        print(f"FAILED {pdf.name}: {e}", file=sys.stderr)
