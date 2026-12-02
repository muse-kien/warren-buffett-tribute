# Agent 2/40 — lens: seo-structured-data — model: gemini-4-hydrogen-xhigh

LENS: seo-structured-data
PAGE: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, 32,209 bytes)

======================================================================
1. SCHEMA ARCHITECTURE DECISION: WebPage + Person vs. Article vs. FAQPage
======================================================================

Short answer: Use a linked JSON-LD @graph anchored on WebSite + WebPage (with mainEntity -> Person), plus Organization (Berkshire Hathaway) and ImageObject (the CC BY 2.0 portrait). Do NOT use FAQPage or Article as the primary type.

Why WebPage + Person wins:
- WebPage + mainEntity (Person): Accurately models an evergreen, single-subject memorial tribute microsite. Connecting WebPage.mainEntity and WebPage.about to a detailed Person node lets search engines and knowledge-graph parsers bind the URL to Warren Edward Buffett (birthDate, deathDate, alma mater, affiliation, family/colleague relations, and sameAs) without forcing editorial-news or Q&A assumptions that do not match the page.
- Why NOT FAQPage: (1) There are zero visible question-and-answer pairs in index.html. Adding FAQPage JSON-LD without matching visible Q&A text violates Google's structured data guidelines. (2) Google restricted FAQPage rich results in August 2023 exclusively to authoritative government and health websites; a personal tribute on GitHub Pages will not receive FAQ rich snippets.
- Why NOT Article (or NewsArticle): (1) The page has no named author or publishing organization ("A non-commercial tribute, built by an admirer"), which Google's Article rich results expect for author/publisher validation. (2) It is not a dated report or prose essay — it is an interactive memorial hub (candle widget, timeline, compound-interest calculator, quote list, outbound letter archive, and localStorage guestbook). (3) Google's Article image guidelines recommend images at least 1200px wide in 16:9, 4:3, and 1:1 aspect ratios; the sole image on this page (assets/buffett-portrait.jpg) is 798x1153 (portrait, under 1200px wide).
- Note on ProfilePage: Schema.org's ProfilePage is a subtype of WebPage that also uses mainEntity -> Person. However, Google's ProfilePage rich result targets creator/user/forum profiles (expecting platform profile context and often interactionStatistic). WebPage is cleaner and avoids misapplication for a third-party memorial. (If you ever want to test ProfilePage in Google's Rich Results Test, swapping "@type": "WebPage" to "@type": "ProfilePage" in the block below works with no structural rewrite.)

======================================================================
2. CONFIRMED ISSUES (VISIBLE IN SOURCE / LIVE CHECKS)
======================================================================

ISSUE 1 — Complete absence of JSON-LD (or Microdata/RDFa) structured data
Quoted source (<head>):
  <meta property="og:image" content="assets/buffett-portrait.jpg">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🕯️</text></svg>">
  <link rel="preconnect" href="https://fonts.googleapis.com">
Critique:
  There is no <script type="application/ld+json"> anywhere in index.html. Crawlers have no deterministic machine-readable Person entity (birthDate 1930-08-30, deathDate 2026-12-01, Omaha, Berkshire Hathaway), no WebPage metadata (datePublished, dateModified, primaryImageOfPage), and no structured ImageObject license attribution for Aaron Friedman's CC BY 2.0 portrait.
Fix:
  Insert the complete <script type="application/ld+json"> block from Section 3 directly before </head>.

ISSUE 2 — Missing <link rel="canonical"> and og:url; relative og:image URL breaks entity/image resolution
Quoted source (<head>):
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/buffett-portrait.jpg">
Critique:
  1. Without <link rel="canonical">, URLs with index.html, trailing-slash differences, or query parameters (e.g., ?utm_source=... or #guestbook) are not explicitly consolidated onto the same canonical URL used by your JSON-LD @id and url fields.
  2. og:image uses a relative path ("assets/buffett-portrait.jpg"). Many social and preview scrapers fail to resolve relative og:image paths, and JSON-LD ImageObject requires an absolute HTTPS URL.
  3. og:image:width, og:image:height, og:image:alt, og:url, and og:locale are also missing despite known image dimensions (798x1153 JPEG).
Exact replacement (<head>, after <meta name="description" ...>):
  <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:site_name" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
  <meta property="og:image:width" content="798">
  <meta property="og:image:height" content="1153">
  <meta property="og:image:alt" content="Portrait of Warren Buffett in Omaha, 2010">

ISSUE 3 — Portrait <img> lacks explicit dimensions, and CC BY 2.0 attribution has no license link or ImageObject metadata
Quoted source (Hero & Footer):
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
  <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
  ...
  Portrait: Aaron Friedman via Wikimedia Commons (CC BY 2.0).
Critique:
  1. Omitting width and height attributes on the 798x1153 portrait triggers layout shift risk before CSS/image decode and hides intrinsic dimensions from crawlers.
  2. Creative Commons BY 2.0 expects a link to the license URI (https://creativecommons.org/licenses/by/2.0/), and without ImageObject license metadata in JSON-LD, Google Images cannot credit or display licensing info for the portrait.
Exact replacement (Hero):
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010" width="798" height="1153" fetchpriority="high">
  <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (<a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>)</figcaption>
  (And pair with the ImageObject node in the JSON-LD block below.)

ISSUE 4 — Weak semantic landmarks and unmarked dates/quotes hurt secondary structured extraction
Quoted source (Body sections):
  </header>
  <section class="farewell">
  ...
  <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3>...
  <div class="tl-item reveal"><div class="tl-year">Dec 1, 2026</div><h3>A Peaceful Goodbye</h3>...
  ...
  <div class="quote reveal"><div class="en">“Price is what you pay. Value is what you get.”</div></div>
  ...
  <footer>
Critique:
  1. There is no <main> landmark wrapping the primary memorial content between </header> and <footer>.
  2. Chronological milestones use bare <div> elements instead of an ordered list (<ol>) and <time datetime="..."> elements, hiding machine-readable ISO dates (1930-08-30, 2023-11-28, 2026-01-01, 2026-12-01) in the HTML layer.
  3. The #quotes section uses <div class="en"> instead of <blockquote> (inconsistent with .farewell, which uses <blockquote>).
Exact replacements:
  - Wrap everything from <section class="farewell"> through <section class="guest" id="guestbook"> inside <main>...</main>.
  - Use <time> on timeline dates, e.g.:
    <div class="tl-year"><time datetime="1930">1930</time></div>
    <div class="tl-year"><time datetime="2026-12-01">Dec 1, 2026</time></div>
  - Replace <div class="en">...</div> inside .quote with <blockquote class="en">...</blockquote> (updating the CSS selector .quote .en if needed — it already targets .en, so styling stays identical, just reset blockquote default margin if any).

ISSUE 5 — No robots.txt or sitemap.xml (confirmed in live checks)
Critique:
  Search engines rely on robots.txt + sitemap.xml (<lastmod>2026-12-02</lastmod>) to verify crawl permission, reinforce canonical URL preference, and prioritize recrawling after the December 2026 updates. (See Section 4 for exact files.)

======================================================================
3. READY-TO-PASTE JSON-LD BLOCK
======================================================================

Paste this directly inside <head> (just before </head>). Every string, date, image dimension, and URL is grounded in the current page source and live checks; there are zero placeholder tokens, so it is valid JSON-LD as-is:

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#website",
      "url": "https://muse-kien.github.io/warren-buffett-tribute/",
      "name": "Warren Buffett (1930–2026) — A Memorial Tribute",
      "inLanguage": "en"
    },
    {
      "@type": "WebPage",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#webpage",
      "url": "https://muse-kien.github.io/warren-buffett-tribute/",
      "name": "Warren Buffett (1930–2026) — A Memorial Tribute | The Oracle of Omaha",
      "description": "A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway's compound growth, six timeless investing lessons, his own words, his letters, and a memorial guestbook.",
      "inLanguage": "en",
      "isAccessibleForFree": true,
      "datePublished": "2026-12-02",
      "dateModified": "2026-12-02",
      "isPartOf": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#website"
      },
      "primaryImageOfPage": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#portrait"
      },
      "mainEntity": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#person"
      },
      "about": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#person"
      },
      "significantLink": [
        "https://www.berkshirehathaway.com/letters/1977.html",
        "https://www.berkshirehathaway.com/letters/2023ltr.pdf",
        "https://www.berkshirehathaway.com/letters/2024ltr.pdf",
        "https://www.berkshirehathaway.com/news/nov1025.pdf"
      ]
    },
    {
      "@type": "Person",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#person",
      "name": "Warren Buffett",
      "givenName": "Warren",
      "additionalName": "Edward",
      "familyName": "Buffett",
      "alternateName": [
        "Warren Edward Buffett",
        "The Oracle of Omaha"
      ],
      "description": "Investor, philanthropist, and longtime leader of Berkshire Hathaway (1930–2026), known as The Oracle of Omaha.",
      "birthDate": "1930-08-30",
      "birthPlace": {
        "@type": "Place",
        "name": "Omaha, Nebraska"
      },
      "deathDate": "2026-12-01",
      "deathPlace": {
        "@type": "Place",
        "name": "Omaha, Nebraska"
      },
      "homeLocation": {
        "@type": "Place",
        "name": "Omaha, Nebraska"
      },
      "jobTitle": [
        "Chairman Emeritus",
        "Former Chairman and CEO"
      ],
      "affiliation": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#berkshire-hathaway"
      },
      "alumniOf": {
        "@type": "EducationalOrganization",
        "name": "Columbia Business School"
      },
      "colleague": {
        "@type": "Person",
        "name": "Charlie Munger",
        "deathDate": "2023-11-28"
      },
      "children": {
        "@type": "Person",
        "name": "Howard Buffett"
      },
      "image": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#portrait"
      },
      "mainEntityOfPage": {
        "@id": "https://muse-kien.github.io/warren-buffett-tribute/#webpage"
      },
      "sameAs": [
        "https://en.wikipedia.org/wiki/Warren_Buffett"
      ]
    },
    {
      "@type": "Organization",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#berkshire-hathaway",
      "name": "Berkshire Hathaway",
      "url": "https://www.berkshirehathaway.com/"
    },
    {
      "@type": "ImageObject",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#portrait",
      "url": "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg",
      "contentUrl": "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg",
      "encodingFormat": "image/jpeg",
      "caption": "Warren Buffett in Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)",
      "creator": {
        "@type": "Person",
        "name": "Aaron Friedman"
      },
      "creditText": "Aaron Friedman / Wikimedia Commons",
      "license": "https://creativecommons.org/licenses/by/2.0/",
      "representativeOfPage": true
    }
  ]
}
</script>

======================================================================
4. SUGGESTIONS (NON-DEFECT ENHANCEMENTS)
======================================================================

1. Enrich entity disambiguation & Image License eligibility after URL verification:
   - Look up Warren Buffett's verified Wikidata entity URL (https://www.wikidata.org/wiki/...) and Britannica URL and add them to Person.sameAs. Do NOT put berkshirehathaway.com inside Person.sameAs (it belongs on the Organization node, as done above, so search engines do not conflate the person with the company).
   - Look up the exact Wikimedia Commons File: page URL for Aaron Friedman's 2010 portrait and add it as "acquireLicensePage" on the #portrait ImageObject — Google requires both "license" and "acquireLicensePage" (or copyright/credit fields) to display the "Licensable" badge in Google Images.

2. Add minimal robots.txt and sitemap.xml at the repository root:
   - robots.txt:
     User-agent: *
     Allow: /
     Sitemap: https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml
   - sitemap.xml:
     <?xml version="1.0" encoding="UTF-8"?>
     <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
       <url>
         <loc>https://muse-kien.github.io/warren-buffett-tribute/</loc>
         <lastmod>2026-12-02</lastmod>
       </url>
     </urlset>

3. Do NOT mark up the timeline as Schema.org Event or the quotes as unverified Quotation claims:
   - Google's Event schema is strictly for upcoming/attendable events; using Event on 1930–2026 historical milestones causes Rich Result errors. Keep the timeline as semantic HTML (<ol> + <time datetime="...">).
   - Avoid encoding #quotes into JSON-LD Quotation blocks unless every quote is source-verified — notably, “If you don't find a way to make money while you sleep, you will work until you die.” is widely attributed online without a verified Berkshire/Buffett primary citation, so asserting it in JSON-LD could weaken entity trustworthiness.

4. Add Twitter/X Card tags alongside the fixed Open Graph tags:
   <meta name="twitter:card" content="summary_large_image">
   <meta name="twitter:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
   <meta name="twitter:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
   <meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
   (Note: if you want a larger landscape card for social sharing and optional Article compatibility later, generate a 1200x630 OG card image in assets/ rather than relying solely on the 798x1153 portrait.)

5. Tasteful new effect idea (aligned with semantic chronology):
   - Add a 2px gold reading-progress hairline pinned along the bottom border of the sticky <nav> (driven via requestAnimationFrame / passive scroll listener, disabled under prefers-reduced-motion: reduce), paired with converting .timeline into an <ol> with <time datetime="..."> and subtle decade jump links (1930s | 1950s | 1970s | 2000s | 2020s) — unobtrusive, dignified for a memorial, and reinforces the structured timeline hierarchy.

======================================================================
5. RATING & RANKED TOP 3 ACTIONS
======================================================================

SCORE: 2/10
(Solid <title> and <meta name="description"> are present, but structured data is completely absent, canonical/absolute OG image grounding is missing, and semantic HTML landmarks/dates are underused.)

TOP 3 ACTIONS (RANKED):
1. Paste the WebSite + WebPage + Person + Organization + ImageObject JSON-LD @graph into <head> and validate it in Schema Markup Validator and Google Rich Results Test.
2. Add <link rel="canonical">, og:url, and replace relative og:image ("assets/buffett-portrait.jpg") with the absolute HTTPS URL (plus width/height/alt and Twitter Card tags) so social scrapers and JSON-LD @ids resolve identically.
3. Add robots.txt + sitemap.xml at the GitHub Pages root and upgrade body semantics (<main>, <time datetime="..."> on timeline dates, width="798" height="1153" and CC BY 2.0 license link on the portrait) to align HTML signals with the structured data graph.
