#!/usr/bin/env python3
"""Audit a YOLO-format dataset split and report annotation class counts.

Usage:
  python scripts/audit_yolo_dataset.py data/moon_final_data
"""
from collections import Counter
from pathlib import Path
import sys

CLASS_NAMES = ["boulder", "crater", "shadow", "slope"]
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

def main(root: Path) -> None:
    for split in ("train", "valid", "test"):
        image_dir = root / split / "images"
        label_dir = root / split / "labels"
        if not image_dir.is_dir() or not label_dir.is_dir():
            print(f"{split}: missing images/labels directory")
            continue

        images = [p for p in image_dir.iterdir() if p.suffix.lower() in IMAGE_EXTS]
        labels = list(label_dir.glob("*.txt"))
        counts = Counter()
        malformed = []
        for label_file in labels:
            for line_no, line in enumerate(label_file.read_text(errors="replace").splitlines(), 1):
                if not line.strip():
                    continue
                fields = line.split()
                try:
                    class_id = int(fields[0])
                except (ValueError, IndexError):
                    malformed.append((label_file.name, line_no, fields[0] if fields else "EMPTY"))
                    continue
                if len(fields) != 5:
                    malformed.append((label_file.name, line_no, f"expected 5 fields, got {len(fields)}"))
                    continue
                if class_id not in range(len(CLASS_NAMES)):
                    malformed.append((label_file.name, line_no, f"class id {class_id} out of range"))
                    continue
                counts[class_id] += 1

        print(f"\n{split.upper()}: {len(images)} images, {len(labels)} label files")
        for class_id, name in enumerate(CLASS_NAMES):
            print(f"  {class_id} {name}: {counts[class_id]} boxes")
        print(f"  malformed/non-numeric rows: {len(malformed)}")
        for issue in malformed[:5]:
            print("   ", issue)

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/moon_final_data")
    main(root)
