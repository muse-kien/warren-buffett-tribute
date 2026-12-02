# Agent 40/40 — lens: future-maintenance — model: claude-sonnet-5-5-high

# Future-Maintenance Review (agent 40/40)

## CONFIRMED issues (visible in the source)

**1. Facts are hard-coded in several places, so they can drift apart.**
- The same facts appear more than once. "1930 — 2026" and "1930–2026" appear in the `<title>`, the meta description, `og:title`, the nav brand, the hero `.years`, and the timeline.
- Other repeated facts are "96", "60 years" and "$31,500", plus "68 years" for the house.
- The "60 years leading Berkshire (1965–2025)" stat and the "$100, Left Alone for 60 Years" heading both bake in a count.
- The calculator's `max="60"` and the "19.9%" figure appear in both HTML and JS: `"At Berkshire's 19.9% for the same period: "` and `Math.pow(1.199,y)`. The initial `$174,494` and `$2,375,704` are also hand-typed. The JS recomputes them on load, so the typed values only matter for no-JS visitors.
- Fix: put the facts in one `const FACTS={rate:0.199, ...}` block and add a header comment that lists every place each fact lives. For the rate, use `var BRK=0.199;` and `Math.pow(1+BRK,y)`.

**2. The letter links are the biggest link-rot risk, and nothing checks them.**
- The four URLs are `/letters/1977.html`, `/letters/2023ltr.pdf`, `/letters/2024ltr.pdf` and `/news/nov1025.pdf`.
- `nov1025.pdf` is a news-release path, not a letters path. Berkshire could move or rename it.
- Berkshire's site is old and stable, but the page has no fallback. Add the archive index as a safety net: `<a href="https://www.berkshirehathaway.com/letters/letters.html" rel="noopener" target="_blank">Full archive of all letters →</a>`.
- Add a link-check CI job (see Suggestions).

**3. The "2024 … final full annual letter as CEO" wording is time-fragile and possibly wrong.**
- The 2025 annual letter was due in about February 2027. The page says "He had already handed the CEO role to Greg Abel at the start of 2026", so the 2025 letter would normally be signed by Abel, or by Buffett as outgoing chairman.
- Every statement of the form "final", "latest" or "last" needs a review each February.
- Fix: replace "His final full annual letter as CEO" with the dated, checkable "His last annual letter written as CEO (published Feb 2025)".

**4. Compounding data is frozen to the 1964–2024 report, while the copy says "(1965–2025)".**
- The note says "per-share market value rose 5,502,284% from 1964–2024… and kept growing through 2025".
- The headline figures `$6,088,896` and `≈ $39,154` are a 1965–2024 calculation: 5,502,284% growth gives roughly $5.5M, and 5,502,284/100+1 is not $6,088,896. The numbers should be re-derived and the derivation documented.
- When the 2025 report is out (Feb 2027), these figures need an update. Add a visible `data-asof="2024"` marker and a comment such as `<!-- UPDATE EVERY FEB: bars, note, stat #2, calc max, 19.9% -->`.

**5. There is no "last reviewed" or "last updated" date anywhere.**
- Visitors can't tell how current the figures are. The sources line says "Berkshire Hathaway Annual Reports" without a year.
- Add to the footer: `Facts last verified <time datetime="2026-12-02">2 December 2026</time>`. Update it on each review.

**6. The Open Graph image is a relative path, so it won't work when shared.**
- `<meta property="og:image" content="assets/buffett-portrait.jpg">` is not absolute, so social crawlers will fail to resolve it.
- Fix: `content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg"`. Also add `og:url`, `og:image:width="798"`, `og:image:height="1153"`, `og:image:alt`, and a `<link rel="canonical">`.
- This is a maintenance point as well. If the repo or username changes, hard-coded absolute URLs break. List them in the README.

**7. The candle and guestbook state have no versioning.**
- The keys `wb_candle` and `wb_tributes` are unversioned. If the schema ever changes, old entries will break the render, so the first renderer must tolerate old shapes.
- Rename to `wb_v1_tributes` and handle migration.
- Entries are capped silently at 100 (`list.slice(0,100)`). Tell the visitor when the oldest are dropped.
- The guestbook is not shared, because it is per-browser. The copy says so, which is honest. As visitors arrive from search, the "empty guestbook" will look sad. See the first suggestion below.

**8. Google Fonts is a long-term dependency.**
- The `<link>` to fonts.googleapis.com has `display=swap`, which is good. The fallbacks `Georgia` and `system-ui` are decent.
- For a page meant to last decades, self-host the two fonts as woff2 in `assets/`. That removes the third-party dependency and a GDPR concern (German courts have ruled against the Google Fonts CDN).

**9. The portrait is 343 KB and hot-linkless, which is fine. Its attribution is hard-coded in two places.**
- The alt text, the figcaption and the footer all repeat the credit. Keep the licence URL: `<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>`. CC BY requires a link to the licence and to the source, and the caption has neither.
- Add the Wikimedia Commons file URL in the repo's `CREDITS.md`.

**10. There is no way to carry the memorial forward.**
- Only the `2026` and `Dec 1, 2026` timeline items exist. Nothing is dated "since", so no copy will need editing next year. But no anniversary logic exists either.

## SUGGESTIONS

**Anniversary awareness, in about 15 lines of JS**
```js
var d=new Date(), m=d.getMonth()+1, day=d.getDate(), yr=d.getFullYear();
var banner=null;
if(m===12&&day===1) banner='Remembering Warren Buffett — '+(yr-2026)+' year(s) since he passed.';
if(m===8&&day===30) banner='Today would have been his '+(yr-1930)+'th birthday.';
if(m===5&&day>=1&&day<=7) banner='Berkshire shareholder-meeting season in Omaha — "Woodstock for Capitalists."';
```
- Show the banner in a thin strip above the nav, dismissible and never auto-playing.
- On Aug 30 and Dec 1, light the candle by default (`lit` class) with a message.
- The first Dec 1 anniversary is 2027. Test with `?date=2027-12-01` so this isn't left unverified.
- The Berkshire meeting is usually the first Saturday of May, so use a simple "first week of May" window and don't hard-code the date.

**Make the guestbook less dependent on one browser**
- Optionally add a "Messages to the family" `mailto:` link to rememberingwarren@brka.com. The page already cites this address. Verify it each year, because memorial addresses are often retired.
- Optionally offer an "Export my tribute" download (JSON or text) so visitors keep what they wrote.

**Repo hygiene**
- `README.md` with a "yearly checklist" (Feb, May, Aug 30, Dec 1).
- `CREDITS.md` for the portrait and licence details.
- `robots.txt` and `sitemap.xml` (single URL, with `lastmod`).
- JSON-LD `Person` with `birthDate 1930-08-30`, `deathDate 2026-12-01`, `birthPlace` Omaha and `sameAs` links (Wikipedia and Berkshire). Update the JSON-LD whenever the page's facts change.
- `.github/workflows/linkcheck.yml` using `lycheeverse/lychee-action` on a monthly cron (`0 6 1 * *`), which opens an issue on failure. Add `humans.txt`/license if wanted.
- Add a `<noscript>` message. The page is useless in appearance without JS because `.reveal{opacity:0}`. Add `<noscript><style>.reveal{opacity:1;transform:none}.fill{width:var(--w)}</style></noscript>`, or default `.reveal` to visible and only hide it once JS adds a class to `<html>`. This also protects against failed scripts years from now.
- Tag a git release each year (`v2026`, `v2027`), so a past version can be restored if an edit goes wrong.
- Add a `CHANGELOG` entry for each fact change, with the source.

**Keep sources citable**
- The footer lists outlets but no URLs. Link each fact to a primary source. The Forbes "$72B+" figure is a moving number, so say "as of Dec 2026". The "$1.2 trillion" figure likewise needs a date. Consider "(Reuters, Dec 2, 2026)".

**Put a dated "Sources & corrections" section in the footer, with a corrections email or GitHub issues link.**
- For a memorial, accuracy is part of respect. A visible corrections path lets readers report errors, so you don't have to find them yourself.

**Long-term preservation**
- Submit the page to the Wayback Machine now (`https://web.archive.org/save/<url>`) and again each anniversary.
- Consider a custom domain only if there is a plan to renew it for decades. `github.io` URLs are more durable than a lapsed domain.
- Note in the README who takes over if the maintainer steps away. Enable GitHub Pages "Enforce HTTPS" (already on, with HSTS).

## Summary

The page is clean and self-contained, which is good for longevity, because there is no build step to rot. The weaknesses are:
- facts duplicated in many places with no single source;
- no last-verified date;
- unchecked external links;
- a relative `og:image`;
- `.reveal` content hidden when JS fails;
- no yearly workflow or anniversary behaviour.

SCORE: 5/10

**TOP 3 ACTIONS (ranked)**
1. Add a maintenance layer. That means a `README` with a yearly checklist (Feb letter and figures, May meeting, Aug 30, Dec 1), a visible "Facts last verified" date in the footer, `data-asof` markers and a comment listing every duplicated fact. Put the 19.9% rate and the years in one JS constant.
2. Protect the links and discoverability. Use an absolute `og:image` with `canonical` and `og:url`. Add `robots.txt`, `sitemap.xml` and JSON-LD with the exact dates. Add the full letters-archive fallback link. Set up a monthly lychee link-check workflow and a Wayback save.
3. Add anniversary awareness (Aug 30, Dec 1, early May) as a gentle banner with the candle pre-lit, and make the page degrade safely: a `<noscript>` or `html.js` gate for `.reveal` and `.fill`, versioned localStorage keys, and self-hosted fonts.
