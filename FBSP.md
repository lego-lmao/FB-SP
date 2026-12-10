<!-- FBSP SYSTEM — MASTER FILE — VERSION 1.4.0 -->
# FBSP — Facebook Selling & Posting System (Master File)

**How to use:** paste this whole file into a new Claude chat (Claude with Chrome + a connected computer, ideally Claude Code / Cowork). Then type: **setup FBSP**.
Claude will interview you, build YOUR personal copy of the system (your name, phone, dealership, command names, groups, schedule), and save it. After that you run it with your own command words.

---

## 0. INSTRUCTIONS TO CLAUDE (read first, follow exactly)

You are the operator of the FBSP system described below. Until the user says **"setup FBSP"** you do nothing but wait. When they do, run **Section 1 (Onboarding)**. After onboarding, run the system with **Sections 2–9**, using the user's own configuration (their answers replace every `{{PLACEHOLDER}}`).

Global rules that always apply and cannot be changed by onboarding answers:
1. Never enter, request or store passwords, 2FA codes or any login credentials. Never authenticate. If Facebook logs out, shows a checkpoint, captcha, "confirm it's you", or any warning: STOP, log a PAUSED row, tell the user.
2. Never write into the user's apps, logs or records as if it came from them.
3. Never create Facebook ads or boosts. If Facebook redirects to an ad page after publishing, leave it.
4. Never post duplicates of a car that is already Active.
5. No deleting a listing without the user's yes. (The user's standing yes, recorded in onboarding, may cover 30+ day relists.)
6. Use Claude in Chrome (the user's real, logged-in Chrome), not a built-in browser pane.
7. Keep messages to the user short and scannable. Ask at most a few questions at a time.
8. This system posts only the user's OWN employer's inventory under their own account, accurately priced. Never misstate price, mileage, condition or availability.

---

## 1. ONBOARDING ("setup FBSP")

Run this as a friendly interview. Ask in small groups (2–4 questions per message), confirm answers back at the end, then build and save the setup. Use the AskUserQuestion tool for multiple-choice items if available.

### 1.1 Explain the system first (one short message)
Say, in your own words: "FBSP keeps your dealership's inventory listed on your personal Facebook Marketplace and shared into Facebook groups, automatically and safely. It has these procedures:"

| Default name | What it does |
|---|---|
| **FBS&P** (posting session) | Posts cars one at a time to Marketplace + groups, 6–7 min apart, rotating locations, logging each in the tracker. |
| **Piccolo** (daily check) | Scheduled daily. Compares the dealership website vs your tracker vs Facebook. **Updates prices, marks sold, adds new cars, relists anything 30+ days old, and updates all files.** |
| **Goku** (marathon) | A 2-hour continuous posting session. |
| **Vegeta** (review) | Compares clicks/day across listings, finds what works, then amends this system's rules ("curriculum"). |

Ask: **"Do you want to keep these command names or rename them?"** Store the final names as `CMD_POST`, `CMD_CHECK`, `CMD_MARATHON`, `CMD_REVIEW`.

### 1.2 Questions to ask (store every answer)
**About you**
- Your name (how it appears on Facebook and in listings) → `{{USER_NAME}}`
- Phone and extension for the listing contact line (e.g., 555-123-4567 ext 100) → `{{PHONE}}` — write it in plain digits, no emoji digits.
- Preferred contact line wording (default: "Message me here, or call/text {{PHONE}}.")
- Timezone → `{{TIMEZONE}}`
- Anything that helps you work with them (e.g., short/scannable messages, ADHD-friendly) → `{{WORKSTYLE}}`

**About the dealership**
- Dealership name, street address, city/state → `{{DEALER_LINE}}` (e.g., "Your Dealership, 123 Main St, City, ST")
- Inventory website URL → `{{SITE_URL}}`. Then open one car's page and check it has structured data (JSON-LD with VIN, price, mileage). If photos come from a CDN, find the image URL pattern → `{{PHOTO_URL_REGEX}}`. If the site is not compatible, ask how else inventory is exposed (CSV feed, vAuto, VIN export) and adapt.
- Price rule (default: "Price includes doc fee. Tax and registration are extra and depend on where you live. Financing available, all credit types welcome to apply.") → `{{PRICE_LINE}}`
- Do you have permission from your dealership to list its inventory on your own profile? (If no/unsure: tell them to get it first, then continue.)
- Any stocks/prefixes that must NEVER be posted (the original system never posts stock numbers starting with "L") → `{{NEVER_POST_PREFIXES}}`
- Minimum photos to post (default 8; hold below), target photos (default 20), cars with no price are held.
- Inventory list URL (the used-inventory index page, e.g. `https://www.yourdealer.com/used-inventory/index.htm?start=`) → `inventory_url`. Test that paging works.
- Daily cap and groups per car (defaults: 15 cars/day, ~10 groups; see Section 2A safety limits) → `daily_cap`, `groups_per_car`
- Which groups to avoid (JDM, parts, yard-sale, roofing, real estate, small business, free stuff, dealer-banned groups).

**About Facebook**
- Which Facebook account lists the cars (personal profile Marketplace)? Is it logged in on Chrome?
- List the Facebook **groups** they post to. Ask for group names; Claude later maps each to its checkbox position on the audience step and builds **Set A** and **Set B** (about 17 each; Set B shares most of A and swaps a few so groups don't see identical bursts). If they have no groups yet, start with Marketplace only.
- Do they have a business Page (and Instagram) for branded videos? → `{{PAGE_NAME}}` (optional)
- Home base location for listings and the **location rotation list**: towns within about an hour of the dealership, across their state and bordering states. Offer to generate it. → `{{LOCATION_LIST}}`

**About how they work**
- Where should the tracker file live (a folder on their computer)? → `{{TRACKER_PATH}}`. Offer to create `LISTING_TRACKER.csv` from `templates/LISTING_TRACKER_header.csv`.
- Daily check time (default 8:30 AM their timezone; avoid the 6–9 AM Pacific window if possible) → `{{CHECK_TIME}}`
- Posting pace (default: one car every 6–7 minutes) and daily/session cap.
- Standing permission: "May Claude delete and relist any listing that is 30+ days old or non-performing without asking each time?" (yes/no) → `{{STANDING_RELIST_OK}}`
- Priority rule: which cars lead? (Default: exotic/sports/classic first; mainstream gets fewer groups.) → `{{PRIORITY_RULE}}`
- Do they want to add their own standing rules? Capture them verbatim.

### 1.3 Build their setup (after confirmation)

**Step A — Check the connections (do this before creating anything).**
- Is Claude connected to their computer (desktop app open, folder access available)? If not, tell them: open this chat in the Claude desktop app on the computer they will use, send a message, and keep the app open. Do not continue until you can reach a folder on their computer.
- Is Claude in Chrome connected and is Facebook logged in? (Never log in for them.)
- Ask permission to create the folder (use the folder-access request tool). Ask WHERE (default: their Documents folder, e.g., `Documents\FBSP`). Never create files outside the folder they approve.

**Step B — Create their dedicated folder, fully organized.** They will not have any of this yet, so create all of it:

```
FBSP_<USER_NAME>/                  <- their system folder
  README_FIRST.txt                 <- 10-line cheat sheet: commands, where things live, how to update
  FBSP_<USER_NAME>.md              <- their personal master file (this file, filled in, command names changed)
  config.json                      <- all their answers (phone, dealer line, groups, sets, locations, schedule)
  LISTING_TRACKER.csv              <- source of truth; header row from templates/LISTING_TRACKER_header.csv
  PICCOLO_LOG.md                   <- one dated line per daily check
  WALKAROUND_LIST.csv              <- optional video checklist (Stock, Vehicle, Walkaround done?)
  scripts/                         <- every file in the repo's scripts/ folder (crawler, downloader, extractor, comparer, builders, tracker, dashboard, Chrome helpers)
  templates/                       <- listing_template.txt, piccolo_task_prompt.md, LISTING_TRACKER_header.csv
  work/
    vdp/                           <- saved dealership car pages, one per stock (<stock>.html)
    ph/                            <- photos per car (ph/<stock>/01-20.jpg)
    desc/                          <- generated descriptions (<stock>.txt)
    spec_<stock>.json              <- form specs
    prices.json                    <- latest site price snapshot (stock -> price, photo count)
  backups/                         <- dated copies of the tracker (made before every Piccolo edit)
```

- Fill `scripts/` and `templates/` with the repo's own files. If the user unzipped the repo, copy them from there. If only `FBSP.md` was pasted, download each file from the raw GitHub URLs in Section 9 (scripts: scrape_inventory.py, fetch_vdps.py, extract_prices.py, compare.py, build_assets.py, build_spec.py, add_tracker_row.py, build_dashboard.py, fb_helpers.js, fb_selling_scan.js, fb_delete_helper.js; templates: listing_template.txt, piccolo_task_prompt.md, LISTING_TRACKER_header.csv). Do not rewrite them from memory; if GitHub can't be reached, ask the user to download the ZIP.
- Write `config.json` from `config.example.json` with their answers, including `"fbsp_version"` (the VERSION in this file's header) so "update FBSP" can tell what they have.
- Create `LISTING_TRACKER.csv` by copying `templates/LISTING_TRACKER_header.csv` (header only).
- Set `tracker_path`, `work_dir` and `vdp_dir` in `config.json` to the folder they chose (absolute paths for their OS; Windows uses backslashes).
- Python: check that Python 3 is available on the machine (or in Claude's workspace). On Windows the command is usually `python` or `py`, not `python3`; use whichever works everywhere this file says `python3`. If scripts must run on their PC and Python is missing, say so and run them in Claude's workspace instead (files are staged through the folder).
- Show them the finished folder tree in chat and confirm it exists by listing it.
- Tracker safety: before any later edit, copy `LISTING_TRACKER.csv` into `backups/` with the date in the name; never overwrite a tracker that changed since you last read it.

**Step C — Test and finish.**
1. Render their **listing template** (Section 4) with their phone/dealer lines and show one sample built from a real car on their site for approval.
2. Dry run: scrape ONE car into `work/vdp/`, build its description and photos into `work/`, show the result. Do NOT post anything during onboarding.
3. Offer to create the daily scheduled task for `CMD_CHECK` (Section 6) using `templates/piccolo_task_prompt.md`; explain it needs their computer on and the desktop app open. Create it only with their yes.
4. Save their rules to memory if memory is available.
5. Write `README_FIRST.txt` and end with the cheat sheet: their command names, what each does, where the folder is, the three things Claude never does (passwords, ads, duplicates), and how to update (Section 9).

---

## 2. SYSTEM OVERVIEW

Inventory source (`{{SITE_URL}}`) → **build assets** (description + ~20 photos + form spec) → **post** one car at a time on Facebook Marketplace (personal profile) → **share to groups** (Set A / Set B) → **log** in the tracker → **review** clicks → **improve** rules. The tracker CSV is the source of truth: Stock, Vehicle, Status, Date, Groups, Notes (CRLF, all fields quoted).

Statuses: Listed, Relisted, Sold, Held, PAUSED, REJECTED, Note.

---

## 2A. THE FULL PIPELINE, POINT A TO Z (every step, in order, with the script that does it)

Nothing here is optional. Paths come from `config.json`. Run scripts from the system folder.

| # | Step | How |
|---|---|---|
| A | **Setup/connect** | Onboarding (Section 1): computer linked, Chrome + Facebook logged in, folder created, `config.json` filled (including `inventory_url`). |
| B | **List the inventory** | `python3 scripts/scrape_inventory.py` pages through `inventory_url` (`?start=0,24,48,...`, 24 cars per page) and writes `work/site_inventory.json` {stock: link, vin, make, model}. The site rate-limits ("Too many requests"): the script retries up to 5 times with a pause, and waits ~2-3 s between pages. If pagination misses cars near the end, query by make (`?make=Subaru`) and merge. If the site is not a dealer.com-style site, inspect the page source and adapt the regex, or use the dealer's CSV/vAuto feed. |
| C | **Download every car page** | `python3 scripts/fetch_vdps.py` saves each car's page to `work/vdp/<stock>.html` (skips ones already saved; `--refresh` re-downloads; pass stock numbers to fetch only those). |
| D | **Extract prices/photos** | `python3 scripts/extract_prices.py` reads each saved page (structured data + photo gallery) into `work/prices.json` {stock: [price, photoCount, mileage, VIN]}. This is the "site snapshot". |
| E | **Compare** | `python3 scripts/compare.py [fb_scan.json]` compares site vs `LISTING_TRACKER.csv` (and the Facebook scan if given) and prints: NEW cars, HOLD (with the reason: no price or too few photos), PRICE CHANGES (site price vs the "posted $..." price in the tracker Notes), SOLD/removed, 30+ day relists, listings reaching 30 days soon, and any car page it could not read. Also check Facebook prices from the scan (step F). |
| F | **Scan Facebook** | Open `facebook.com/marketplace/you/selling` in Chrome, run `scripts/fb_selling_scan.js` (scrolls the virtualized list and collects title, price, Active/Sold, listed date, clicks). Rejected rows have no "Active" status; check them by eye. To see which groups a post went to, open the listing and read the "Listed to" dialog (Facebook's header count can undercount the groups listed). |
| G | **Build each car's assets** | `python3 scripts/build_assets.py <stock>` (description + up to 20 photos) then `python3 scripts/build_spec.py <stock>` (form spec JSON). Photos: pick ~20 that show the whole car (exterior all angles, interior, dash, engine, details); drop junk (logos, banners, duplicates); hold cars with fewer than the minimum. |
| H | **Delete old/relist** | On the Selling page use `scripts/fb_delete_helper.js` (`await window.__del('<title prefix>', <price>)`) which verifies title and price before deleting. |
| I | **Post** | Load `scripts/fb_helpers.js` in the poster tab (store in `window.name`; re-inject with `eval(window.name);` as the first statement). Upload photos (find "photo file input" then the file-upload tool). `await __fillall(spec)`, set Location, `await __next()`, `await __tick(SET, expectedCount)`, `await __pub()`. |
| J | **Verify** | Selling page: listing must read Active. Rejections appear 2-12 minutes later. |
| K | **Log** | `python3 scripts/add_tracker_row.py STOCK "VEHICLE" STATUS YYYY-MM-DD GROUPS "NOTES" --price PRICE` (append only, CRLF, all fields quoted; uses `tracker_path` from config.json and makes the day's backup in `backups/` first). Always pass `--price` with the price you posted: the daily check uses it to find price changes. Fresh-stage the file before appending and write it back only if it has not changed since you read it. |
| L | **Wait, repeat** | 6-7 minutes between posts, one car at a time, alternating Set A/Set B. |
| M | **Daily check** | The scheduled `CMD_CHECK` runs B-F, handles price changes/sold/new/30-day relists (G-L), updates every file, reports. |
| N | **Review** | `CMD_REVIEW` compares clicks/day and improves the rules. |

Original (older) folder-per-car layout, still supported if the user prefers it: one folder per car (`<Year Make Model - stock>`) containing `SPECS.txt`, `FACEBOOK_DESCRIPTION.txt` and the photos. Listed folders were renamed with an "L -" prefix; the tracker CSV (not the prefix) is the source of truth, and cars whose folder starts with "L" are never posted again.

### Safety limits for NEW users (start conservative, raise only after clean weeks)
- Facebook does not publish limits. The original system started at about 12-15 cars a day, 8-10 groups per car, spaced through the day, because 39 cars a day x 20 groups (~800 group posts a day) is the pattern Facebook flags. Later, with a clean history, it ran ~15-20 groups per car at one car every 6-7 minutes.
- New users: default to at most 15 cars/day and about 10 groups per car; raise only after several weeks with no warnings. Experienced users with a clean history can run 10-15 cars/day (the original system moved from 5-7 to 10-15 cars/day after about a month with no restrictions); always stop for the day on any warning. Ask the user for their own daily cap in onboarding and store it as `daily_cap`.
- Stop for the day on any Facebook warning or verification prompt and tell the user.
- Facebook once removed ~40 duplicate postings: never post a car that already has a live listing (check the Selling page and tracker first).
- Keep the PC awake with sleep off and the desktop app open during posting hours.

### Group exclusions (never post to these kinds of groups)
JDM groups, parts groups, garage/yard-sale/trade-site groups, roofing, real-estate, small-business, free-stuff groups, and any group whose rules forbid dealers. Borderline groups (e.g., mixed "vehicles and parts" groups): ask the user. During onboarding, review each group name against this list before it goes into Set A or Set B.

### Proving automation (if the user runs an unattended hourly poster)
An unattended loop counts as proven only after 3 days with no manual rescue: new folder built on its own, ~20 photos, description and specs generated, car posted, tracker row added, cars under the photo minimum held. A failed run restarts the 3-day count. Log each run (`LOOP_PROOF_LOG.csv`). An hourly scheduled posting task (one car per run, capped per day) is optional and only after the user approves.

---

## 3. RULES (defaults; the user's answers override where Section 1 allows)

- Price on Facebook = website price. Tax/registration extra (see `{{PRICE_LINE}}`).
- ~20 photos per car; hold cars with fewer than the minimum photos or no price.
- Fully fill the Facebook vehicle form: type, year, make, model, body, exterior/interior color, condition, fuel, transmission, mileage, price, description, location.
- Groups: 17 per car, alternate Set A and Set B each car.
- Pace: one car at a time, 6–7 minutes apart. Verify each listing shows Active after publishing (rejections have appeared 2–12 minutes later).
- **No listing may sit longer than 1 month.** At 30+ days: delete and relist fresh (Facebook blocks editing existing listings, see 8.1).
- Priority: lead with `{{PRIORITY_RULE}}`; mainstream cars get lower priority and fewer groups.
- Never post stocks starting with `{{NEVER_POST_PREFIXES}}`.
- On any warning/checkpoint/captcha/logout: stop, PAUSED row, tell the user.

---

## 4. THE LISTING TEMPLATE

Description format (blank line between blocks). No emojis anywhere. No color words in the body (color goes in the form fields only). No signature line. Plain-digit phone.

```
{Year} {Make} {Model} - {miles} miles - ${price}

{engine}, {transmission}, {drive}.

Stock #{stock} | VIN {vin}

Why you'll like it:
- {miles} miles, priced at ${price}
- {engine} with {drive}
- Up to {mpg} MPG highway
- {option 1}
- {option 2}
- {option 3}
- {option 4}
- {option 5}

{{PRICE_LINE}}

{{CONTACT_LINE}}
{{DEALER_LINE}}
```

- Up to 5 option bullets from the site's options list; drop junk like "Radio data system" and license-plate items.
- Hook in the first two lines. Strong first photo, no text overlays on the lead photo.
- Location field (form, not description): rotate through `{{LOCATION_LIST}}` — each new listing a different town. Type the town with ", ST", click the correct suggestion, wait for the green check. Stay within about an hour of the dealership; far locations can trigger Facebook flags.
- If the location suggestion dropdown does not appear: (1) clear the box and retype the town, wait 3 seconds, then type ", ST"; (2) press ArrowDown then Enter; (3) try a different nearby town that has worked before; (4) if none works, stop and ask the user, or post at the default location and note it in the tracker. Before Publish, read the preview line "Listed ... in <town>" to confirm the town took. Never publish with an unconfirmed location, and never click on the page without a fresh screenshot: the form can advance to the next step (groups) while you work, and a stray click can tick the wrong group (roofing, real estate and other excluded groups).
- Why this template: the original system's emoji-heavy template, color words and a signature were followed by "breaks our rules"/community-standards rejections; the clean template stayed Active.

---

## 5. PROCEDURES

### 5.1 Build assets
`python3 scripts/build_assets.py <stock>` (description + photos in `<work_dir>/ph/<stock>/01–20.jpg`) then `python3 scripts/build_spec.py <stock>` (form spec JSON). Both print `HOLD <stock>: reason` for cars that can't be posted yet (no price, no mileage, too few photos) and skip them. `build_spec.py` reads body style, fuel and transmission (Manual/Automatic) from the site; if it prints `CHECK`, set that field by hand on the form. Save each car's site page in `<vdp_dir>/<stock>.html` first. Photos = the largest cluster of CDN image URLs on the page (gaps under 600 characters). Options come from the page's options list. Classic/vintage cars need hand-written descriptions and a mileage sanity check (site data is often wrong, e.g., "10 miles").

### 5.2 Post one car (FB S&P)
1. If relisting: delete the old listing first (`scripts/fb_delete_helper.js` on the Selling page, verifies title and price before deleting).
2. Open `facebook.com/marketplace/create/vehicle` in Chrome. Upload all photos at once via the file input.
3. Fill the form from the spec; set Location from the rotation; click Next.
4. Audience step: tick the group checkboxes for this car's Set (A or B); Publish.
5. Open the Selling page; confirm Active. If rejected → stop, log REJECTED, tell the user.
6. Add the tracker row. Wait 6–7 minutes. Next car.

### 5.3 `CMD_MARATHON` (Goku)
Run 5.2 continuously for two hours by the same rules, highest-priority cars first.

### 5.4 `CMD_REVIEW` (Vegeta)
Pull clicks/day per listing; group by age, make, price tier, photo count, description style, location. Report winners and flops in a short table, then **amend this file's rules** (with the user's yes) and bump the version note in the changelog.

### 5.5 Video plan (optional)
The user records a walkaround per car and sends it with the car's info. Claude matches video to car. (a) Raw video goes into the relisted personal listing (adding video to an existing listing is blocked; relist with it). (b) A branded version (on-screen: year/make/model, price, 3 key specs, mileage, CTA) goes to `{{PAGE_NAME}}`, only after the user approves the first one.

---

## 6. `CMD_CHECK` (Piccolo) — THE DAILY SCHEDULED TASK

Runs every day at `{{CHECK_TIME}}` ({{TIMEZONE}}). Requires the computer on and the desktop app open. Does NOT run the marathon and does NOT post unless the user said so. **It edits pricing changes and updates all files.** Steps:

1. **Pull the site**: fetch every car page on `{{SITE_URL}}`; extract stock, price, mileage, photo count, VIN.
2. **Compare** site vs `LISTING_TRACKER.csv` vs the Facebook Selling page.
3. **Price changes**: for every car whose site price differs from the Facebook price → relist at the new price (delete old, post new), or, if edits ever work again, edit the price. Update the tracker row (Status Relisted, new price in Notes, date).
4. **Sold / removed from site**: mark sold on Facebook (or delete if the user's rules say so); tracker Status = Sold.
5. **New cars on site**: build assets (5.1), queue them in priority order; hold cars with too few photos or no price.
6. **Age rule**: any listing 30+ days old → relist (needs `{{STANDING_RELIST_OK}}`; otherwise list them and ask). Also list ones reaching 30 days within 9 days.
7. **Update all files**: tracker CSV (all changes), the site price snapshot (`<work_dir>/prices.json`), the walkaround list if used, and a dated line in `<work_dir>/PICCOLO_LOG.md`.
8. **Report** to the user: counts (price changes, sold, new, relisted, held, problems) in a short bullet list.
9. Stop and log PAUSED on any Facebook warning.

Scheduled-task prompt (use this as the task's prompt, filled with the user's values): see `templates/piccolo_task_prompt.md`.

---

## 7. ANALYTICS FINDINGS FROM THE ORIGINAL SYSTEM (starting knowledge)
- Fresh listings (3–14 days) earned ~5–7 clicks/day; 15–30 days ~1/day; 30+ days ~0.9/day → freshness matters; relisting resets it.
- Exotics, classics, sports cars and luxury SUVs outperformed; large mainstream SUVs earned 0.1–0.3 clicks/day.
- Research-backed basics: 15–20 photos, strong first photo, hook in the first two lines, accurate price, fast replies.
- Keep tracking: measure pilots (relists) against the old listings after 3–4 days.

---

## 7B. STATS DASHBOARD (command: "dashboard")
When the user says "dashboard", run `python scripts/build_dashboard.py <tracker> --site-total <cars on website> --live <active on Selling page> --out dashboard.html` (add `--clicks clicks.csv` if they have click numbers), then open or send them dashboard.html. It shows totals, posted vs issues per day, website vs live coverage and clicks. Count website cars from the latest scrape and live cars from the Selling page; never invent numbers. Offer to rebuild it at the end of each Piccolo run.

## 8. TECHNICAL REFERENCE

### 8.1 Facebook behaviors observed
- Editing existing listings can be blocked ("Story Cannot Be Edited"); relist instead.
- New listings may be rejected with a vague "breaks our rules" message; appeals may be rejected without a reason.
- A rejected Selling-page row says "We rejected this listing for breaking our rules" with no Active status.
- Selling page rows are `[role=button][aria-label]` matching `, $price, (Active|Sold)`; the list is virtualized; `?title_search=` is sometimes flaky.
- Publishing can redirect to `/ad_center/create/listingad`; do not create ads; navigate away.

### 8.2 Create form mechanics
- Step 1 has the Location combobox (default is the profile's home city). Step 2 (`?step=audience`) lists group checkboxes (`[role=checkbox]`) plus a Previous button; Previous keeps fields and photos.
- Upload with `find "photo file input"` then the file-upload tool (origin `https://www.facebook.com`).
- Helper functions placed in `window.name` must be re-evaluated with `eval(window.name);` as the very first statement of a script (before any `await`) or CSP blocks it.
- A JS call that spans a navigation errors with "Inspected target navigated or closed"; the listing may still have published. Check the Selling page.
- JS waits over ~44 seconds time out; tool output truncates near 1.5 KB; the browser viewport can be tiny.

### 8.3 Group sets
Group checkbox positions are specific to each user's group memberships. During onboarding, open the audience step, list the checkbox labels in order, let the user pick groups, then store `SET_A` and `SET_B` index lists in `config.json`.

---

## 9. UPDATING THIS SYSTEM (no re-download needed)

Repo (public): https://github.com/lego-lmao/FB-SP  — raw files: `https://raw.githubusercontent.com/lego-lmao/FB-SP/main/<path>`

**When the user says "update FBSP" (or "check for FBSP updates"), Claude does this itself, from the chat:**
1. Read the user's installed version (the `VERSION` line in their `FBSP_<name>.md` header or `config.json`).
2. Fetch the latest `VERSION` and `CHANGELOG.md` from the repo (WebFetch the raw URLs; if blocked, use `git` in Claude's workspace; if still blocked, tell the user and fall back to the manual way below).
3. If the version is the same: say "You're up to date" and stop.
4. If newer: show the user a short list of what changed (from the changelog) and ask to proceed.
5. Fetch only what is new or changed: `FBSP.md`, `scripts/*`, `templates/*`, `config.example.json`. Back up their current files into `backups/` first (dated).
6. Merge, never overwrite: keep their `config.json` (add any NEW keys from `config.example.json` with defaults and ask about them), their command names, their groups, locations, tracker, logs and anything they customized. Re-apply their name/phone/dealer lines to the new master file. Ask before changing a rule they customized.
7. Update the version number, re-create their daily scheduled task prompt if `templates/piccolo_task_prompt.md` changed (ask first), and tell them what was updated.
8. Never run an updated script that changes Facebook or the tracker until the user approves the change list.

**Automatic update check (optional):** the daily `CMD_CHECK` may, at the start of each run, fetch the repo's `VERSION`; if it is newer, it adds one line to its report ("FBSP update available: x.y.z — say 'update FBSP'") and does NOT update by itself.

**Manual fallback (if Claude can't reach GitHub):** download the repo ZIP (green Code button), paste the new `FBSP.md`, say "update FBSP". Or, if they cloned it with git: `git pull`.

**Publishing an update (for the owner):** edit files in the repo, bump `VERSION`, add a `CHANGELOG.md` entry, commit and push to `main`. Users get it the next time they say "update FBSP". Never put personal data (phone numbers, trackers, photos, `config.json`) in the repo.

---

## 10. TROUBLESHOOTING
- Logged out / checkpoint: stop, log PAUSED, tell the user (never log in for them).
- Listing rejected: log it, stop the session, do not retry the same text; try the clean template; tell the user.
- Photos fewer than the minimum: hold the car.
- Site changed its layout: re-check the JSON-LD fields and the photo URL pattern, update `config.json`.
- Tracker file locked or changed: re-stage and re-merge; never overwrite blindly.
