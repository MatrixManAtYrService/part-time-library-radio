"""Turns the Radio Browser dump into one JSON object per line, as
`ptl build` reads them.

    python3 radio/items.py data/raw/radiobrowser_stations_latest.json.gz > data/stations.jsonl

Empty fields are left out, and the dump's ISO codes get plainer names. The
country and language stay as codes: they are what people type ("de", "fr").
"""
import gzip
import json
import sys

RENAME = {"iso_3166_1": "country", "iso_3166_2": "state", "iso_639": "language"}

for station in json.load(gzip.open(sys.argv[1])):
    item = {}
    for field, value in station.items():
        if isinstance(value, str):
            value = value.strip()
        if value not in (None, ""):
            item[RENAME.get(field, field)] = value
    if item.get("stationuuid"):
        print(json.dumps(item, ensure_ascii=False))
