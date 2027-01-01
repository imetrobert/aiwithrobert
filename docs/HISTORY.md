# History and decisions (for free Claude)

Read this only to learn WHY something is the way it is, or before reversing a decision. The current rules and recipes are in `CLAUDE.md` and `docs/common-edits.md`; always open the real file before editing. Condensed on 2026-12-01 from Robert's working notes. This repo is public, so no personal, financial or account details are kept here. When a significant change is made, add one dated line at the end.

## What this is
seniors.aiwithrobert.com (repo imetrobert/aiwithrobert): bilingual EN/FR static site for personalised one-on-one AI tutoring for seniors in Montreal. Differentiator: one-on-one in-home help versus group entertainment-style workshops.

## Decisions and why
- URL decides language (`/` English, `/fr/` French). `fr/index.html`, `js/bundle.js`, `css/styles.css` and guide pages are generated; edit the sources and run/let CI run `scripts/build_fr_page.py`.
- Wording says "bookings", not "students". Montreal leads, Cote Saint-Luc is the home base (2026-11-23): headlines and meta lead with Montreal; the address stays Cote Saint-Luc to match the Google Business Profile.
- Only this site has a Google Business Profile (decision 2026-11-13: none for Business or the hub).
- Testimonials are no longer hand-written (2026-11-17): they come from the toolkit and a daily "Sync testimonials" workflow bakes them in; section hides when none are published.
- Contact form: formsubmit.co email plus a copy saved to Supabase (site_inquiries). The "still needed" box appears only after Send is tapped with something missing.
- At-capacity mode (js/capacity.js, not in the bundle; data-cap attributes) switches the site to a waitlist from the toolkit's Site availability screen.
- Analytics: GA4 tag in the shared property with `site: 'seniors'`; js/hits.js anonymous counters; `?countme=1` opts a device out.
- Video: intro video on YouTube (channel AI with Robert for Seniors); #video section English only (dropped from /fr/ by build_fr_page.py).
- SEO/AIO: disambiguation from the unrelated aiwithrobert.live, llms.txt definition, WebSite schema. Freshness dates are automatic (stamp_dates.py).
- Hardening for free Claude: scripts/stamp_assets.py, scripts/check_site.py, build-assets.yml runs the builders and checks; CLAUDE.md slimmed (long notes in docs/reference.md).

## 2026-12-02: change-file robot
- Fixes from free Claude now arrive as change files pasted into changes/ (guide: docs/CHANGE-FILES.md in aiwithrobert-root). .github/workflows/apply-changes.yml calls the shared robot, which runs this repo's checks and restarts its build/deploy workflows. Robert never hand-edits code on the iPhone.
- 2026-12-02: change-file robot live test in this repo (line added by the robot).
- 2026-12-03: change-file robot test after the build-check update (no site change).
- 2026-12-03: new .github/workflows/red-log.yml: when any workflow here fails, the shared robot in aiwithrobert-root writes its error lines to docs/LAST-RED-RUN.md (free Claude reads that instead of Robert copying logs). Change files may use REPLACE ALL IN (same text in many files). The robot rebuilds the bundle, CSS and French page (scripts/build_bundles.sh) before its checks.
- 2026-12-03: recipe "Fix how a page looks on a phone" added to docs/common-edits.md.
- 2026-12-04: change-file robot run to replace the deliberate failed test run of 2026-12-03 (no site change).
- 2026-12-05: price recipe heading is now just "Change a price" (its page name in the hub held the prices, so changing a price would have broken the prompt link); the replace-everywhere block now also updates the CLAUDE.md "Prices:" line.
- 2026-12-05: "Clean merged branches" now also runs by itself every Sunday (same file in every repo) and never deletes restore/* branches; before, it only ran when tapped, so about 30 merged branches had piled up across the repos.
- 2026-12-27: Seniors rates now have one labelled home (price section, with a note that they are not Business rates); dollar figures removed from the four FAQ answers, the three summaries, the FAQ search data and llms.txt, which point to #pricing instead. No amount changed.
- 2026-12-27: the price section note links to the Business site with ?lang=en from both languages, so it always opens in English.
- 2026-12-27: French wording: the tutoring service is now called "tutorat" everywhere (23 places said "tutoriel", which means a how-to tutorial). None was a real how-to, so none was left.
- 2026-12-28: added Montreal-Ouest, Côte-des-Neiges and Pointe-Claire to the service area (JSON-LD, hero, FAQ, footer, llms.txt, EN and FR). Video transcripts left as spoken.
- 2026-12-28: added the LinkedIn company page to the Seniors business's own sameAs list, to match the Business site and the hub.

- 2026-12-30 [Instinct]: added the "Decisions and history" pointer above to CLAUDE.md, the same line the other five repos already carry, so a change starts by reading docs/HISTORY.md instead of re-deciding something already settled. No other file touched.
- 2027-01-01 [Claude]: removed the free 30-minute discovery call offer everywhere on the Seniors site (EN, FR, guides, llms.txt, video transcript text) and replaced it with plain booking wording. Pricing unchanged. The intro video itself still says it until it is re-recorded.
- 2027-01-01 [Claude]: Robert's decision: the free 30-minute discovery call / appel découverte gratuit offer is now business-only. Do not add it back to the Seniors site. Every such offer was removed in both languages (homepage, guide articles, llms.txt, meta, JSON-LD, FAQ) and replaced with booking wording "Book Your First Lesson" / "Réservez votre première leçon". Verified live on all pages, pricing and contact details unchanged. The intro video audio still mentions the free call; Robert accepts that for now.
