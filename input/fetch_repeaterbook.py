#!/usr/bin/env python3

# Temporary: fetch RepeaterBook data with the "repeaterbook" package, using a
# personal token for that app (REPEATERBOOK in .env), until dzcb has API access
# of its own. Get a token for "RepeaterBook Python Client" (App #114) at
# https://www.repeaterbook.com/user/api_apps.php
#
# Writes one CSV per state and prints the folder, for DZCB_REPEATERBOOK_EXPORTS.
# The data stays in the user cache folder: it may not be redistributed.

import asyncio
import csv
import os
from pathlib import Path

import anyio
from dzcb import appdir
from repeaterbook.models import ExportQuery
from repeaterbook.services import RepeaterBookAPI

# The states used by the codeplugs, by FIPS code
STATES = {"washington": "53", "oregon": "41"}

# dzcb requires these website export column names. It reads the other fields
# by their API names.
EXPORT_COLUMNS = {
    "Frequency (MHz)": "Frequency",
    "Latitude": "Lat",
    "Longitude": "Long",
}


def fetch(token):
    """Fetch each state (cached for 1 hour) and return the folder of CSV files."""
    work_dir = Path(appdir.user_cache_dir) / "repeaterbook-client"
    export_dir = work_dir / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    api = RepeaterBookAPI(app_token=token, working_dir=anyio.Path(work_dir))
    for state, state_id in STATES.items():
        (url,) = api.urls_export(ExportQuery(state_ids=frozenset({state_id})))
        repeaters = asyncio.run(api.export_json(url))["results"]
        if not repeaters:
            raise RuntimeError("RepeaterBook returned no repeaters for " + state)
        rows = [
            {**r, **{column: r[field] for column, field in EXPORT_COLUMNS.items()}}
            for r in repeaters
        ]
        fields = list(dict.fromkeys(field for row in rows for field in row))
        with open(export_dir / (state + ".csv"), "w", newline="", encoding="utf-8") as f:
            csvw = csv.DictWriter(f, fieldnames=fields)
            csvw.writeheader()
            csvw.writerows(rows)
    return export_dir


if __name__ == "__main__":
    print(fetch(os.environ["REPEATERBOOK"]))
