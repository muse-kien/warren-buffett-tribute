# Agent 28/40 — lens: print-share — model: gemini-4-neon-high

### QA/QC Review — Lens: `print-share` (Agent 28 of 40)

---

## CONFIRMED ISSUES (Visible in Source)

### 1. No `@media print` stylesheet — unscrolled content prints completely blank
**Quoted source:**
```css
.reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
.reveal.in{opacity:1;transform:none}
```
```css
.fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
```
**Impact:** If a visitor opens the tribute and hits Print / Save as PDF without scrolling to the very bottom first, nearly every element on the page (`.farewell`, `.stats`, all 14 `.tl-item` entries, `.calc`, all 6 `.card` lessons, `.day`, `.friend`, all 7 `.quote` blocks, and section headings) remains at `opacity: 0` and prints as blank white space. The two compounding bars (`.fill`) also remain at `width: 0`.

### 2. Dark sections become unreadable light-on-white when printing with default browser settings
**Quoted source:**
```css
.hero{background:var(--dark);color:#efe8d8;padding:84px 24px 90px;position:relative;overflow:hidden}
.compound{background:var(--dark);color:#ece4d0}
.compound .sec-head h2{color:#f2ead6}.compound .sec-head p{color:#a99e83}
.letters{background:var(--dark);color:#ece4d0}
.letters .sec-head h2{color:#f2ead6}.letters .sec-head p{color:#a99e83}
.letters a.lcard{...background:#171410;...color:#ece4d0;...}
footer{background:var(--dark);color:#a99e83;...}
footer .big{...color:#efe8d8;...}
```
**Impact:** Browsers disable background graphics by default during print. Because `.hero`, `.compound`, `.letters`, and `footer` strip their `#100d09` background down to white paper while keeping `#efe8d8` / `#f2ead6` / `#ece4d0` text colors, four major sections render as near-invisible cream text on white paper. Conversely, if a user enables background graphics, four solid black blocks burn through printer ink instead of producing an obituary keepsake.

### 3. Interactive chrome, broken controls, and missing URLs clutter printed output
**Quoted source:**
- Sticky `<nav>` (`nav{position:sticky;top:0;...}`)
- Candle button (`#candleBtn`), calculator sliders (`.calc` with `<input type="range">`), and empty guestbook form (`#guestForm`, `.empty-note`)
- External letter links (`<a class="lcard" href="https://www.berkshirehathaway.com/...">`) show no URL on paper.
- No `break-inside: avoid` / `break-after: avoid` rules exist, so `.tl-item`, `.card`, `.quote`, `.stat`, `.entry`, and `.portrait` split awkwardly across page breaks.

**Exact fix — add an obituary-broadsheet `@media print` block at the end of `<style>` and a `beforeprint` hook in `<script>`:**
```css
@media print {
  @page { margin: 16mm 15mm; size: auto; }
  *, *::before, *::after {
    background: transparent !important;
    color: #111 !important;
    box-shadow: none !important;
    text-shadow: none !important;
    animation: none !important;
    transition: none !important;
  }
  body { font-size: 11pt; line-height: 1.5; background: #fff !important; }
  /* Force all scroll-revealed elements and bars visible */
  .reveal { opacity: 1 !important; transform: none !important; }
  .fill[data-w="100"] { width: 100% !important; }
  .fill[data-w="4"] { width: 4% !important; }
  .track { border: 1px solid #333; height: 14pt; background: #eee !important; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  .fill { background: #17130c !important; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  .fill.sp { background: #777 !important; }

  /* Hide screen-only chrome and non-printable interactive controls */
  nav, .candle-zone, .calc, #guestForm, .empty-note, .share-bar, .quote-copy { display: none !important; }

  /* Compact broadsheet obituary header */
  .hero { padding: 0 0 18pt; border-bottom: 3px double #111; }
  .hero .wrap { grid-template-columns: 140pt 1fr; gap: 20pt; align-items: start; }
  .portrait { width: 140pt; }
  .portrait img { border: 1px solid #222; outline: none; filter: grayscale(.3) contrast(1.05); }
  .hero h1 { font-size: 28pt; margin: 4pt 0; }
  .hero .years { font-size: 15pt; }
  .hero .epitaph { font-size: 12pt; margin-top: 10pt; }

  /* Tighter spacing & pagination hygiene */
  section { padding: 18pt 0 !important; border-color: #bbb !important; }
  .sec-head { margin-bottom: 14pt; break-after: avoid; page-break-after: avoid; }
  .sec-head h2 { font-size: 18pt; }
  h2, h3 { break-after: avoid; page-break-after: avoid; }
  .stat, .tl-item, .card, .item, .quote, .lcard, .entry, .portrait {
    break-inside: avoid; page-break-inside: avoid;
  }
  .stats { grid-template-columns: repeat(3, 1fr); border: 1px solid #999; }
  .stat { padding: 10pt 8pt; border: 1px solid #ddd; }
  .stat .num { font-size: 18pt; }
  .tl-item { padding: 0 0 12pt 26pt; }
  .timeline::before { left: 6pt; background: #888 !important; }
  .tl-item::before { left: 2pt; top: 4pt; width: 8pt; height: 8pt; border-color: #111 !important; background: #fff !important; }
  .cards { grid-template-columns: 1fr 1fr; gap: 10pt; }
  .card, .lcard, .entry { border: 1px solid #bbb !important; padding: 10pt 12pt; }
  .quote { margin-bottom: 14pt; }
  .quote .en { font-size: 13pt; }

  /* Print actual URLs for external letters */
  .letters a.lcard::after {
    content: "\A" attr(href);
    white-space: pre;
    display: block;
    font-size: 8.5pt;
    color: #444 !important;
    margin-top: 4pt;
    word-break: break-all;
  }
  /* Hide empty guestbook section if no entries exist; keep if signed */
  .guest:has(.empty-note) { display: none !important; }

  /* Printed colophon with canonical source URL */
  footer { padding: 14pt 0 0; border-top: 1px solid #111; }
  footer .big { font-size: 13pt; }
  footer::after {
    content: "Printed from https://muse-kien.github.io/warren-buffett-tribute/";
    display: block;
    margin-top: 8pt;
    font-size: 8.5pt;
    color: #555 !important;
  }
}
```
And inside `<script>`, flush animations on `beforeprint` as a safeguard:
```js
window.addEventListener('beforeprint', function(){
  rev.forEach(function(el){ el.classList.add('in'); });
  fills.forEach(function(f){ f.style.width = f.dataset.w + '%'; });
});
```

### 4. `og:image` uses a relative URL, wrong aspect ratio (`798x1153`), exceeds 300 KB, and lacks dimensions/alt
**Quoted source:**
```html
<meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/buffett-portrait.jpg">
```
**Impact:**
- **Relative URL failure:** The Open Graph protocol requires an absolute URL. Facebook, X/Twitter, LinkedIn, WhatsApp, and Slack frequently ignore relative `og:image` paths, causing link previews to render with no image.
- **Bad crop:** `assets/buffett-portrait.jpg` is `798x1153` (0.69:1 vertical portrait). Social feed cards crop to `1.91:1` landscape, slicing off the top/bottom of Buffett's face.
- **WhatsApp 300 KB cap:** At `343,612 bytes`, `buffett-portrait.jpg` exceeds WhatsApp's ~300 KB thumbnail limit, causing previews in WhatsApp chats to drop the image silently.
- **Missing dimensions & alt:** Without `og:image:width`, `og:image:height`, and `og:image:alt`, first-time shares on Facebook/LinkedIn often fail to render the image until the URL is scraped a second time.

### 5. Missing `og:url`, `og:site_name`, `<link rel="canonical">`, and all Twitter/X Card meta tags
**Quoted source:** `<head>` lines 4–11 contain no `canonical` link, no `og:url`, no `og:locale`, and zero `twitter:*` tags.
**Impact:** Shared URLs with query strings or hash fragments (`#quotes`, `#guestbook`) fragment social cache entries and search indexing. X/Twitter has no `twitter:card` directive, defaulting to an unpredictable minimal card or missing thumbnail.

**Exact replacement for `<head>` social & canonical metadata (pair with a dedicated 1200x630 `assets/og-card.jpg` compressed under 150 KB):**
```html
<link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
<meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
<meta property="og:site_name" content="Warren Buffett Memorial Tribute">
<meta property="og:locale" content="en_US">
<meta property="og:type" content="website">
<meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
<meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/og-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="Portrait of Warren Buffett (1930–2026), In Memoriam — The Oracle of Omaha">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta name="twitter:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
<meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/og-card.jpg">
<meta name="twitter:image:alt" content="Portrait of Warren Buffett (1930–2026), In Memoriam — The Oracle of Omaha">
```
*(Note: If you cannot create `assets/og-card.jpg` immediately, temporarily point `og:image` and `twitter:image` to the absolute URL `https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg`, set `og:image:width="798"` / `height="1153"`, compress it below 250 KB, and use `twitter:card" content="summary"` so X doesn't decapitate the portrait in a wide crop.)*

### 6. Zero share controls, copy-link action, or print trigger anywhere on the page
**Quoted source:** Neither `<nav>`, `.hero`, `#quotes`, `#guestbook`, nor `<footer>` provides any button to share the page, copy the link, share a quote, or print/save as PDF.
**Impact:** A timely memorial tribute is inherently shared via messaging apps, email, X, and LinkedIn, and archived/printed by admirers. Omitting even a subtle Copy Link / Share / Print action creates unnecessary friction and reduces organic reach.

### 7. Official Berkshire memorial email is plain text, not clickable
**Quoted source:**
```html
Memorial messages: rememberingwarren@brka.com.
```
**Exact replacement:**
```html
Memorial messages: <a href="mailto:rememberingwarren@brka.com?subject=Remembering%20Warren%20Buffett">rememberingwarren@brka.com</a>.
```

---

## SUGGESTIONS (Tasteful Effects, UX Enhancements & SEO Tie-Ins)

### 1. Add a restrained, editorial Share & Keepsake bar (Hero + Footer)
Avoid loud, brightly colored third-party social widgets (they would clash with the solemn dark/gold palette and leak tracking scripts). Instead, add a subtle hairline-bordered action row under `#candleMsg` and above `footer .src`:
```html
<div class="share-bar" aria-label="Share or print this tribute">
  <button type="button" id="shareNativeBtn">Share tribute</button>
  <button type="button" id="copyLinkBtn">Copy link</button>
  <a href="https://twitter.com/intent/tweet?text=In%20memoriam%3A%20Warren%20Buffett%20(1930%E2%80%932026)%20%E2%80%94%20a%20tribute%20to%20his%20life%2C%20letters%20and%20lessons.&url=https%3A%2F%2Fmuse-kien.github.io%2Fwarren-buffett-tribute%2F" target="_blank" rel="noopener">X</a>
  <a href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fmuse-kien.github.io%2Fwarren-buffett-tribute%2F" target="_blank" rel="noopener">LinkedIn</a>
  <button type="button" id="printBtn">Print keepsake</button>
  <span id="shareStatus" role="status" aria-live="polite"></span>
</div>
```
Wire `#shareNativeBtn` to progressive `navigator.share({ title, text, url })` (hiding the button or falling back to Copy Link when `navigator.share` is unavailable), `#copyLinkBtn` to `navigator.clipboard.writeText(canonicalUrl)` with a quiet 2-second `"Link copied"` status message, and `#printBtn` to `window.print()`.

### 2. Subtle per-quote "Copy quote" hover/focus action
Add a quiet, muted-gold `Copy` button below or beside each `.quote` in `#quotes` that copies the quote with clean attribution and URL:
`"Price is what you pay. Value is what you get." — Warren Buffett (1930–2026) https://muse-kien.github.io/warren-buffett-tribute/#quotes`
Give each quote a stable `id="q-1"`..`id="q-7"` so copied links deep-link directly to that quote.

### 3. Generate a custom 1200x630 editorial Open Graph card (`assets/og-card.jpg`)
Design a calm dark `#100d09` horizontal card with the sepia-toned portrait framed in `#a8852f` gold on the left and Playfair Display typography on the right (`IN MEMORIAM / Warren Buffett / 1930 — 2026 / "Someone's sitting in the shade today..."`), exported at ~100–140 KB JPEG. Validate it with Facebook Sharing Debugger, LinkedIn Post Inspector, and X Card Validator after deploying.

### 4. Tasteful keepsake card download for Guestbook / Candle visitors (Client-side `<canvas>`)
Because the candle and guestbook live only in `localStorage`, visitors cannot show friends the tribute they left. Offering a lightweight, zero-dependency **"Save tribute card (PNG)"** button after lighting the candle or signing the guestbook—rendering their short message + Buffett's dates + a lit candle illustration onto an offscreen `1200x630` canvas using the page's Playfair Display font—turns private localStorage actions into dignified, shareable mementos with zero backend cost.

### 5. Include a print-friendly "Reader's Edition" header note for Berkshire letters
When printing, adding a small `1930–2026 Commemorative Keepsake` eyebrow in `@media print` (via `.hero::before`) elevates the printed PDF so it genuinely feels like a framed newspaper obituary rather than a raw webpage dump.

---

SCORE: 2/10

TOP 3 ACTIONS (RANKED):
1. **Add a full `@media print` obituary keepsake stylesheet + `beforeprint` JS hook** — Fixes the severe confirmed bugs where unscrolled `.reveal` sections print invisible (`opacity: 0`), dark sections turn into unreadable light-on-white text, interactive sliders/forms print uselessly, and external letter URLs vanish.
2. **Fix social preview metadata & ship a dedicated `1200x630` (<150 KB) `assets/og-card.jpg`** — Replace the relative `og:image`, add absolute `og:url`, `<link rel="canonical">`, `og:image:width/height/alt`, and full `twitter:*` tags so links shared on X, LinkedIn, Facebook, iMessage, Slack, and WhatsApp actually display a properly framed portrait preview.
3. **Add an understated Share, Copy Link, and Print Keepsake bar (plus per-quote copy)** — Uses `navigator.share()` with graceful clipboard/X/LinkedIn fallbacks and `window.print()`, fitting the solemn gold-and-charcoal aesthetic while making the tribute effortless to pass along and archive.
