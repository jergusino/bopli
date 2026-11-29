# Bopli

Waitlist landing page for Bopli, a photo-a-day iPhone widget app. Copy is in Slovak.

## Layout
- `index.html`: the whole site (inline CSS + JS, no build). Served by GitHub Pages at `bopli.jergusino.com` (`CNAME`).
- `worker/`: Cloudflare Worker `klucenka-waitlist` + D1 db `klucenka-waitlist`. `POST /join {email, web}`.
- `design/`: mascot drafts. Current mascot = blue fish, inlined as SVG in `index.html` and the favicon.

## Rules
- If the site domain changes, update `ALLOWED_ORIGINS` in `worker/src/index.js` and redeploy, or signups break.
- Worker changes go live only after `cd worker && npx wrangler deploy`. Pushing to git does not deploy it.
- Never log or expose signup emails. Repeat signups stay silent successes.
- User-facing text stays Slovak. Keep the page one file, no framework.
- Check visual changes with a Playwright screenshot at phone (390px) and desktop width.
