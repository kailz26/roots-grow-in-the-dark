# Site tooling

Scripts that maintain the site. All run from the project root.

## Library + search rebuild

The library and search pages are generated from a canonical manifest (`docs-manifest.json`) built from `content/*.js`. After you add, rename, or remove a doc, rebuild:

```
python tools/build-all.py
```

This runs five steps:

1. `build-manifest.py` — scans every `content/*.js` and extracts `slug`, `title` (from `# H1`), and lead paragraph into `docs-manifest-raw.json`.
2. `assign-clusters.py` — adds `cluster` + `life_events` to each doc (overrides at the top of the script, then slug-pattern fallback). Writes `docs-manifest.json`.
3. `merge-existing.py` — keeps hand-written descriptions from the previous `library.html` where they exist, otherwise uses the extracted lead.
4. `build-library.py` — generates `library.html` with three views: life events / topic clusters / A-Z.
5. `build-search.py` — generates `search.html` with the same DOCS array.

**When you add a new doc, drop the file into `content/<slug>.js` and run `python tools/build-all.py`.** The doc shows up in the A-Z view automatically. To make it appear in a specific topic cluster or life event, add an override entry in `tools/assign-clusters.py` before rebuilding.

To change the clusters or life events themselves, edit `CLUSTER_META` / `LIFE_EVENT_META` in `tools/assign-clusters.py`.

The old pages are backed up to `library-OLD-backup.html` and `search-OLD-backup.html` before any rebuild that runs from a clean state.

---

# Link health tools

Two scripts that keep external links on rootsgrowinthedark.org honest.

## Run the audit

From the website root (the folder containing `content/`, `library.html`, etc):

```
python tools/link-audit.py    # extracts every external URL into link-audit.json
python tools/link-check.py    # hits each URL, flags 4xx/5xx, hijack patterns, redirects
```

Each takes under a minute. They write three files at the root:

- `link-audit.json` — every unique external URL grouped by tier (gov-safe / edu-safe / ngo-verify / commercial-verify / other-verify)
- `link-health-results.json` — full per-URL response data from the most recent check
- `link-health-report.md` — human-readable report. **Read this one.**

## What to do when it flags something

| Category | Action |
|---|---|
| **HIJACK SUSPECTED** | URGENT. Verify in a browser; if hijacked, find the new home for that content, find-and-replace across the site. |
| **HTTP 4xx/5xx** with status 404 / 410 | The page is gone. Find the new path on that domain (use site:domain.gov.au in a search) or remove the deep link and link to the parent. |
| **HTTP 403** | Usually the site is fine for humans — many .gov.au and Cloudflare-fronted sites block automated checkers. Spot-check in a browser before changing anything. |
| **Redirect to other host** | Often legitimate (rebrand, gov reorg) but sometimes the destination is unrelated. Open the destination and decide. |
| **DNS-FAIL / CONN-REFUSED** | Domain is dead or hostname wrong. Find replacement organisation or remove. |
| **OK** | Nothing to do. |

## How often to run

Monthly is enough for a static site. Run it before and after any large doc batch.

## Notes on what the checker can't catch

- A site that returns a 200 page that contains different content than expected (e.g. a parking page that mimics the original brand)
- A site that returns OK from a server but renders gibberish client-side
- Hijacks that happen between checks

For these, periodic human spot-checks of high-traffic links remain the only defence.
