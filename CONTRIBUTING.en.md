# Contributing

[Chinese version](CONTRIBUTING.md)

Thanks for suggesting a project! This list exists to help people find the right code animation tool by **visual style**, so two things matter most: the picture is really drawn by code, and the project is still worth using.

## What gets listed

1. **Frames are drawn or rendered by code.** Projects that make their pictures with video or image generation models aren't listed, and neither are ones that render through Blender or other 3D apps. Skills and films where AI coding agents like Claude or Opus write the code are welcome. They're filed by style as usual, with an extra `"agent": true`.
2. **It was updated within the last year and the repository isn't archived.** However many stars a project has, we no longer add ones that have stopped.
3. **It has enough stars:** 200+ for main styles, 50+ for projects marked `"agent": true`, and 20+ for niche styles. Small and interesting projects are welcome.

## Three tiers: core, active, archive

- **Core:** named in [`data/featured.json`](data/featured.json) and updated within the last year. These come first.
- **Active:** everything else updated within the last year, listed after the core.
- **Archive:** no update in over a year, or archived by its author. These only appear in [`lists/archive.en.md`](lists/archive.en.md) and the relationship graph.

Nobody moves projects to the archive by hand. The weekly refresh works it out, and a project that starts moving again comes back by itself, so please don't delete older projects from `data/projects.json`.

The exact checks are in [`scripts/rules.py`](scripts/rules.py) and run every week when the data refreshes.

## The easy way: open an issue

Under [Issues](../../issues/new/choose), pick "Suggest a project" and give the repository URL and style. The maintainer fills in the rest.

Every Monday an automatic "weekly candidates" issue lists projects that were found but aren't listed yet. Help judging them is welcome.

## Open a pull request

1. Add an entry to [`data/projects.json`](data/projects.json):

   ```json
   {
     "repo": "owner/name",
     "name": "Display name",
     "tags": ["mg", "type"],
     "lang": "TypeScript",
     "use": "Music videos · Short videos",
     "use_en": "MV · Shorts",
     "desc": "(optional Chinese description)",
     "desc_en": "One sentence on what kind of picture it makes.",
     "note_en": "(Optional) Anything to warn about, like license limits or an optional generation feature.",
     "license": null,
     "stars": 0,
     "pushed_at": "2026-01-01",
     "archived": false
   }
   ```

   `tags` are the `key` values in [`data/styles.json`](data/styles.json). You can list several, with the main style first. Styles with `"zone": "niche"` are niche styles. `stars`, `pushed_at`, `archived` and `license` can be anything, because the next step refreshes them. Set `added` to the day you add the project (`YYYY-MM-DD`); the Latest window on the site and the Latest additions section in the README sort by it. If you leave it out, the weekly refresh fills in the date it runs.

   The site and README exist in Chinese and English. `name`, `desc`, `use`, `note` and `lang` each have an optional `*_en` field. `desc` and `use` are required by the build, so if you don't write Chinese, put the English text in both and the maintainer will translate it.

2. If it relates to a listed project (built on it, a plugin for it, similar to it), add an entry to [`data/relations.json`](data/relations.json):

   ```json
   {"from": "owner/name", "type": "plugin", "to": "mrdoob/three.js", "note": "(Chinese note)", "note_en": "One short clause."}
   ```

   `type` is one of: `fork`, `built_on`, `plugin`, `official`, `uses`, `data`, `alt`, `pair`, `author`.

   If it is a good project for making videos with three.js, you can also add it to the three.js Film Channel in [`data/channels.json`](data/channels.json): add `{"repo": "owner/name", "why": "(Chinese)", "why_en": "Why it belongs in the channel."}` to a fitting group. The project must already be listed in `projects.json`.

3. Refresh the data and rebuild the READMEs and web page:

   ```bash
   python scripts/update_stats.py   # optional: needs network, export GITHUB_TOKEN=... first
   python scripts/build.py
   ```

4. Commit your changes under `data/`, plus the regenerated `README.md`, `README.en.md`, `styles/`, `lists/` and `docs/index.html`.

Please don't edit the READMEs, `styles/`, `lists/` or `docs/index.html` by hand. They're generated, and the next build overwrites them. The README is only the way in: each style's table is in `styles/<style>.en.md`, and the topic lists (all projects, AI writes the code, three.js, relationships) are in `lists/`.

Projects we looked at and decided against go in [`data/excluded.json`](data/excluded.json) with a reason, so automatic discovery stops suggesting them.

## Picks for each style

The 3D style gateway at the top of the web page has a gallery for every style that shows its core projects, and the names under each picture in the README and the "Core" table on each style page use the same list. It lives in [`data/featured.json`](data/featured.json): list 3 to 6 projects per style, best first. Each one must already be listed and carry that style's tag, or the build skips it with a warning. Projects that move to the archive drop out by themselves, and if fewer than 3 are left, the most-starred active ones fill in.

The gateway's code is in [`site/gateway.js`](site/gateway.js) and is inlined into the page at build time.

## Adding a style

Add an entry to `data/styles.json` (with `"zone": "niche"` for a niche style), and write a thumbnail function for it in the `SW` object in [`site/template.html`](site/template.html), using a 240×96 canvas. Then run:

```bash
pip install playwright && playwright install chromium
python scripts/build.py
python scripts/render_swatches.py   # regenerates the thumbnails, banners and graph images in assets/
python scripts/build.py
```

## Tips for descriptions

- Say **what kind of picture it makes**, not just the technology.
- One or two sentences is enough.
- If it has license limits (paid commercial use, AGPL, non-commercial), only works on one system, or has an optional generation feature, put that in `note_en`.
