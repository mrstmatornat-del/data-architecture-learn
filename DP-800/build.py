#!/usr/bin/env python3
"""Vỏ mỏng: dùng lõi build dùng chung ở tools/lms/ (không sao chép build.py thêm nữa)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools" / "lms"))

import lmsbuild  # noqa: E402

if __name__ == "__main__":
    lmsbuild.run(HERE)
