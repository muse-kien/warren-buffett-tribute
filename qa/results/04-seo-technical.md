# Agent 4/40 — lens: seo-technical — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: seo-technical
Target: https://muse-kien.github.io/warren-buffett-tribute/ (GitHub Pages project site)

============================================================
1. CONFIRMED ISSUES (visible in source / live facts)
============================================================

[1] Missing canonical URL (and missing og:url / relative og:image)
- Quoted source (<head>):
  <title>Warren Buffett (1930–2026) — A Memorial Tribute | The Oracle of Omaha</title>
  <meta name="description" content="A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway's compound growth, six timeless investing lessons, his own words, his letters, and a memorial guestbook.">
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/buffett-portrait.jpg">
- Impact:
  On GitHub Pages, both https://muse-kien.github.io/warren-buffett-tribute/ and https://muse-kien.github.io/warren-buffett-tribute/index.html return HTTP 200 without redirecting index.html to the directory root, and shared links with tracking query strings (e.g., ?fbclid=, ?utm_source=) create duplicate crawlable URLs. Without <link rel="canonical">, link equity and indexation signals can split across variants. Additionally, og:url is absent and og:image uses a relative path ("assets/buffett-portrait.jpg"), which fails Open Graph specification (requires an absolute https:// URL) and breaks social preview crawlers.
- Exact replacement in <head> (add canonical, og:url, absolute og:image, and image metadata matching live 798x1153 portrait dimensions):
  <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
  <meta property="og:image:width" content="798">
  <meta property="og:image:height" content="1153">
  <meta property="og:image:alt" content="Warren Buffett in Omaha, 2010">

[2] Missing robots.txt (and GitHub Pages project-subpath deployment caveat)
- Confirmed live state:
  No robots.txt exists yet.
- Critical GitHub Pages technical rule (RFC 9309):
  https://muse-kien.github.io/warren-buffett-tribute/ is a GitHub Pages project site under a subpath (/warren-buffett-tribute/). Under the Robots Exclusion Protocol (RFC 9309), search crawlers ONLY fetch robots.txt from the origin root:
    https://muse-kien.github.io/robots.txt
  Crawlers completely IGNORE https://muse-kien.github.io/warren-buffett-tribute/robots.txt.
  - Deploy the file below to the root of your user-site repository (muse-kien/muse-kien.github.io) so it resolves at https://muse-kien.github.io/robots.txt. (Note: Allow: / keeps any other project repos on muse-kien.github.io crawlable too; if other project repos also have sitemaps, add additional Sitemap: lines there.)
  - You may also keep a copy in the warren-buffett-tribute repo only as readiness for a future custom domain, keeping in mind bots ignore it while hosted at github.io/warren-buffett-tribute/.
  - Do NOT block /assets/ — Googlebot-Image must be able to crawl assets/buffett-portrait.jpg.
- Exact file content (robots.txt):
--- BEGIN robots.txt ---
User-agent: *
Allow: /

Sitemap: https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml
--- END robots.txt ---

[3] Missing sitemap.xml
- Confirmed live state:
  No sitemap.xml exists yet.
- Technical notes:
  Unlike robots.txt, placing sitemap.xml inside the warren-buffett-tribute repository root (resolving at https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml) is 100% compliant with the Sitemaps protocol because every URL inside it sits at or beneath /warren-buffett-tribute/.
  - Use http:// (not https://) for the Sitemaps and Google Image Sitemap xmlns URIs, as required by the spec.
  - List only the single canonical URL (never add #life, #compound, #lessons, etc., as crawlers strip URL fragments).
  - Include <image:image><image:loc>...</image:loc></image:image> so Google Images explicitly discovers the portrait (omit deprecated image:caption and image:title tags; omit <changefreq> and <priority>, which Google ignores).
  - Set <lastmod> to the actual last content modification date (2026-12-02) in ISO 8601 format.
- Exact file content (sitemap.xml, saved in the warren-buffett-tribute repository root):
--- BEGIN sitemap.xml ---
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>https://muse-kien.github.io/warren-buffett-tribute/</loc>
    <lastmod>2026-12-02</lastmod>
    <image:image>
      <image:loc>https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg</image:loc>
    </image:image>
  </url>
</urlset>
--- END sitemap.xml ---

[4] Scroll-reveal CSS defaults ~80%+ of body content to opacity: 0
- Quoted source (<style> and <script>):
  .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
  .reveal.in{opacity:1;transform:none}
  ...
  // ---- Reveal on scroll ----
  var rev=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var rio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target);}})},{threshold:.12});
    rev.forEach(function(el){rio.observe(el)});
  } else { rev.forEach(function(el){el.classList.add('in')}); }
- Impact:
  35+ content elements (.farewell, .stats, all 14 .tl-item timeline milestones, .calc, all 6 .card lessons, all 4 .item lifestyle items, both .friend columns, all 7 .quote elements) start at opacity: 0 in raw CSS and only become visible when IntersectionObserver reports 12% intersection inside the viewport. Any non-JS crawler (many AI crawlers, lightweight scrapers) sees those sections computed as opacity: 0. Even in headless JS-rendering crawlers (Googlebot WRS), elements below the rendered viewport or tall blocks failing the 0.12 threshold before snapshot can remain opacity: 0 (invisible text risk).
- Exact replacement:
  1) In <head>, before <style>, add a 1-line capability hook so non-JS environments never get opacity: 0:
     <script>if('IntersectionObserver' in window)document.documentElement.classList.add('js-io');</script>
  2) Replace the two .reveal CSS rules with:
     .js-io .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
     .js-io .reveal.in{opacity:1;transform:none}
     @media (prefers-reduced-motion:reduce){.js-io .reveal{opacity:1;transform:none;transition:none}}
  3) Replace the IntersectionObserver reveal block in <script> with a lower threshold (0.01), pre-expansion rootMargin, and immediate above-fold reveal:
     var rev=document.querySelectorAll('.reveal');
     if('IntersectionObserver' in window){
       var rio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target);}})},{threshold:0.01,rootMargin:'150px 0px'});
       rev.forEach(function(el){
         if(el.getBoundingClientRect().top < window.innerHeight + 150){ el.classList.add('in'); }
         else { rio.observe(el); }
       });
     } else { rev.forEach(function(el){el.classList.add('in')}); }

[5] Uncrawlable data:image/svg+xml favicon in Google SERPs
- Quoted source (<head>):
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🕯️</text></svg>">
- Impact:
  Google's favicon crawler requires a crawlable static file URL (not a data: URI) and a minimum 48x48px raster size (or valid crawlable .svg/.ico/.png served via HTTPS). With a data: URI, Google Search typically falls back to the generic grey globe icon next to the site name in SERPs, reducing SERP visibility/CTR.
- Exact fix:
  Save a static favicon file (e.g., assets/favicon.svg and/or a 48x48 or 192x192 PNG assets/favicon.png) in the repository and replace the <link rel="icon"> line with:
  <link rel="icon" href="https://muse-kien.github.io/warren-buffett-tribute/assets/favicon.png" type="image/png" sizes="192x192">
  <link rel="icon" href="https://muse-kien.github.io/warren-buffett-tribute/assets/favicon.svg" type="image/svg+xml">
  (Or relative paths assets/favicon.png / assets/favicon.svg once those files exist in assets/.)

[6] Missing <main> landmark and broken heading hierarchy (h2 skipped in .friend)
- Quoted source:
  a) Between </nav> and <footer>, there is no <main> landmark:
     </nav>

     <header class="hero" id="top">
     ...
     </section>

     <footer>
  b) In <section class="friend"> (lines following .day):
     <section class="friend">
       <div class="wrap">
         <div class="cols">
           <div class="reveal">
             <h3>Warren &amp; Charlie</h3>
     ...
           <div class="reveal">
             <h3>“He Was a Part of Me”</h3>
- Impact:
  Without <main>, search extractors and assistive technologies cannot cleanly isolate primary editorial content from navigation and footer boilerplate. In .friend, jumping straight to <h3> without a section <h2> structurally nests "Warren & Charlie" and "“He Was a Part of Me”" under the preceding section's <h2> ("A Day in His Life"), weakening topical segmentation.
- Exact fix:
  a) Wrap everything from <header class="hero" id="top"> down to right before <footer> in <main>...</main> (keeping the <h1> and primary tribute inside <main>).
  b) Add a section header with <h2> inside <section class="friend"> before <div class="cols">:
     <section class="friend" id="charlie-munger">
       <div class="wrap">
         <div class="sec-head reveal">
           <div class="kicker">A 60-Year Partnership</div>
           <h2>Warren Buffett &amp; Charlie Munger</h2>
           <div class="rule"></div>
         </div>
         <div class="cols">

[7] Hero portrait <img> omits width and height attributes (CLS / Page Experience signal)
- Quoted source (<header class="hero">):
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
- Impact:
  Live checks report the portrait is 798x1153 JPEG (343,612 bytes). Without width and height attributes, the browser cannot reserve aspect-ratio space before the 343 KB image downloads, causing Cumulative Layout Shift (CLS) on the hero above the fold and slowing LCP prioritization.
- Exact replacement:
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010" width="798" height="1153" fetchpriority="high" decoding="async">

[8] Client-side localStorage guestbook exposes "still empty" boilerplate to JS crawlers
- Quoted source (HTML and JS):
  <div class="entries" id="entries"></div>
  ...
  if(!list.length){entriesEl.innerHTML='<p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p>';return;}
- Impact:
  Because localStorage is empty on every Googlebot/Bingbot render, crawlers consistently render and can index the text "The guestbook is still empty — be the first to write a line for him." as part of page content/snippets.
- Exact replacement:
  Add data-nosnippet to the empty-state wrapper or container so search snippets never surface the empty guestbook prompt:
  <div class="entries" id="entries" data-nosnippet></div>

============================================================
2. HREFLANG ASSESSMENT
============================================================
- Verdict: hreflang is NOT needed and MUST NOT be added right now.
- Evidence in source:
  The page declares <html lang="en">, all visible text is English, and only a single URL exists (https://muse-kien.github.io/warren-buffett-tribute/). Adding hreflang on a single-language, single-URL page provides zero SEO benefit and adds unnecessary head markup. <html lang="en"> (which is already present and valid) is the right declaration.
- Note on future localization:
  The presence of the Be Vietnam Pro font in <head> and class="en" on quotes (<div class="quote reveal"><div class="en">) suggests a Vietnamese version might eventually be considered. ONLY if you publish a separate localized URL (for example, /warren-buffett-tribute/vi/), add bidirectional self-referencing + reciprocal hreflang tags plus x-default to BOTH pages, and give each page its own self-referencing canonical URL:
    <link rel="alternate" hreflang="en" href="https://muse-kien.github.io/warren-buffett-tribute/">
    <link rel="alternate" hreflang="vi" href="https://muse-kien.github.io/warren-buffett-tribute/vi/">
    <link rel="alternate" hreflang="x-default" href="https://muse-kien.github.io/warren-buffett-tribute/">

============================================================
3. INDEXATION & CRAWLABILITY SUMMARY
============================================================
- What already works well:
  1) All core content (hero, announcement, stats, 14-step timeline, compounding comparison, 6 lessons, daily habits, Munger tribute, 7 quotes, 4 shareholder letter links, sources) is directly in static HTML — zero client-side API fetch dependency for main content.
  2) GitHub Pages serves HTTP 200 over HTTPS with HSTS enabled via Fastly CDN.
  3) Zero accidental noindex meta tags or robots blocks.
  4) All 7 internal nav fragment links (#top, #life, #compound, #lessons, #quotes, #letters, #guestbook) match existing element IDs cleanly, and all 4 external Berkshire Hathaway links use standard crawlable <a href="https://..."> anchors.
- What limits indexation / crawlability today:
  - No canonical URL, no sitemap.xml, no root robots.txt, no Google Search Console submission, no JSON-LD entity signals, and .reveal defaulting to opacity: 0 in CSS.

============================================================
4. SUGGESTIONS (Non-bug improvements)
============================================================

[S1] Add explicit robots meta directives for large image previews
- Add to <head>:
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  Why: Eligible for large thumbnail rendering in Google Discover / Search (important for timely Dec 2026 memorial queries).

[S2] Add .nojekyll and a branded 404.html in the warren-buffett-tribute repo
- .nojekyll (empty 0-byte file at repo root): skips unnecessary Jekyll build processing on GitHub Pages.
- 404.html (ensures typo/broken URLs under /warren-buffett-tribute/* show a clean recovery link back to the canonical page instead of GitHub's generic 404, while preserving HTTP 404 + explicit noindex):
--- BEGIN 404.html ---
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>Page Not Found — Warren Buffett Memorial Tribute</title>
<style>
  body{margin:0;min-height:100vh;display:grid;place-items:center;background:#100d09;color:#efe8d8;font-family:Georgia,serif;text-align:center;padding:24px}
  a{color:#c9a959}
</style>
</head>
<body>
  <main>
    <h1>Page Not Found</h1>
    <p>Return to the <a href="https://muse-kien.github.io/warren-buffett-tribute/">Warren Buffett (1930–2026) Memorial Tribute</a>.</p>
  </main>
</body>
</html>
--- END 404.html ---

[S3] Add missing section IDs and wrap quotes in semantic <blockquote>
- Currently .farewell, the stats <section>, and .day lack id attributes. Adding id="statement", id="numbers", id="daily-life", and id="charlie-munger" (on .friend) allows search engines to surface deep fragment links and enables direct anchor sharing.
- Also note .farewell uses <blockquote>, while #quotes uses <div class="quote reveal"><div class="en">...</div></div> — using <blockquote> (or <figure> + <blockquote>) clarifies quote structure for semantic parsers.

[S4] Add JSON-LD structured data reinforcing canonical URL and Person entity
- Live checks note "no JSON-LD yet." From a technical-SEO standpoint, embedding a <script type="application/ld+json"> block with a WebPage/ProfilePage whose url and @id match https://muse-kien.github.io/warren-buffett-tribute/ and whose mainEntity describes Warren Buffett (Person, birthDate 1930-08-30, deathDate 2026-12-01, sameAs Wikidata/Wikipedia/Berkshire Hathaway) anchors canonical identity and Knowledge Graph matching.

[S5] Verify & submit sitemap in Google Search Console and Bing Webmaster Tools
- Because GitHub Pages project-site subdirectories cannot host an authoritative robots.txt (unless you also deploy muse-kien/muse-kien.github.io/robots.txt), verify https://muse-kien.github.io/warren-buffett-tribute/ via HTML meta tag verification in Google Search Console (URL-prefix property) and submit https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml directly, then use URL Inspection -> Request Indexing.

[S6] Consider a custom apex/subdomain later if scaling beyond a single tribute
- If the site grows or needs full control over robots.txt, HTTP headers, or root-level URLs, attaching a custom domain to GitHub Pages eliminates the shared github.io origin constraint for robots.txt and keeps canonical link equity under your own domain.

============================================================
SCORE: 4/10
============================================================
Rationale: Strong static HTML crawlability (no SPA shell, working HSTS/HTTPS, valid lang="en", working anchors), held back by missing canonicalization, missing sitemap.xml, missing origin-root robots.txt, relative og:image / missing og:url, CSS opacity:0 hiding of body sections, missing <main>/broken heading outline, and an uncrawlable data: favicon.

TOP 3 ACTIONS (Ranked):
1. Add <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">, <meta property="og:url" ...>, absolute og:image URL with dimensions, and max-image-preview:large in <head> of index.html to consolidate URL equity and fix social/search crawling.
2. Commit sitemap.xml to the warren-buffett-tribute repo root, deploy robots.txt to the user-site origin root (muse-kien/muse-kien.github.io/robots.txt), and submit sitemap.xml directly in Google Search Console + Bing Webmaster Tools.
3. Fix progressive-enhancement visibility and document semantics in index.html: gate .reveal{opacity:0} behind a head <script> check (.js-io) so crawlers never see hidden body text, wrap primary content in <main>, fix the missing <h2> in <section class="friend">, add width="798" height="1153" to the hero <img>, and replace the data: URI favicon with a static file URL.
