#!/usr/bin/env python3

# execute all generate.py files in subdirectories of this
# scripts directory

import os
from pathlib import Path
import subprocess
import sys

from dotenv import load_dotenv

cp_dir = Path(__file__).parent

# RepeaterBook API credentials for local builds. Variables that are already
# set take precedence, and the file is optional.
load_dotenv(cp_dir / ".." / ".env")

if os.environ.get("REPEATERBOOK"):
    os.environ["DZCB_REPEATERBOOK_EXPORTS"] = subprocess.check_output(
        [sys.executable, cp_dir / "fetch_repeaterbook.py"], text=True
    ).strip()
    # dzcb ignores exports when it has a token of its own
    os.environ.pop("DZCB_REPEATERBOOK_TOKEN", None)

for genpy in cp_dir.glob("**/generate.py"):
    subprocess.check_call([sys.executable, genpy])
