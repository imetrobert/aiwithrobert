# aiwithrobert.com — content editing guide

Static site (no framework, no server). Written to be edited in small,
cheap, surgical diffs — read this file first instead of exploring the repo.

**Only two files ever need editing for a content change: `index.html` and
`js/i18n.js`.** Prices, phone number, hours and copy live in those two.
Everything else is either generated from them or infrastructure.

**Never open, read, or edit these — they are generated, and reading them
burns a large amount of context for zero benefit:**

| Generated file    | Built from                       |
|-------------------|----------------------------------|
| `fr/index.html`   | `index.html` + `js/i18n.js` (fr) |
| `js/bundle.js`    | the five `js/*.js` sources       |
| `css/styles.css`  | the six `css/*.css` sources      |
| `favicon.ico`, `favicon-16x16.png`, `favicon-32x32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | `logo.PNG` |

To refresh them after an edit: `python3 scripts/build_fr_page.py`
(the GitHub workflow also does this automatically on push to `main`).

If something breaks (red check, wrong result, no access): `docs/if-something-breaks.md` (open it first).

**Freshness dates are automatic:** `scripts/stamp_dates.py` (run by CI) sets the home-page `lastmod` in `sitemap.xml` and the guide/service pages' `lastmod` and `dateModified` from the date of the last real edit (git history, ignoring the bot's `chore:` commits). `PUBLISHED` in the page builder is the fixed first-publication date. Never edit these dates by hand.

## After any edit (automatic)

Run `python3 scripts/check_site.py` and `python3 scripts/check_content_sync.py` (each prints OK or the exact problem). Push to `main`
and CI does the rest: rebuilds `js/bundle.js` and `css/styles.css`, stamps the `?v=` cache versions (`scripts/stamp_assets.py`, content
hash, never bump by hand), regenerates `fr/index.html` and all guide pages, runs both checks and commits the result.
Step-by-step recipes for the likely edits (change a price or hours, new testimonial, FAQ, guide, wording) are in `docs/common-edits.md`: read that instead of exploring.

## Where content actually lives

**Visible on-page text is split across two files that must always agree:**

1. **`index.html`** — hardcoded English text inside each element. This is
   what search engine crawlers and no-JS visitors see, and what renders for
   a split second before JS runs.
2. **`js/i18n.js`** — the `en:` and `fr:` translation tables. On page load,
   `js/language.js` reads every `[data-i18n="KEY"]` element and overwrites
   its content with `translations[lang][KEY]`. **This is what every
   JS-enabled visitor actually sees, in both languages.**

The file header of `js/i18n.js` calls it "your editorial file" — treat it
as the source of truth for wording. `index.html`'s inline text is a copy
of the `en` block kept in sync for SEO/no-JS purposes only.

**Golden rule: a text change to anything with a `data-i18n="key"` attribute
must be made in BOTH files, or the two will silently diverge** — crawlers/
no-JS visitors will see old text while JS visitors see new text (or vice
versa). This has happened before (see git history) and is easy to miss
because the live JS-rendered page looks correct even when only one file
was edited.

Run this after any text edit — it's cheap and catches drift automatically
so you don't have to re-read both files by eye:

```
python3 scripts/check_content_sync.py
```

It checks: every `data-i18n`/`data-i18n-placeholder` key in `index.html`
exists in both `en` and `fr`, `en`/`fr` have the same key set, and flags
any key whose `index.html` text no longer matches the `en` value.

## Gotchas that break things (detail in the longer notes)
- Photos: your portrait is `profile.jpg` and the hero picture is `users.jpg`, both in the repo root, each with a `.webp` twin the page shows first. Upload the new photo with the SAME file name (GitHub, Add file, Upload files), same proportions (profile 892x910, users 1024x1024), under about 300 KB; the "Make WebP copies" workflow rebuilds the twin. Alt text is hardcoded English in `index.html` (not in `js/i18n.js`). Recipe: `docs/common-edits.md` "Swap a photo".
- Prices: $60 online session, $65 in-home session, $275 Starter package, $500 Complete package, $35 per person group workshop. Recipe: `docs/common-edits.md` "Change a price".
- Phone, email, prices and hours repeat in many places (meta, 6 JSON-LD blocks, `index.html`, `js/i18n.js` en+fr, `js/language.js`, `llms.txt`). Change them everywhere: `grep -rn "514-250-8491" index.html js/i18n.js js/language.js llms.txt`.
- `js/bundle.js`, `css/styles.css`, `fr/index.html` and guide pages are generated: edit the sources and `scripts/articles_data.py`, never the output.
- New inbound button or phone number: add a `data-cap` attribute (at-capacity mode).

## Longer notes (read only when needed): `docs/reference.md`

Sections there: Editing without Claude Code (small copy-paste edits on GitHub from a phone), The French page (`/fr/`, how it is built and
what makes the build fail), Logo, tagline and favicons, Other files (manifest, robots, sitemap, llms.txt).
Short version of the French page: `fr/index.html` is generated, so edit the `fr` strings in `js/i18n.js` and run `python3 scripts/build_fr_page.py` (CI does it on push).

## Longer notes: `docs/reference.md`
Read only the section you need (`grep -n '^## ' docs/reference.md`):
- Facts repeated for SEO (NAP consistency) — update ALL locations
- Build pipeline — never hand-edit generated files
- Guides (articles) — generated, edit the data file
- At-capacity mode (waitlist instead of inbound requests)
- Contact form: saved copy (Inquiries)
- Finding the right key fast

Decisions and history (why things are the way they are; read only when asked why or before reversing a decision): `docs/HISTORY.md`.

## Free Claude (raw links only)
Big files are cut into ~25 KB pieces in `docs/chunks/` (index: `docs/chunks/INDEX.md`, rebuilt on every push by the "Chunks for free Claude" workflow). Never fetch a file over 30 KB whole: open the index, then only the piece you need. Edit the real file, never `docs/chunks/`.

## Handing Robert a fix (change files)
Never ask Robert to hand-edit a file on his iPhone. Give the fix as ONE change file (format and rules:
https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md) and tell him to create it in this
repo as `changes/SHORT-NAME.txt`. The "Apply change file" workflow applies it all-or-nothing, runs this repo's checks
(`python3 scripts/check_site.py && python3 scripts/check_content_sync.py`), commits and restarts the build. Copy FIND text from the current file (or its docs/chunks piece), never from memory.

## Decisions and history
Decisions and history (why things are the way they are; read only when asked why or before reversing a decision): `docs/HISTORY.md`.
