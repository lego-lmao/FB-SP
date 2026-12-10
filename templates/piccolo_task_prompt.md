Run the {CMD_CHECK} daily check for {USER_NAME} using their FBSP config (config.json) and FBSP rules. Use Claude in Chrome; never log in or enter passwords; stop and log PAUSED on any Facebook warning. Do NOT run the marathon and do NOT post new cars unless config says so.
1. Fetch every car page on {SITE_URL}; record stock, price, mileage, photo count, VIN.
2. Compare site vs LISTING_TRACKER.csv vs the Facebook Selling page.
3. PRICE CHANGES: for every car whose site price differs from Facebook, relist at the new price (delete old, post new, Set A/B, rotated location, clean template) or edit the price if Facebook allows. Update the tracker row (Status Relisted, new price, date).
4. SOLD/REMOVED: mark sold on Facebook; tracker Status Sold.
5. NEW CARS: build assets (build_assets.py, build_spec.py); queue in priority order; hold cars under {MIN_PHOTOS} photos or with no price.
6. AGE RULE: any listing 30+ days old gets relisted (if standing_relist_ok is true; otherwise list them and ask). List ones reaching 30 days within 9 days.
7. UPDATE ALL FILES: the tracker CSV (all changes, CRLF, all fields quoted), prices.json snapshot, and one dated line in PICCOLO_LOG.md.
8. Report short bullets: price changes, sold, new, relisted, held, problems.
