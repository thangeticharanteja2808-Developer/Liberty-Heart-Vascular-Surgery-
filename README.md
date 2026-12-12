# Liberty Heart & Vascular Surgery Hospital: static website

Plain HTML, CSS and JavaScript. No framework, no database, no server code. 20 pages, WebP images, Telugu and English content.

## Run locally
    python3 -m http.server 8000        # then open http://localhost:8000

## Edit content
All page text lives in `build.py`. Edit it, then run `python3 build.py` to regenerate every page, `sitemap.xml` and `robots.txt`. Styles: `assets/css/style.css`. Behaviour: `assets/js/main.js`. Settings: `assets/js/config.js`.

## Deploy (any static host: Netlify, Cloudflare Pages, GitHub Pages, Render Static Site)
Upload the folder contents (not `build.py`, `tests.py`, `browser_tests.py` if you prefer). Publish directory = the folder root. Serve over HTTPS and point `libertyheartsurgery.com` at it. `404.html` is used automatically on Netlify and Cloudflare Pages.

## Appointment form: how it works today
There is no backend, so no appointment is stored on the website. Until you set `formEndpoint` in `assets/js/config.js`, the form validates the details and opens **WhatsApp with a prefilled message** to +91 70320 77766; the patient must press send. To receive requests by email instead, create a form on a service such as Formspree or Web3Forms, paste its URL into `formEndpoint`, and test it. Both paths say the request is not a confirmed appointment.
The form checks: name, Indian mobile number, optional email, date (today to 90 days ahead), consent, a hidden spam field, and blocks resubmitting the same request within 10 minutes in the same browser. Spam protection is basic; a form service adds its own.

## Remaining configuration and approvals (not done, need you or the hospital)
1. Verify doctor credentials, "Former Assistant Professor, SIVMS & SVRRGGH" and OPD hours (Mon-Sat 7 AM-9 PM, Sunday emergency only).
2. Clinical review of every service page and the 3 awareness articles (PVD, weight-loss injections, heart warning signs). A "clinical review pending" note shows on those pages; set `REVIEW_NOTE = ''` in `build.py` once approved, and add reviewer name and review date.
3. Hospital/legal approval of the Privacy Policy, Medical Disclaimer and Terms of Use.
4. Genuine patient reviews: none exist in v16, so no reviews section was added. Add only real, consented reviews.
5. Hospital facilities and hospital photos: not published because none were supplied or verified (only the signboard photo is used).
6. Confirm the Telugu text with a Telugu reader; the awareness articles reuse your v16 wording plus a short English summary I wrote.
7. Social links (Instagram, YouTube, Facebook, X) from v16 were left out of this build; add them back once confirmed.
8. Google Search Console and Analytics: placeholders are commented in each page head. No IDs were invented. Update the Privacy Policy before adding analytics.
9. Fonts load from Google Fonts. For full privacy and speed, self-host Lora, DM Sans and Noto Sans Telugu.
10. Not built (needs a backend): stored appointment records, status tracking, admin dashboard, user roles. Say so if you want the Django version later.

## Test report (run in this sandbox, December 2026)
- `python3 tests.py`: 20 pages, 0 failures. Checks balanced tags, duplicate IDs, one H1 per page, unique titles and descriptions, canonicals, image alt and sizes, JSON-LD parses, every internal link, anchor and image exists, no inline handlers.
- `python3 browser_tests.py` (Chromium via Playwright): 0 failures. No horizontal overflow on all 20 pages at 360, 390, 430, 768, 1280 and 1440 px; no JavaScript errors; mobile menu; sticky call/WhatsApp/book bar; form validation (empty, bad mobile, bad email, past and far-future dates, consent); WhatsApp prefill; duplicate and spam blocking; form-service success and failure paths (tested against a mock, not a real service); awareness search, filters and empty state; poster lightbox.
- Not tested: real WhatsApp delivery, a real form service, live Google Maps (blocked offline), Google Fonts (offline, fallback fonts used), HTML validation with the W3C validator, a full accessibility audit (axe/Lighthouse), Lighthouse performance, real phones. Please run Lighthouse and test on a phone after deploying.
