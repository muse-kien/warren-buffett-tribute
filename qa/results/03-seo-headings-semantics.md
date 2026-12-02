# Agent 3/40 — lens: seo-headings-semantics — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: seo-headings-semantics
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, 32,209 bytes)

========================================================================
=== CONFIRMED ISSUES (directly observable in source and live checks) ===
========================================================================

1. MISSING <main> LANDMARK, MISSING SKIP LINK, AND UNLABELED <section> LANDMARKS

Observed in source:
  <body> contains <nav>, <header class="hero" id="top">, 10 direct <section> siblings, and <footer> — with NO <main> element anywhere in the file.
  Furthermore:
  - 3 of the 10 <section> elements have no id attribute at all:
      <section> (Stats / "The Legend, Quantified")
      <section class="day"> ("A Day in His Life")
      <section class="friend"> ("Warren & Charlie")
  - None of the 10 <section> elements carry aria-labelledby or aria-label. Under W3C ARIA / HTML-AAM, a <section> without an accessible name is NOT exposed as a region landmark to assistive technology or semantic parsers.
  - <nav> has no aria-label.
  - Important CSS constraint: `nav{position:sticky;top:0;z-index:50;...}` relies on <nav> being a direct child of <body>; wrapping <nav> inside <header class="hero"> would break sticky navigation once scrolling past the hero.

Exact fix:
  Add a visually hidden skip link before <nav>, label <nav>, keep <header class="hero" id="top"> as the top banner, wrap all 10 <section> blocks inside <main id="main-content">...</main>, and give every <section> an id plus aria-labelledby pointing to its heading id:

  CSS addition:
    .skip-link{position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden}
    .skip-link:focus{position:fixed;left:16px;top:16px;width:auto;height:auto;padding:10px 16px;background:var(--dark);color:#efe8d8;border:1px solid var(--gold);z-index:100;text-decoration:none}
    .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}

  HTML structure:
    <a class="skip-link" href="#main-content">Skip to main content</a>
    <nav aria-label="Primary navigation">
      ...
    </nav>
    <header class="hero" id="top">
      ...
    </header>
    <main id="main-content">
      <section class="farewell" id="announcement" aria-labelledby="h-farewell">...</section>
      <section id="numbers" aria-labelledby="h-numbers">...</section>
      <section id="life" aria-labelledby="h-life" style="padding-top:20px">...</section>
      <section class="compound" id="compound" aria-labelledby="h-compound">...</section>
      <section id="lessons" aria-labelledby="h-lessons">...</section>
      <section class="day" id="daily-life" aria-labelledby="h-day">...</section>
      <section class="friend" id="munger" aria-labelledby="h-munger">...</section>
      <section id="quotes" aria-labelledby="h-quotes">...</section>
      <section class="letters" id="letters" aria-labelledby="h-letters">...</section>
      <section class="guest" id="guestbook" aria-labelledby="h-guestbook">...</section>
    </main>
    <footer>...</footer>

------------------------------------------------------------------------

2. HEADING LEVEL SKIP (MISSING <h2>) IN <section class="friend">

Observed in source:
  <section class="friend">
    <div class="wrap">
      <div class="cols">
        <div class="reveal">
          <h3>Warren &amp; Charlie</h3>
          ...
        </div>
        <div class="reveal">
          <h3>“He Was a Part of Me”</h3>
          ...
        </div>
      </div>
    </div>
  </section>

Why this fails:
  This section jumps directly to <h3> (styled at 26px) with NO <h2>. In the document outline, "Warren & Charlie" and "“He Was a Part of Me”" become improperly nested under the preceding section's <h2> ("A Day in His Life"). It also omits "Buffett" and "Munger" from any heading.

Exact replacement:
  <section class="friend" id="munger" aria-labelledby="h-munger">
    <div class="wrap">
      <div class="sec-head reveal">
        <div class="kicker">A 60-Year Partnership</div>
        <h2 id="h-munger">Warren Buffett &amp; Charlie Munger</h2>
        <div class="rule"></div>
      </div>
      <div class="cols">
        <div class="reveal">
          <h3>The Architect &amp; the General Contractor</h3>
          ...
        </div>
        <div class="reveal">
          <h3>“He Was a Part of Me”</h3>
          ...
        </div>
      </div>
    </div>
  </section>

------------------------------------------------------------------------

3. UNHEADED <section class="farewell"> AND UNLINKED OBITUARY METADATA

Observed in source:
  <section class="farewell">
    <div class="wrap reveal">
      <blockquote>“Berkshire Hathaway and the Buffett family are deeply saddened to announce that Warren E. Buffett passed away peacefully on Tuesday, December 1, 2026, at the age of 96.”</blockquote>
      <p class="who">— Statement from Berkshire Hathaway, reported by Reuters, CNN and The Wall Street Journal, December 1–2, 2026. He had already handed the CEO role to Greg Abel at the start of 2026 and the chairmanship to his son Howard in September 2026 — leaving, in his own words, with the company in “wonderful hands.” Memorial messages: rememberingwarren@brka.com.</p>
    </div>
  </section>

Why this fails:
  - No <h2> heading exists inside this <section>, leaving an anonymous section in the outline.
  - "December 1, 2026" is plain text without <time>, and "rememberingwarren@brka.com" is not a clickable mailto: link.

Exact replacement:
  <section class="farewell" id="announcement" aria-labelledby="h-farewell">
    <div class="wrap reveal">
      <h2 id="h-farewell" class="sr-only">Warren Buffett Passing Announcement &amp; Official Memorial Statement</h2>
      <blockquote>
        <p>“Berkshire Hathaway and the Buffett family are deeply saddened to announce that Warren E. Buffett passed away peacefully on Tuesday, <time datetime="2026-12-01">December 1, 2026</time>, at the age of 96.”</p>
      </blockquote>
      <p class="who">— Statement from Berkshire Hathaway, reported by Reuters, CNN and The Wall Street Journal, December 1–2, 2026. He had already handed the CEO role to Greg Abel at the start of 2026 and the chairmanship to his son Howard in September 2026 — leaving, in his own words, with the company in “wonderful hands.” Memorial messages: <a href="mailto:rememberingwarren@brka.com">rememberingwarren@brka.com</a>.</p>
    </div>
  </section>

------------------------------------------------------------------------

4. WEAK <h1> AND ZERO ENTITY/TARGET KEYWORDS IN ALL 8 EXISTING <h2> HEADINGS

Observed in source:
  Hero <h1> and surrounding divs:
    <div class="kicker">In Memoriam</div>
    <h1>Warren Buffett</h1>
    <div class="years">1930 — 2026</div>
    <p class="epitaph">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</p>
    <div class="oracle">The Oracle of Omaha</div>

  All 8 existing <h2> tags across the entire document:
    1) <h2>The Legend, Quantified</h2>
    2) <h2>The Timeline of a Life</h2>
    3) <h2>$100, Left Alone for 60 Years</h2>
    4) <h2>Six Lessons for a Lifetime</h2>
    5) <h2>A Day in His Life</h2>
    6) <h2>Quotes That Will Outlive Us All</h2>
    7) <h2>Read His Letters</h2>
    8) <h2>Leave Your Tribute</h2>

Why this fails for SEO:
  - <h1> contains only the bare name "Warren Buffett" while splitting "(1930–2026)", "In Memoriam / Memorial Tribute", and "The Oracle of Omaha" into non-heading <div> tags.
  - 0 out of 8 existing <h2> tags contain "Warren Buffett" or "Buffett", and none pair the target phrases ("Warren Buffett quotes", "Warren Buffett shareholder letters", "Berkshire Hathaway", "Warren Buffett memorial guestbook"). Search engines rely heavily on <h1> and <h2> text to understand section relevance.

Exact replacement:
  Hero <h1> (preserves current visual typography while enriching <h1> text):
    <h1>Warren Buffett <span class="sr-only">(1930–2026) — Memorial Tribute, Quotes &amp; Shareholder Letters</span></h1>

  Updated <h2> headings (with ids for aria-labelledby):
    1) <h2 id="h-numbers">Warren Buffett’s Life in Numbers</h2>
       (replacing <h2>The Legend, Quantified</h2>)
    2) <h2 id="h-life">Warren Buffett Life Timeline (1930–2026)</h2>
       (replacing <h2>The Timeline of a Life</h2>)
    3) <h2 id="h-compound">Berkshire Hathaway Compounding: $100 Left Alone for 60 Years</h2>
       (replacing <h2>$100, Left Alone for 60 Years</h2>)
    4) <h2 id="h-lessons">Six Timeless Warren Buffett Investing Lessons</h2>
       (replacing <h2>Six Lessons for a Lifetime</h2>)
    5) <h2 id="h-day">A Day in Warren Buffett’s Life</h2>
       (replacing <h2>A Day in His Life</h2>)
    6) <h2 id="h-munger">Warren Buffett &amp; Charlie Munger</h2>
       (newly added; see Issue 2)
    7) <h2 id="h-quotes">Famous Warren Buffett Quotes</h2>
       (replacing <h2>Quotes That Will Outlive Us All</h2>)
    8) <h2 id="h-letters">Read Warren Buffett’s Berkshire Hathaway Letters</h2>
       (replacing <h2>Read His Letters</h2>)
    9) <h2 id="h-guestbook">Memorial Guestbook: Leave Your Tribute to Warren Buffett</h2>
       (replacing <h2>Leave Your Tribute</h2>)

------------------------------------------------------------------------

5. KEYWORD COVERAGE GAPS IN <title>, <meta name="description">, <nav>, AND #letters CARDS

Observed in source:
  <title>Warren Buffett (1930–2026) — A Memorial Tribute | The Oracle of Omaha</title>
  <meta name="description" content="A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway's compound growth, six timeless investing lessons, his own words, his letters, and a memorial guestbook.">
  <nav> ... <a href="#quotes">In His Words</a> ... <a href="#letters">Letters</a> ... </nav>
  #letters cards:
    <a class="lcard" href="https://www.berkshirehathaway.com/letters/1977.html" target="_blank" rel="noopener"><div class="lyr">1977</div><div class="lt">The first letter in the online archive — the principles are already all there.</div></a>
    (same pattern for 2023, 2024, Nov 2025; no <h3> headings; no link to the full archive; PDF links don't indicate PDF format)

Why this fails:
  - The word "quotes" appears ONLY ONCE in the entire HTML file (<h2>Quotes That Will Outlive Us All</h2>). It is absent from <title>, absent from <meta name="description"> (which says "his own words"), and absent from <nav> ("In His Words").
  - "Shareholder letters" only appears in paragraph body text ("Buffett's annual letters to shareholders"), not in <title>, <h2>, or <h3> card headings.
  - Letter cards use <div class="lyr"> instead of <h3>, and target="_blank" links lack "noreferrer" and PDF indicators.

Exact replacements:
  <title>Warren Buffett (1930–2026) — Memorial Tribute, Quotes &amp; Letters | The Oracle of Omaha</title>
  <meta name="description" content="A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway compounding, investing lessons, famous Warren Buffett quotes, shareholder letters, and a memorial guestbook.">

  In <nav>:
    <a href="#quotes">Quotes</a>
    <a href="#letters">Shareholder Letters</a>

  In #letters (promoting .lyr to <h3> and indicating PDF targets):
    <a class="lcard" href="https://www.berkshirehathaway.com/letters/1977.html" target="_blank" rel="noopener noreferrer"><h3 class="lyr">1977 Shareholder Letter</h3><div class="lt">The first letter in the online archive — the principles are already all there.</div></a>
    <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener noreferrer"><h3 class="lyr">2023 Shareholder Letter (PDF)</h3><div class="lt">His eulogy-in-advance for Charlie Munger, and a masterclass on great businesses.</div></a>
    <a class="lcard" href="https://www.berkshirehathaway.com/letters/2024ltr.pdf" target="_blank" rel="noopener noreferrer"><h3 class="lyr">2024 Shareholder Letter (PDF)</h3><div class="lt">His final full annual letter as CEO — sixty years of compounding, summed up.</div></a>
    <a class="lcard" href="https://www.berkshirehathaway.com/news/nov1025.pdf" target="_blank" rel="noopener noreferrer"><h3 class="lyr">Nov 2025 Farewell Letter (PDF)</h3><div class="lt">The farewell letter: stepping back, giving thanks, and giving it all away.</div></a>

------------------------------------------------------------------------

6. UNSEMANTIC HTML IN QUOTES, TIMELINE, STATS, LESSONS, AND FORM CONTROLS

Observed in source and exact replacements:
  a) #quotes uses nested <div>s instead of <blockquote> (inconsistent with .farewell):
     Current:
       <div class="quote reveal"><div class="en">“Price is what you pay. Value is what you get.”</div></div>
     Fix:
       <blockquote class="quote reveal"><p class="en">“Price is what you pay. Value is what you get.”</p></blockquote>
       (CSS `.quote .en` and `.quote::after` continue working unchanged.)

  b) #life timeline uses <div>s instead of <ol>/<li>, lacks <time>, and keeps the year outside <h3>:
     Current:
       <div class="timeline">
         <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3><p>...</p></div>
     Fix:
       <ol class="timeline" style="list-style:none">
         <li class="tl-item reveal">
           <h3><time class="tl-year" datetime="1930-08-30">1930</time> <span class="sr-only">—</span> The Omaha Kid</h3>
           <p>...</p>
         </li>
         ...
         <li class="tl-item reveal">
           <h3><time class="tl-year" datetime="2026-12-01">Dec 1, 2026</time> <span class="sr-only">—</span> A Peaceful Goodbye</h3>
           <p>...</p>
         </li>

  c) .stats uses <div>s instead of <dl> (<dt>/<dd>) or <ul>/<li>:
     Current:
       <div class="stats reveal">
         <div class="stat"><div class="num">96</div><div class="lbl">years of life, born and passed in Omaha, Nebraska</div></div>
     Fix (preserves grid layout identically):
       <dl class="stats reveal">
         <div class="stat"><dt class="lbl">years of life, born and passed in Omaha, Nebraska</dt><dd class="num">96</dd></div>
         ...
       </dl>
       (or use CSS `display:flex;flex-direction:column-reverse` on `.stat` so the number remains visually on top while `<dt>` labels `<dd>` semantically).

  d) .day decorative emojis are announced to screen readers:
     Current:
       <div class="item reveal"><div class="ic">📚</div><h3>500 Pages a Day</h3>
     Fix:
       <article class="item reveal"><div class="ic" aria-hidden="true">📚</div><h3>500 Pages a Day</h3>... </article>

  e) #compound calculator range sliders have unassociated <label>s:
     Current:
       <label>Starting amount <output id="oAmt">$10,000</output></label>
       <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
     Fix:
       <label for="rAmt">Starting amount <output id="oAmt" for="rAmt">$10,000</output></label>
       <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
       (Repeat `for="rRate"` and `for="rYrs"` on the other two labels and outputs.)

  f) #guestbook form inputs have placeholders only (no <label>s), and entries use <div>:
     Current:
       <input id="gName" type="text" maxlength="60" placeholder="Your name" required>
       <textarea id="gText" maxlength="600" placeholder="What you want to say to him…" required></textarea>
     Fix:
       <label for="gName" class="sr-only">Your name</label>
       <input id="gName" type="text" maxlength="60" placeholder="Your name" required>
       <label for="gText" class="sr-only">Your tribute message</label>
       <textarea id="gText" maxlength="600" placeholder="What you want to say to him…" required></textarea>
       And render entries inside `#entries` with `aria-live="polite"` using `<article class="entry">` and `<time>` instead of `<div class="entry">`.

------------------------------------------------------------------------

7. MISSING TECHNICAL SEO TAGS, IMAGE DIMENSIONS, JSON-LD, ROBOTS.TXT, AND SITEMAP.XML

Observed in source and live checks:
  - No <link rel="canonical">
  - Relative og:image: `<meta property="og:image" content="assets/buffett-portrait.jpg">` (Open Graph spec requires an absolute URL; social scrapers routinely fail on relative paths)
  - Missing og:url, og:site_name, og:image:width/height/alt, and twitter:* tags
  - Hero <img> missing width/height/fetchpriority:
      `<img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">`
    Live checks report the portrait JPEG is 798x1153 (343,612 bytes). Without width="798" height="1153", browsers cannot reserve aspect ratio space before download, hurting CLS.
  - `.reveal{opacity:0;...}` hides every heading and body section until IntersectionObserver fires; if JS fails or a non-scrolling render runs, all <h2>/<h3> headings remain at opacity: 0.
  - Live checks confirm: "No analytics, no sitemap.xml, no robots.txt, no JSON-LD yet."

Exact fixes:
  a) Add to <head>:
     <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
     <meta name="robots" content="index, follow, max-image-preview:large">
     <meta property="og:site_name" content="Warren Buffett Memorial Tribute">
     <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
     <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
     <meta property="og:image:width" content="798">
     <meta property="og:image:height" content="1153">
     <meta property="og:image:alt" content="Portrait of Warren Buffett (1930–2026) in Omaha, Nebraska, 2010">
     <meta name="twitter:card" content="summary_large_image">
     <meta name="twitter:title" content="Warren Buffett (1930–2026) — Memorial Tribute, Quotes &amp; Letters">
     <meta name="twitter:description" content="A memorial tribute to Warren Buffett: timeline, compounding legacy, famous quotes, shareholder letters, and memorial guestbook.">
     <meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">

  b) Update hero <img>:
     <img src="assets/buffett-portrait.jpg" alt="Portrait of Warren Buffett (1930–2026), the Oracle of Omaha, photographed in Omaha, Nebraska in 2010" width="798" height="1153" fetchpriority="high" decoding="async">

  c) Progressively enhance `.reveal`:
     Add `<script>document.documentElement.classList.add('js')</script>` in `<head>` and scope CSS to `.js .reveal{opacity:0;...}` plus `@media (prefers-reduced-motion:reduce){.js .reveal{opacity:1;transform:none;transition:none}}`, ensuring headings are visible without JS.

  d) Add JSON-LD in <head>:
     <script type="application/ld+json">
     {
       "@context": "https://schema.org",
       "@graph": [
         {
           "@type": "ProfilePage",
           "@id": "https://muse-kien.github.io/warren-buffett-tribute/#webpage",
           "url": "https://muse-kien.github.io/warren-buffett-tribute/",
           "name": "Warren Buffett (1930–2026) — Memorial Tribute, Quotes & Letters",
           "description": "A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway compounding, investing lessons, quotes, shareholder letters, and memorial guestbook.",
           "inLanguage": "en",
           "datePublished": "2026-12-02",
           "dateModified": "2026-12-02",
           "mainEntity": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
           "primaryImageOfPage": {
             "@type": "ImageObject",
             "url": "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg",
             "width": 798,
             "height": 1153
           }
         },
         {
           "@type": "Person",
           "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett",
           "name": "Warren Edward Buffett",
           "alternateName": ["Warren Buffett", "The Oracle of Omaha"],
           "birthDate": "1930-08-30",
           "deathDate": "2026-12-01",
           "birthPlace": { "@type": "Place", "name": "Omaha, Nebraska, US" },
           "deathPlace": { "@type": "Place", "name": "Omaha, Nebraska, US" },
           "jobTitle": "Chairman Emeritus, Berkshire Hathaway",
           "image": "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg",
           "sameAs": [
             "https://en.wikipedia.org/wiki/Warren_Buffett",
             "https://www.berkshirehathaway.com/"
           ]
         }
       ]
     }
     </script>

  e) Add root files on GitHub Pages:
     robots.txt:
       User-agent: *
       Allow: /
       Sitemap: https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml

     sitemap.xml:
       <?xml version="1.0" encoding="UTF-8"?>
       <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
         <url>
           <loc>https://muse-kien.github.io/warren-buffett-tribute/</loc>
           <lastmod>2026-12-02</lastmod>
           <changefreq>weekly</changefreq>
           <priority>1.0</priority>
         </url>
       </urlset>

========================================================================
=== SUGGESTIONS (enhancements, SEO polish & tasteful new effects)    ===
========================================================================

1. TASTEFUL EFFECT: Hairline Gold Reading-Progress Rule + Active Nav Indicator
   - Add a 2px gold progress bar along the bottom edge of the sticky <nav> driven by scroll position, and update `aria-current="location"` (plus subtle gold underline) on the active <nav> anchor as each <section> intersects the viewport.
   - This visually ties the page's long memorial narrative together while making <nav> landmarks dynamically informative without noisy animations.

2. TASTEFUL EFFECT: Shareable Quote Anchors with Context Citations & Copy Button
   - Give each quote in #quotes a descriptive fragment ID (e.g., id="quote-price-value", id="quote-fearful-greedy"), wrap it in `<figure class="quote reveal"><blockquote>...</blockquote><figcaption class="q-src">...</figcaption></figure>` with its letter/speech source where verified, and add a restrained "Copy quote" button with aria-live feedback.
   - Improves semantic quotation attribution and unlocks deep-linkable long-tail snippets for "Warren Buffett quotes".

3. TASTEFUL EFFECT: Ambient Candlelight Halo & Accessible Toggle
   - When the visitor lights the candle (#candleBtn), cast a subtle warm radial glow behind the framed portrait (.hero::before or .portrait wrapper transition) and add an aria-live="polite" announcement on #candleMsg plus an optional "Dim / Relight" toggle so the interaction feels calm and reverent.

4. SEO & SEMANTIC CONTENT SUGGESTIONS
   - Link the Full Shareholder Archive in #letters: Add a 5th card or button beneath .lgrid pointing to `https://www.berkshirehathaway.com/letters/letters.html` ("Complete 1977–2024 Warren Buffett Shareholder Letters Archive") and hyperlink the named sources in <footer> (Berkshire Hathaway Annual Reports, Wikimedia Commons license URL) to strengthen outbound authoritative citations.
   - Pre-populate #guestbook with Curated Public Memorial Tributes (separate from localStorage): Right now every first-time visitor and search crawler sees `<p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p>`. Including 2–3 static, clearly attributed memorial tributes (inside `<article>` tags) alongside the localStorage guestbook avoids rendering an "empty" section to search crawlers.
   - Footer Mini-Nav for Unlinked Sections: Add a compact `<nav aria-label="Section index">` in <footer> linking to #announcement, #numbers, #daily-life, and #munger so all 10 sections are discoverable via internal anchor links without crowding the primary sticky bar.

========================================================================
SCORE: 5/10
(Solid single-<h1> baseline, clean macro structure, and a clear <title>; held back by missing <main>, unlabeled <section> elements, a heading-level skip in .friend, an unheaded .farewell section, 0/8 <h2>s carrying the primary entity name, weak "quotes" keyword coverage, <div>-wrapped quotes/timeline/forms, and missing technical SEO artifacts.)

TOP 3 ACTIONS (RANKED):
1. Fix Landmarks & Heading Hierarchy: Wrap all 10 <section> blocks in <main id="main-content"> (keeping sticky <nav aria-label="Primary navigation"> directly under <body> and <header class="hero"> as the banner), add the missing <h2> in <section class="friend"> and an .sr-only <h2> in <section class="farewell">, add id + aria-labelledby to every <section>, and convert #quotes and #life from <div>s to <blockquote> and <ol><li><time>.
2. Upgrade Heading, Meta & Nav Keyword Coverage: Enrich <h1> with "(1930–2026) — Memorial Tribute, Quotes & Shareholder Letters", rewrite the generic <h2>s to include "Warren Buffett", "Berkshire Hathaway", "Quotes", "Letters", and "Memorial Guestbook", promote letter card years to <h3>, and surface "Quotes" and "Shareholder Letters" in <title>, <meta name="description">, and <nav>.
3. Add Complete Technical SEO & Schema Markup: Add <link rel="canonical">, absolute og:image + Twitter metadata, explicit width="798" height="1153" and fetchpriority="high" on the hero portrait <img>, a ProfilePage + Person JSON-LD block, progressive-enhancement CSS for .reveal, and root robots.txt + sitemap.xml on GitHub Pages.
