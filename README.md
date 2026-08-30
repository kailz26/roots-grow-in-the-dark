# Roots Grow in the Dark

**Plain-language civic literacy for vulnerable Australians.**

[rootsgrowinthedark.org](https://rootsgrowinthedark.org)

324 guides covering health, money, law, housing, work, government and more, written so that someone who is stressed, unwell, elderly, or not confident with technology can understand their rights and find real help. Plus an interactive root map showing how it all connects.

Non-profit and reader-supported. No tracking, no ads, no paywall.

---

## What is in here

This is a static site. No framework, no bundler, no build step at deploy time. Plain HTML, CSS and JavaScript, with a small set of Python scripts that regenerate the index pages from the content.

| Path | What it is |
|---|---|
| `content/` | The 324 guides. One file per guide. **See the warning below.** |
| `tools/` | Python build scripts. These generate the library, search, cluster pages, sitemap and root map. |
| `images/`, `assets/`, `icons/` | Artwork, including the hand-drawn gold root icons used by the map. |
| `doc.html` | Renders a single guide (prose view, mind map, read-aloud, print). |
| `library.html` | The full index, by life event, by topic cluster, and A to Z. *Generated.* |
| `search.html` | Site search. *Generated.* |
| `cluster.html` | A single topic cluster. *Generated.* |
| `system-maps.html`, `map.html` | The interactive root map of the whole library. *Generated.* |
| `aliases.json` | "Also known as" search terms, so people find guides using the words they actually use ("the dole" finds JobSeeker, "ADD" finds ADHD). |
| `docs-manifest.json` | The canonical list of guides, clusters and life events. Everything else is built from this. |
| `DOC-STYLE-GUIDE.md` | How the guides are written. Read this before writing one. |

---

## ⚠️ Before you touch anything

**1. Never run an auto-formatter over `content/`.**

Every guide is stored as one long line of escaped JavaScript:

```js
window.DOCS=window.DOCS||{};window.DOCS["the-slug"]="# Title\n\nEscaped markdown...";
```

Prettier, ESLint `--fix`, "format on save", or an `.editorconfig` that trims or wraps lines will corrupt all 324 guides at once. There is a warning in `.gitattributes` too. Guides are changed by regenerating them with a script in `tools/`, never by hand.

**2. Never edit the generated files.**

`library.html`, `search.html`, `cluster.html`, `system-maps.html` and `map.html` are all build output. Edit the script in `tools/` that produces them, or your change disappears on the next build.

**3. Additive only.**

Never delete, rename or restructure an existing guide or URL. People bookmark these and arrive from search engines, often at the worst moment of their lives. Re-categorising a guide into a different cluster is fine; breaking its address is not.

---

## Building

Requires Python 3. No other dependencies for the core build.

```bash
python tools/build-all.py                    # manifest, clusters, library, search, cluster pages, doc index
python tools/build-map.py                    # the interactive root map (NOT part of build-all)
python tools/build-sitemap.py 2026-08-28     # pass today's date
```

`build-map.py` is deliberately separate and must be run manually after `build-all.py`, or the map goes stale.

To produce a manual deployment archive (only needed if you are not deploying from git):

```bash
python tools/build-zip.py v70-2026-08-28
```

---

## Deploying

The site is hosted on **Cloudflare Pages**.

- **Framework preset:** None
- **Build command:** *(empty, the build runs locally in Python)*
- **Output directory:** `/`
- **Production branch:** `main`

The workflow is: run the build scripts locally, commit the regenerated output, push to `main`, and Cloudflare deploys automatically.

**After every deploy, hard-refresh (Ctrl+F5).** The site registers a service worker, so a browser will happily serve you a cached copy and make you think the deploy failed.

### Backend

Community features (the trade board and business directory) use **Supabase**. `config.js` holds the project URL and the **publishable/anon key**, which is designed to be sent to the browser and is visible in the deployed source of any static site.

**That key is only safe with Row Level Security enabled on every table.** If you fork or redeploy this, confirm RLS is on before going live. No service-role key, secret key or password belongs in this repository, ever.

---

## Writing a guide

The full standard is in `DOC-STYLE-GUIDE.md`. The essentials:

- **One spine, honestly told:** what people reported → how it was dismissed → what is now on the record → what is still contested. Never present institutional reassurance as an equal truth to a documented harm, but do keep the line clear between established fact and reported-but-unproven.
- **Verify, do not recite.** Check load-bearing facts (dates, Medicare item numbers, dollar figures, whether a law was announced, passed or commenced) against the primary source. Known traps are documented in the style guide.
- **Both sides, so the reader can choose.** Benefits and documented harms. Never one-sided institutional messaging, and never one-sided conspiracy.
- **Real, working links** on every service and source. Link the service name, not an abbreviation.
- **Crisis numbers at the top** of anything safety-adjacent.
- **A "Where to Get Help, State by State" table** covering all eight states and territories.
- **No em dashes.** Commas and full stops.
- End with **"Where the record stands"** and a **Last verified** date.

Adding a guide: write `content/<slug>.js` with a generator script, register it in the `OVERRIDES` dict in `tools/assign-clusters.py`, then run the build.

---

## Licence

This project is deliberately split.

- **Code** (`tools/`, JavaScript, CSS, build scripts): [MIT](LICENSE). Take it, fork it, build your own civic library with it.
- **Content** (`content/`, the guides themselves): [Creative Commons BY-NC-SA 4.0](LICENSE-CONTENT.md). Share and adapt with credit, non-commercially, under the same terms.

The non-commercial term exists so the guides cannot be scraped and resold to the people they were written for.

---

## A note on what this is not

General information only. Not legal, medical or financial advice. Every guide points to the primary sources and to real services, because the aim is to help someone find the right door, not to replace the person behind it.
