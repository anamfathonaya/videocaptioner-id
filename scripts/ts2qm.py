#!/usr/bin/env python3
"""Pure-Python Qt .ts -> .qm compiler (compatible with PyQt5 QTranslator).

Used as a fallback when Qt's native `lrelease` binary is not installed.
Produces standard Qt .qm binary files with Hash (0x42) and Messages (0x69)
sections using Qt's elfHash algorithm and UTF-16BE translation encoding.
"""

from __future__ import annotations

import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Tuple

QM_MAGIC = bytes.fromhex("3cb86418caef9c95cd211cbf60a1bddd")
TAG_HASHES = 0x42
TAG_MESSAGES = 0x69

# Message sub-tags (from Qt's qtranslator.cpp)
TAG_END = 1
TAG_TRANSLATION = 3
TAG_SOURCE_TEXT = 6
TAG_CONTEXT = 7
TAG_COMMENT = 8


def qt_elf_hash(data: bytes) -> int:
    """Compute Qt's elfHash over UTF-8 source + comment bytes."""
    h = 0
    for b in data:
        h = (h << 4) + b
        g = h & 0xF0000000
        if g:
            h ^= g >> 24
        h &= ~g
    h &= 0x7FFFFFFF
    return h if h != 0 else 1


def _pack_field(sub_tag: int, payload: bytes) -> bytes:
    return bytes([sub_tag]) + struct.pack(">I", len(payload)) + payload


def compile_ts_to_qm(ts_path: Path, qm_path: Path) -> int:
    """Compile a Qt XML .ts file into a binary .qm file. Returns entry count."""
    tree = ET.parse(ts_path)
    root = tree.getroot()

    messages_buf = bytearray()
    hash_entries: List[Tuple[int, int]] = []

    for ctx in root.findall("context"):
        ctx_name_el = ctx.find("name")
        ctx_name = (ctx_name_el.text or "") if ctx_name_el is not None else ""
        ctx_bytes = ctx_name.encode("utf-8")

        for msg in ctx.findall("message"):
            src_el = msg.find("source")
            tr_el = msg.find("translation")
            if src_el is None or tr_el is None:
                continue

            tr_type = tr_el.attrib.get("type", "")
            if tr_type == "obsolete":
                continue

            src_text = src_el.text or ""
            comment_el = msg.find("comment")
            comment_text = (comment_el.text or "") if comment_el is not None else ""

            # Support standard single <translation> as well as <numerusform>
            numerus_forms = tr_el.findall("numerusform")
            if numerus_forms:
                translations = [nf.text or "" for nf in numerus_forms]
            else:
                tr_text = tr_el.text or ""
                if tr_type == "unfinished" and not tr_text:
                    continue
                translations = [tr_text]

            if tr_type == "unfinished" and all(not t for t in translations):
                continue

            offset = len(messages_buf)
            src_bytes = src_text.encode("utf-8")
            comment_bytes = comment_text.encode("utf-8")

            for tr_text in translations:
                # Qt stores UTF-16BE without BOM in TAG_TRANSLATION
                messages_buf.extend(_pack_field(TAG_TRANSLATION, tr_text.encode("utf-16-be")))

            messages_buf.extend(_pack_field(TAG_COMMENT, comment_bytes))
            messages_buf.extend(_pack_field(TAG_SOURCE_TEXT, src_bytes))
            messages_buf.extend(_pack_field(TAG_CONTEXT, ctx_bytes))
            messages_buf.append(TAG_END)

            h = qt_elf_hash(src_bytes + comment_bytes)
            hash_entries.append((h, offset))

    # Sort hashes by (hash, offset) as required by QTranslator binary search
    hash_entries.sort(key=lambda item: (item[0], item[1]))
    hashes_buf = bytearray()
    for h, off in hash_entries:
        hashes_buf.extend(struct.pack(">II", h, off))

    out = bytearray(QM_MAGIC)
    if hashes_buf:
        out.append(TAG_HASHES)
        out.extend(struct.pack(">I", len(hashes_buf)))
        out.extend(hashes_buf)

    out.append(TAG_MESSAGES)
    out.extend(struct.pack(">I", len(messages_buf)))
    out.extend(messages_buf)

    qm_path.write_bytes(bytes(out))
    return len(hash_entries)


def main(argv: List[str]) -> int:
    if len(argv) < 2:
        print("Usage: ts2qm.py <input.ts> [output.qm]", file=sys.stderr)
        return 1

    ts_path = Path(argv[1])
    qm_path = Path(argv[2]) if len(argv) >= 3 else ts_path.with_suffix(".qm")
    count = compile_ts_to_qm(ts_path, qm_path)
    print(f"Compiled {ts_path.name} -> {qm_path.name} ({count} translations)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
