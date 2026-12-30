# NYC apartment search

A static GitHub Pages site with four tabs:

| Tab | Path |
| --- | --- |
| Apartment feed | `index.html` (reads `feed.json`, photos in `img/`) |
| 150 Sullivan St #34 in 3D | `sullivan-3d/` |
| 48 South Oxford St #4 floor plan | `south-oxford-plan/` |
| Search criteria (read-only copy of the doc) | `criteria/` |

There is no build step. Pages serves the `main` branch as is, and the feed page
renders listings from `feed.json` in the browser, so adding a listing means
editing `feed.json` and adding its photos.

The feed page reads `feed.json` and its photos straight from the newest commit
on `main` (through the GitHub API and raw.githubusercontent.com), so a sweep's
push shows up on the next page load or Refresh, without waiting for Pages to
republish. If that fails it falls back to the branch's raw file, then to the
copy Pages published. Keep photo paths as `img/<file>` so they resolve in both.

## How a sweep adds listings

1. Clone or pull the repo: `git clone https://github.com/athmao/nyc-apartment-search.git`
   (or `git pull` in an existing clone) right before writing.
2. For each new match, skip it if its `url` (without the query string) is already
   in `items`. Otherwise append an item with the fields described on the Search
   criteria tab and `first_seen` set to now.
3. Save every photo as `img/<id>-1.jpg`, `img/<id>-2.jpg` and so on (cover first,
   floor plan included, up to 12, about 720 px wide JPEG) and list them in
   `images`. There is no file limit here.
4. Append a `sweeps` entry and set `updated_at` to now.
5. Run `python3 scripts/check_feed.py`. It must print no `PROBLEM:` lines.
6. Commit and push to `main`:
   `git add feed.json img && git commit -m "Sweep <UTC time>: N added" && git push`.
   If the push is rejected because another sweep pushed first, `git pull --rebase`,
   re-check `feed.json` still holds both sweeps' items, and push again.
7. Pages republishes in a minute or two.

Never edit `index.html` from a sweep. If you change the tab list or a page, run
`python3 scripts/add_tabs.py` to refresh the shared tab bar.
