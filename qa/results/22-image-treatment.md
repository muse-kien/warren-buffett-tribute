# Agent 22/40 — lens: image-treatment — model: gemini-4-carbon-medium

QA/QC REVIEW — AGENT 22 OF 40
LENS: image-treatment
TARGET: https://muse-kien.github.io/warren-buffett-tribute/

OVERVIEW OF IMAGE STRATEGY: IS ONE PORTRAIT ENOUGH?
One solemn portrait in the hero establishes quiet dignity, so the page should NOT become a noisy photo gallery. However, across nine sections (~3,800px of vertical scroll), relying on a single photograph leaves the lower 85% of the page visually starved—most noticeably in the "Warren & Charlie" tribute and the 96-year timeline—while the "A Day in His Life" section falls back on bright, glossy OS color emojis that clash with the parchment-and-gold aesthetic. Furthermore, that single 300px-wide portrait currently weighs 343,612 bytes (91.4% of the entire page payload) and breaks social preview cards. The right strategy is "curated restraint": optimize the hero portrait down to ~25 KB via responsive WebP, add 2–3 public-domain/CC archival photographs below the fold (lazy-loaded and sepia-matched), harmonize the emoji icons, and ship a dedicated 1200x630 Open Graph card.


====================================================================
PART 1: CONFIRMED ISSUES (VISIBLE IN SOURCE & LIVE METRICS)
====================================================================

1. BROKEN OPEN GRAPH IMAGE URL, WRONG ASPECT RATIO (798x1153), AND MISSING SOCIAL META TAGS (SEO / SHARING)
Criticized code (lines 10–11):
<meta property="og:type" content="website">
<meta property="og:image" content="assets/buffett-portrait.jpg">

Why it fails:
- The Open Graph specification requires an absolute URL (https://...). Relative paths like "assets/buffett-portrait.jpg" fail outright in X/Twitter, Slack, WhatsApp, LinkedIn, and several Mastodon/Discord parsers.
- A 798x1153 vertical portrait (~0.69:1) gets aggressively center-cropped into a 1.91:1 landscape rectangle on social feeds, slicing off Buffett's forehead and chin.
- Missing og:image:width, og:image:height, og:image:alt, og:image:type, and twitter:card / twitter:image tags prevent first-share rendering (crawlers will not display an uncached image on the first share without explicit dimensions).

Exact replacement (generate a 1200x630 composite card at assets/og-tribute-1200x630.jpg featuring the sepia portrait on #100d09 dark background alongside the Playfair Display title):
<meta property="og:type" content="website">
<meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
<meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/og-tribute-1200x630.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Portrait of Warren Buffett (1930–2026) — A Memorial Tribute">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta name="twitter:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
<meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/og-tribute-1200x630.jpg">


2. MISSING INTRINSIC DIMENSIONS, NO WEBP CONVERSION, NO RESPONSIVE SRCSET/SIZES, AND MISSING LCP PRIORITY (PERFORMANCE & CORE WEB VITALS)
Criticized code (lines 148–151):
    <figure class="portrait">
      <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
      <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
    </figure>

Why it fails:
- Cumulative Layout Shift (CLS): Omitting width="798" and height="1153" means the browser cannot compute the 0.692 aspect ratio before downloading the image header. On viewports <=820px (where .hero .wrap stacks vertically), the entire headline, dates, epitaph, and candle jump downward by ~433px once the image arrives.
- Payload bloat (343,612 bytes vs 32,209 bytes HTML): CSS constrains .portrait to width:300px; max-width:78vw. A 1x desktop screen needs 300px width; a 2x Retina display needs 600px width. Serving a 343 KB 798x1153 JPEG to every visitor wastes ~310 KB. Exporting 300w, 600w, and 798w WebP variants (quality 80) reduces transfer size to ~14 KB (1x) and ~32 KB (2x)—a ~90% reduction.
- Lazy-loading rule & LCP priority: Because this hero portrait IS the above-the-fold Largest Contentful Paint (LCP) element, you must NOT put loading="lazy" on it (doing so delays LCP). Instead, it explicitly requires fetchpriority="high" and decoding="async". (Reserve loading="lazy" strictly for below-the-fold images—see Suggestion 1.)
- Alt text SEO: The alt text can be slightly richer for Google Images and screen readers while staying factual.

Exact replacement (paired with pre-generated 300w, 600w, and 798w WebP + compressed JPEG fallback):
    <figure class="portrait">
      <picture>
        <source type="image/webp"
                srcset="assets/buffett-portrait-300w.webp 300w,
                        assets/buffett-portrait-600w.webp 600w,
                        assets/buffett-portrait-798w.webp 798w"
                sizes="(max-width: 385px) 78vw, 300px">
        <img src="assets/buffett-portrait-600w.jpg"
             srcset="assets/buffett-portrait-300w.jpg 300w,
                     assets/buffett-portrait-600w.jpg 600w,
                     assets/buffett-portrait.jpg 798w"
             sizes="(max-width: 385px) 78vw, 300px"
             width="798"
             height="1153"
             fetchpriority="high"
             decoding="async"
             alt="Portrait of Warren Buffett in Omaha, Nebraska (2010)">
      </picture>
      <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
    </figure>


3. FLAT SEPIA FILTER & ABRUPT STUDIO EDGES AGAINST THE #100D09 HERO BACKGROUND
Criticized code (lines 35–36):
  .portrait{width:300px;max-width:78vw}
  .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}

Why it fails:
- Without height:auto on .portrait img, adding HTML width/height attributes will stretch the image vertically unless height:auto is explicitly declared in CSS.
- Aaron Friedman's 2010 photograph has cool flash highlights and saturated warm skin tones. Applying only filter:sepia(.22) contrast(1.02) leaves residual magenta/orange cast in the skin rather than a cohesive archival silver-warmth tone, and the bright studio background meets the 1px border abruptly without depth.

Exact replacement (fixes aspect ratio with height:auto, refines the archival tone curve by pulling saturation down before warming, and adds a museum-grade inset vignette via a wrapper):
  .portrait{width:300px;max-width:78vw}
  .portrait picture{position:relative;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;box-shadow:0 22px 48px rgba(0,0,0,.65)}
  .portrait picture::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 38px rgba(16,13,9,.52);pointer-events:none}
  .portrait img{width:100%;height:auto;display:block;aspect-ratio:798/1153;filter:grayscale(.28) sepia(.32) contrast(1.06) brightness(.96)}


4. FULL-COLOR SYSTEM EMOJIS CLASH WITH ARCHIVAL SEPIA PALETTE IN "A DAY IN HIS LIFE"
Criticized code (lines 94 and 291–294):
  .day .item .ic{font-size:30px}
  ...
      <div class="item reveal"><div class="ic">📚</div><h3>500 Pages a Day</h3>...
      <div class="item reveal"><div class="ic">🍔</div><h3>The $3.17 Breakfast</h3>...
      <div class="item reveal"><div class="ic">♠️</div><h3>Bridge on Sundays</h3>...
      <div class="item reveal"><div class="ic">🎵</div><h3>The Ukulele</h3>...

Why it fails:
- Apple, Windows, and Android render 📚, 🍔, and 🎵 as bright, glossy, multi-colored 3D cartoons (neon greens, bright reds, royal blues) directly on top of the muted --paper-2 (#efe7d6) memorial parchment.

Exact fix (tone-match the existing glyph icons into antique gold/ink monochrome with 1 line of CSS, or replace with thin-stroke inline SVGs):
  .day .item .ic{font-size:28px;filter:grayscale(1) sepia(.85) contrast(1.1) brightness(.78);opacity:.88}


====================================================================
PART 2: SUGGESTIONS (VISUAL STRATEGY, TASTEFUL EFFECTS & IMAGE SEO)
====================================================================

SUGGESTION 1 — EXPAND FROM 1 PHOTO TO A 3-PHOTO ARCHIVAL ARC (BELOW-THE-FOLD LAZY LOADING)
Keep the hero clean, then add just two below-the-fold archival photographs from Wikimedia Commons (public domain / CC BY) to break up the long text scroll, using loading="lazy" and decoding="async" plus the exact same sepia filter:
A) Public-domain White House photograph (zero attribution friction): President Barack Obama awarding Warren Buffett the Presidential Medal of Freedom (Feb 15, 2011, photo by Lawrence Jackson, Public Domain), placed alongside the 2006/2010 philanthropy timeline milestones.
B) "Warren & Charlie" section (line 301): Add a quiet two-shot of Buffett and Charlie Munger above or beside the two text columns.

Exact HTML pattern for any below-the-fold archival photo (demonstrating proper lazy loading):
<figure class="archival-fig reveal">
  <picture>
    <source type="image/webp"
            srcset="assets/buffett-munger-480w.webp 480w, assets/buffett-munger-960w.webp 960w"
            sizes="(max-width: 760px) 90vw, 460px">
    <img src="assets/buffett-munger-480w.jpg"
         width="960" height="640"
         loading="lazy"
         decoding="async"
         alt="Warren Buffett and Charlie Munger conversing in Omaha">
  </picture>
  <figcaption>Partner and friend for over six decades — Charlie Munger (1924–2023) &amp; Warren Buffett</figcaption>
</figure>

Matching CSS:
  .archival-fig{margin:0 auto 36px;max-width:480px}
  .archival-fig img{width:100%;height:auto;display:block;border:1px solid var(--line);padding:6px;background:#fbf8f1;filter:grayscale(.3) sepia(.3) contrast(1.05)}
  .archival-fig figcaption{font-size:13px;color:var(--muted);text-align:center;margin-top:10px;font-style:italic}


SUGGESTION 2 — TASTEFUL EFFECT: CANDLELIGHT WARMTH ON THE PORTRAIT WHEN THE VISITOR LIGHTS THE CANDLE
Right now, clicking "Light a candle in his memory" animates the tiny 16px flame (#candleZone.lit), while the portrait 56px to its left stays static and cold. Using modern CSS :has() (gracefully ignored by older browsers, zero JS needed), lighting the candle can cast a subtle, warm amber rim-light onto the right edge of Buffett's frame and gently warm his portrait's shadows—an understated, deeply moving interaction.

Exact CSS addition (append after .candle-zone.lit .flame rule at line 46):
  .portrait picture,.portrait img{transition:box-shadow 1.2s ease,border-color 1.2s ease,filter 1.2s ease}
  .hero:has(.candle-zone.lit) .portrait picture{
    border-color:#7a612c;
    box-shadow:0 22px 48px rgba(0,0,0,.65), 14px 6px 42px -8px rgba(245,166,48,.22);
  }
  .hero:has(.candle-zone.lit) .portrait img{
    filter:grayscale(.18) sepia(.38) contrast(1.06) brightness(.99);
  }


SUGGESTION 3 — TASTEFUL EFFECT: SUBTLE PAPER-GRAIN TEXTURE & VECTOR WATERMARK WITHOUT EXTRA HTTP REQUESTS
Instead of heavy background images, add an inline SVG fractalNoise data-URI overlay at 2.5% opacity on .hero so the dark #100d09 backdrop feels like fine cotton rag paper surrounding the framed portrait, and optionally place a faint, gold-tinted SVG facsimile of Warren Buffett's signature (public domain on Wikimedia Commons) under the Berkshire farewell quote in .farewell.


SUGGESTION 4 — IMAGE SEO: INCLUDE FULL-RESOLUTION IMAGE OBJECT IN PERSON JSON-LD
When adding structured data to <head>, bind both the original high-resolution portrait and the 1200x630 card in Schema.org Person / WebPage JSON-LD so Google Knowledge Graph and Google Images index the tribute image with proper creditText and license:

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Warren Buffett",
  "alternateName": "The Oracle of Omaha",
  "birthDate": "1930-08-30",
  "deathDate": "2026-12-01",
  "image": {
    "@type": "ImageObject",
    "url": "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg",
    "width": 798,
    "height": 1153,
    "caption": "Warren Buffett in Omaha, 2010",
    "creditText": "Aaron Friedman, Wikimedia Commons",
    "license": "https://creativecommons.org/licenses/by/2.0/"
  }
}
</script>


====================================================================
SUMMARY & PRIORITIES
====================================================================

SCORE: 5/10

TOP 3 ACTIONS (RANKED):
1. Fix the hero <picture>/<img> pipeline: add explicit width="798" height="1153" + height:auto (eliminating mobile CLS), add fetchpriority="high" decoding="async" (never loading="lazy" on the hero LCP), and serve 300w/600w/798w WebP srcset variants to cut image weight from 343 KB to ~25 KB.
2. Replace the relative, portrait-cropped og:image tag with an absolute HTTPS URL pointing to a dedicated 1200x630 landscape social preview card, complete with og:image:width, og:image:height, og:image:alt, and twitter:card="summary_large_image".
3. Upgrade the visual treatment and storytelling: refine the portrait's sepia/vignette CSS (plus the :has(.candle-zone.lit) candlelight rim-glow), mute the 4 full-color OS emojis in "A Day in His Life", and add 1–2 lazy-loaded archival WebP photos below the fold (starting with Buffett & Charlie Munger).
