#!/usr/bin/env python3

# execute all generate.py files in subdirectories of this
# scripts directory

from pathlib import Path
import subprocess
import sys

from dotenv import load_dotenv

cp_dir = Path(__file__).parent

# RepeaterBook API credentials for local builds. Variables that are already
# set take precedence, and the file is optional.
load_dotenv(cp_dir / ".." / ".env")

for genpy in cp_dir.glob("**/generate.py"):
    subprocess.check_call([sys.executable, genpy])
