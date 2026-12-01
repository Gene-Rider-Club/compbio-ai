#!/usr/bin/env python3
"""Starter FASTA Sequence QC utility for Gene Rider Division 2 (CompBio & NGS)."""

import argparse
from pathlib import Path
from typing import Dict, List, Tuple


def parse_fasta(text: str) -> List[Tuple[str, str]]:
    records: List[Tuple[str, str]] = []
    header = None
    chunks: List[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records.append((header, "".join(chunks).upper()))
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append(line)
    if header is not None:
        records.append((header, "".join(chunks).upper()))
    return records


def compute_qc(seq: str) -> Dict[str, float]:
    length = len(seq)
    if length == 0:
        return {"length": 0, "gc_pct": 0.0, "n_pct": 0.0}
    gc = sum(1 for b in seq if b in ("G", "C"))
    ambig = sum(1 for b in seq if b not in ("A", "T", "G", "C", "U"))
    return {
        "length": length,
        "gc_pct": round(100.0 * gc / length, 2),
        "n_pct": round(100.0 * ambig / length, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Gene Rider FASTA Sequence QC Starter")
    parser.add_argument("--fasta", type=Path, help="Path to input FASTA file")
    parser.add_argument("--demo", action="store_true", help="Run with built-in demo sequences")
    args = parser.parse_args()

    if args.demo or args.fasta is None:
        sample = ">demo_promoter_1\nATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG\n>demo_seq_2\nGCGCGCATATATNNNGGCCTA"
        records = parse_fasta(sample)
    else:
        records = parse_fasta(args.fasta.read_text(encoding="utf-8"))

    print(f"{'Sequence ID':<24} {'Length':>8} {'GC (%)':>8} {'Ambig (%)':>10}")
    print("-" * 54)
    for rec_id, seq in records:
        stats = compute_qc(seq)
        print(f"{rec_id:<24} {stats['length']:>8} {stats['gc_pct']:>8.2f} {stats['n_pct']:>10.2f}")


if __name__ == "__main__":
    main()
