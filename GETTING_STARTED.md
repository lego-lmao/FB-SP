# FBSP — Getting Started

**Repo:** https://github.com/lego-lmao/FB-SP

## What it is
FBSP is a Claude-powered system for car salespeople. It keeps your dealership's inventory listed on your own Facebook Marketplace and shared into Facebook groups. Every day it checks the dealership website for price changes, sold cars and new arrivals, and relists anything that has been up more than 30 days. Everything is logged in a tracker file. You answer a few setup questions and it builds a personal copy with your name, phone number and dealership.

## How it works

![FBSP workflow](docs/workflow.png)

Steps 5–8 run by themselves every morning at 8:30. After each car, step 14 sends you back to step 9 for the next one. Step 15 (Vegeta) improves the rules from your results.

### The daily check, every if/then

![Daily check decision flow](docs/daily-check.png)

### The posting loop, every if/then

![Posting loop decision flow](docs/posting-loop.png)

Anywhere in these flows, a Facebook warning, captcha or logout stops everything: Claude logs a PAUSED row and tells you. It never logs in for you.

## Set it up (no Claude experience needed)

1. **Get Claude.** Go to claude.ai and make an account. You need a paid plan to use the computer features ($20/mo — one sale can bring $200, so it pays for itself 10x).
2. **Install the Claude desktop app** on your work computer (Windows or Mac). Sign in and leave it open.
3. **Add Chrome.** Use Google Chrome and install the "Claude in Chrome" extension from the Chrome Web Store. Log in to your Facebook account in Chrome yourself.
4. **Download FBSP.** Go to the repo link above, click the green **Code** button, then **Download ZIP**, and unzip it.
5. **Start setup.** In the Claude app, open a new chat. Open `FBSP.md` from the unzipped folder, copy everything in it, and paste it into the chat.
6. **Type `setup FBSP`** and send it.
7. **Answer the questions.** Claude will ask for:
   - your name and phone number with extension
   - your dealership and its website
   - your Facebook groups
   - whether to keep or rename the commands
   - your schedule
   - any rules of your own

   It then creates an organized folder on your computer and shows you a sample listing. Nothing posts during setup.
8. **Run it.** Use your command words (defaults: **Piccolo** = daily check, **FBS&P** = post, **Goku** = 2-hour marathon, **Vegeta** = results review).
9. **Updates:** type `update FBSP`. Claude checks the repo for a newer version, shows what changed, backs up your files, and updates only what's new. Your settings, groups and tracker are kept. No re-download needed.

## Good to know
- Claude never types your passwords and stops if Facebook shows a warning.
- Only list cars your dealership has okayed you to list.
- New users start slow (about 15 cars a day, about 10 groups each) so Facebook doesn't flag the account.
- Keep the computer on with the Claude app open when the daily check runs.
- The inventory crawler works on dealer.com-style sites. At another type of site, Claude will adapt it during setup.
