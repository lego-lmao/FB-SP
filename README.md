# FBSP — Facebook Selling & Posting System

Keeps a car dealership's inventory listed on a salesperson's Facebook Marketplace and shared into Facebook groups, with a daily price/inventory check, a clean listing template, location rotation, and a tracker file. Runs through Claude (Chrome + a connected computer).

## Get started — see GETTING_STARTED.md for the full walkthrough (2 minutes)
1. Download this repo (green **Code** button → Download ZIP, or `git clone`).
2. Open a new Claude chat (Claude Code / Cowork with Claude in Chrome connected).
3. Paste the whole contents of `FBSP.md`.
4. Type: **setup FBSP**
5. Claude interviews you (your name, phone/extension, dealership, website, groups, command names, schedule) and builds YOUR personal copy. Nothing is posted during setup.

## The workflow
![FBSP workflow](docs/workflow.png)

Detailed if/then flows: `docs/daily-check.png` and `docs/posting-loop.png` (also shown in GETTING_STARTED.md).

## What's in here
- `FBSP.md` — the master file (rules + onboarding + procedures)
- `config.example.json` — what your answers look like once saved
- `templates/` — listing template, tracker header, daily-check task prompt
- `scripts/` — the whole pipeline: scrape_inventory.py, fetch_vdps.py, extract_prices.py, compare.py, build_assets.py, build_spec.py, add_tracker_row.py, build_dashboard.py, plus the Chrome helpers fb_helpers.js, fb_selling_scan.js, fb_delete_helper.js
- `CHANGELOG.md`, `VERSION`

## Procedures (default names, renameable in setup)
FBS&P (post), Piccolo (daily check: prices, sold, new cars, 30-day relists, updates all files), Goku (2-hour marathon), Vegeta (clicks review, then improves the rules).

## Updating
Just tell Claude **update FBSP**. It checks this repo for a newer version, shows what changed, backs up your files, and updates only what's new. Your answers, command names, groups and tracker are kept. (No re-download needed. If Claude can't reach GitHub, download the ZIP and paste the new `FBSP.md`, or run `git pull`.)

## Safety
Claude never enters passwords, never creates ads, never posts duplicates, and stops on any Facebook warning. Only list inventory you are authorized to list. Facebook's rules can change; you use this at your own risk.

## Before making this repo public
Do not commit your own `config.json`, tracker CSV, phone numbers, photos or saved site pages. A `.gitignore` is included.
