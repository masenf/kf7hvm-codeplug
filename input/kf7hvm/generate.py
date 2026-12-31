#!/usr/bin/env python3

# This generates the same codeplug as generate.sh using python code, plus the
# channel names and the Neer City zone set up below.

import csv
from pathlib import Path
import os

import attr

from dzcb.recipe import CodeplugRecipe

cp_dir = Path(__file__).parent
output = Path(os.environ.get("OUTPUT") or (cp_dir / ".." / ".." / "OUTPUT"))

# (callsign, frequency) -> channel name for RepeaterBook repeaters that
# scanlists.json refers to, whatever city and landmark RepeaterBook lists
REPEATER_NAMES = {
    ("N7DEM", 145.13): "N7DEM Rainier",
    ("N7DEM", 147.26): "N7DEM Longview",
    ("K7PG", 147.06): "K7PG Chehalis",
}


class Recipe(CodeplugRecipe):
    def repeaterbook_proximity(self):
        super().repeaterbook_proximity()
        for path in self.cache_dir.glob("Analog__*.csv"):
            with open(path, newline="") as f:
                reader = csv.DictReader(f)
                rows = list(reader)
            for row in rows:
                callsign = row["Channel Name"].partition(" ")[0]
                key = (callsign, round(float(row["RX Freq"]), 4))
                if key in REPEATER_NAMES:
                    row["Channel Name"] = REPEATER_NAMES[key]
                elif row["Channel Name"] in REPEATER_NAMES.values():
                    # another repeater with the same callsign and city
                    row["Channel Name"] = "{} {:g}".format(*key)
            with open(path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
                writer.writeheader()
                writer.writerows(rows)

    def build_codeplug(self):
        """
        Fill a zone from the scan list of the same name in scanlists.json, so it
        can hold channels that come from other zones and sources (Neer City).
        """
        super().build_codeplug()
        channels = {
            sl.name: sl.channels
            for sl in self._codeplug.scanlists
            if sl.name in self._scanlists
        }
        self._codeplug = attr.evolve(
            self._codeplug,
            zones=[
                attr.evolve(zn, channels_a=channels[zn.name], channels_b=channels[zn.name])
                if zn.name in channels
                else zn
                for zn in self._codeplug.zones
            ],
        )


Recipe(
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
    output_anytone=True,
    output_dmrconfig=[
        (cp_dir / "example-d878uv.conf"),
        (cp_dir / "md-uv380-kf7hvm.conf"),
        (cp_dir / "gd77-kf7hvm.conf")
    ],
    output_farnsworth=[(cp_dir / "example-md-uv380.json")],
    output_gb3gf=True,
    output_radiofoundry=[(cp_dir / "radiofoundry" / "codeplug.yaml")],
).generate(output / cp_dir.name)
