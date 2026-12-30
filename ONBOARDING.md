# Radio stations: onboarding

This repository is the template of a part-time library: it says what the
library's items look like and how its index is made. It does not hold the
index. Read this before editing the library, whether you are a person or an
agent working for one.

## What the library is

About 70,000 internet radio stations, taken from the public dump of
[radio-browser.info](https://www.radio-browser.info/). One item is one
station. Its key is `stationuuid`, the id Radio Browser gave it.

`library.json` is the shape: the columns, which of them are searched and with
what weight, which may be edited, and what the page shows for an item. The
page shows only what `view` lists, using modules that are part of
part-time-librarian. Nothing in this repository runs in the page.

| column | what it holds |
|---|---|
| `name` | the station's name |
| `tags` | comma-separated, lower case: `jazz,public radio` |
| `country`, `state` | ISO 3166 codes: `de`, `US-CA` |
| `language` | ISO 639 codes, comma-separated |
| `url_stream` | what a player opens |
| `url_homepage` | the station's site |
| `url_favicon` | where the station says its icon is. Not loaded while browsing |
| `icon` | the icon itself, once someone has fetched it into the index |
| `note` | a librarian's remark, such as when a stream was last checked |

## Files

- `library.json`: the shape, as above.
- `radio/items.py`: turns the Radio Browser dump into one JSON object per line.
- `index.pointer.json`: the pointer to the built index, which is what the page
  is given. Its `template` names a commit of this repository.
- `data/` and `index/` are made locally and are not in git.

## Making the index

You need `ptl` (from part-time-librarian), `peerquet` and Python 3.

```sh
mkdir -p data/raw
# the dump is radiobrowser_stations_latest.json.gz, from Radio Browser's backups
python3 radio/items.py data/raw/radiobrowser_stations_latest.json.gz > data/stations.jsonl
ptl build --descriptor library.json --items data/stations.jsonl --out index
ptl search index "jazz fm"
```

`peerquet manifest` and `peerquet pointer` then describe the folder and write
the pointer; `peerquet seed` offers it to peers.

## Editing

Edits are layers over the index, never changes to it. Write a patch: one JSON
object per line, the first a header.

```json
{"ptl_patch":1,"title":"Jazz tidy-up","author":"sam"}
{"key":"28fc37a1-4d58-4d2c-8a07-b76ef08bf7c1","set":{"tags":"jazz","note":"checked: plays"},"was":{"name":"Jazz FM"}}
{"key":"21cfd6e7-fabb-42d4-95af-2701db03d782","delete":true}
```

- `set` changes the named columns, or makes the item if the key is new.
- `was` records what you saw before editing, so a later reader can tell where
  the index has since moved on. Include it.
- `delete` hides the item.

`ptl layer index my.patch.jsonl` adds the patch as the index's next layer, and
`ptl search index "<words>" --without 1` searches with a layer left out.

## What makes a good edit here

- Change only the columns `library.json` marks `edit`.
- Keep keys as they are. A new station needs a new key of your own; do not
  reuse a Radio Browser id.
- Delete a station only when its stream is gone, not because it is obscure. Say
  what you checked in `note`.
- Keep tags short, lower case and comma-separated. Prefer a tag that already
  exists to a new spelling of it.
- Keep one purpose per patch and say it in the title: a patch is what another
  librarian decides to take or leave.
- Checking a stream or fetching an icon contacts the station's server. That is
  librarian work: do it on purpose, and not for the whole index at once.
