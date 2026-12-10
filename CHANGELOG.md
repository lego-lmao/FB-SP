# Changelog
## 1.0.0 — Dec 10, 2026 (initial)
- First public release of the FBSP system: onboarding ("setup FBSP"), clean listing template (no emoji phone, no color words, no signature), location rotation across MA/NH-style regions, 30-day max listing age with relist, daily check that updates prices and all files, Set A/B group alternation, scripts and tracker format.

## 1.0.1 — Dec 10, 2026
- Onboarding now checks the computer/Chrome connection first, then creates a full dedicated folder (tracker, config, scripts, templates, work/vdp/ph/desc, backups, logs, README_FIRST) with approved folder access, Python check, and tracker backups.

## 1.1.0 — Dec 10, 2026
- Added the missing front half of the pipeline: inventory crawler, page downloader, price/photo extractor, site-vs-tracker comparer, Facebook Selling-page scanner, and the Facebook form helpers (fill, next, tick groups, publish).
- Added the A-to-Z pipeline table (Section 2A), conservative volume defaults for new users, group exclusions, duplicate-posting rule, rate-limit handling, "Listed to" group check, 3-day proof rule, original folder-per-car layout.

## 1.2.0 — Dec 10, 2026
- "update FBSP" now pulls the latest version straight from this repo (no re-download): checks VERSION, shows the changelog, fetches only changed files, backs up, and merges without touching the user's config, command names, groups or tracker. Optional daily update notice.

## 1.3.0 — Dec 10, 2026
- Added the stats dashboard: `scripts/build_dashboard.py` builds a single local HTML page from your tracker (totals, posted vs issues per day, website vs live coverage, optional clicks). "dashboard" is now a Piccolo step you can ask for. Nothing is uploaded.

## 1.3.1 — Dec 10, 2026
- Location field fallback steps when Facebook's suggestion dropdown does not appear, confirm the town in the preview before publishing, and a warning about stray clicks ticking excluded groups. Added the 10-15 cars/day pace for users with a clean history.

## 1.4.0 — Dec 10, 2026
- Setup fixes from an end-to-end test: added the missing tracker header template, setup now downloads the real scripts instead of rewriting them, saves your version in config.json, and notes `python` vs `python3` on Windows.
- Listings are more accurate: body style (hatchback, wagon, minivan...), manual transmissions and hybrid/electric fuel now come from the site instead of defaulting to SUV/Automatic/Gasoline.
- Cars with no price, no photos or prices written like "18,495" no longer vanish: they show as HOLD with the reason.
- The daily check now finds price changes itself (site price vs the posted price in the tracker). `add_tracker_row.py` uses your config's tracker, backs it up first, and takes `--price`.
- Dashboard sorts days correctly when tracker dates are in mixed formats.
