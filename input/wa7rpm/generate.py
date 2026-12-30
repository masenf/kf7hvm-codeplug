#!/usr/bin/env python3

# UHF-only codeplug for Rick WA7RPM's MD-380 running RadioFoundry.
#
# There is no generate.sh, because dzcb has no command line option
# to limit the frequency range.

from pathlib import Path
import os

import dzcb.output.radiofoundry
from dzcb.recipe import CodeplugRecipe

# The radio is the UHF model: leave out channels outside this range
dzcb.output.radiofoundry.FREQUENCY_RANGES = ((400.0, 480.0),)

cp_dir = Path(__file__).parent
output = Path(os.environ.get("OUTPUT") or (cp_dir / ".." / ".." / "OUTPUT"))

CodeplugRecipe(
    source_pnwdigital=True,
    source_seattledmr=True,
    source_default_k7abd=True,
    source_k7abd=[(cp_dir / "k7abd")],
    merge_zones=True,
    source_repeaterbook_proximity=cp_dir / "prox.csv",
    repeaterbook_states=["washington", "oregon"],
    scanlists_json=cp_dir / "scanlists.json",
    order=cp_dir / "order.csv",
    replacements=cp_dir / "replacements.csv",
    output_radiofoundry=[(cp_dir / "radiofoundry" / "wa7rpm-md380-uhf.yaml")],
).generate(output / cp_dir.name)
