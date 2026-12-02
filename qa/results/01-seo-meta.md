# Agent 1/40 — lens: seo-meta — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: seo-meta
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, 32,209 bytes)

==================================================
1. CONFIRMED ISSUES (VISIBLE IN SOURCE)
==================================================

[C1] Title tag exceeds SERP display budget and uses two separators
Current source:
  <title>Warren Buffett (1930–2026) — A Memorial Tribute | The Oracle of Omaha</title>
Observed issues:
- Length is 69 characters ("Warren Buffett (1930–2026) — A Memorial Tribute | The Oracle of Omaha"). Google Search typically truncates titles around 50–60 characters (~580–600px), especially with wide uppercase letters and an em-dash. "| The Oracle of Omaha" is likely to be cut off in SERPs.
- Using both "—" and "|" splits focus across three segments instead of one clear primary headline.

[C2] Meta description is over length (192 characters) and repetitive
Current source:
  <meta name="description" content="A memorial tribute to Warren Buffett (1930–2026): his life timeline, Berkshire Hathaway's compound growth, six timeless investing lessons, his own words, his letters, and a memorial guestbook.">
Observed issues:
- Content length is 192 characters, well past Google's ~150–160 character desktop snippet limit (and ~120 character mobile limit). The end ("his own words, his letters, and a memorial guestbook.") gets truncated in search results.
- Repeats "memorial" twice ("A memorial tribute..." / "...a memorial guestbook") and "his" four times.
- Omits "Oracle of Omaha" while duplicating "(1930–2026)" from the title tag.

[C3] Open Graph image uses a relative path (breaks social unfurling)
Current source:
  <meta property="og:image" content="assets/buffett-portrait.jpg">
Observed issues:
- Relative URLs fail Open Graph validation. Facebook, LinkedIn, Slack, Discord, WhatsApp, and X/Twitter require an absolute HTTPS URL (https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg) to fetch the thumbnail reliably.

[C4] Open Graph block is incomplete and lacks image dimensions/alt/locale/URL
Current source:
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/buffett-portrait.jpg">
Observed issues:
- Missing required og:url (one of the four core Open Graph tags alongside og:title, og:type, and og:image). Also missing <link rel="canonical"> in <head> to consolidate GitHub Pages URL variations (/index.html, trailing slash, tracking parameters).
- Missing og:image:width, og:image:height, og:image:type, and og:image:alt. Per live check, assets/buffett-portrait.jpg is 798x1153 JPEG; without declared dimensions, first-time social shares can render without an image until scraped asynchronously, and screen readers lack preview alt text.
- Portrait aspect-ratio hazard: 798x1153 (0.69:1 portrait) is heavily cropped by landscape feed cards (~1.91:1 on Facebook/LinkedIn), risking an awkward head/chin crop on Buffett's portrait.
- Missing og:site_name and og:locale (page uses <html lang="en">, US spelling such as "favorite", and USD "$10,000").
- Current og:title is 47 characters (solid length, though inconsistent punctuation compared with the title tag), and og:description is 103 characters — concise, but omits the Oxford comma ("life, lessons and legacy", unlike "his letters, and a memorial guestbook" in meta description) and omits "Berkshire Hathaway", one of the strongest click-through anchors.

[C5] Twitter / X Card tags are completely absent
Current source:
  No <meta name="twitter:*"> tags exist anywhere in <head>.
Observed issues:
- Missing twitter:card, twitter:title, twitter:description, twitter:image, and twitter:image:alt.
- Without twitter:card, X/Twitter frequently displays a plain link without a rich card—and even when falling back to Open Graph, the current relative og:image path fails to load.
- Important pairing detail for the existing 798x1153 portrait photo: using twitter:card="summary" crops to a 1:1 square thumbnail, preserving far more of a portrait headshot than summary_large_image (which crops ~63% vertically to ~2:1 landscape).

==================================================
2. PROPOSED EXACT REPLACEMENT TAGS (WITH CHARACTER COUNTS)
==================================================

Replace lines 6–11 of index.html (from <title> through <meta property="og:image" ...>) with the following drop-in block, which works immediately with the verified existing assets/buffett-portrait.jpg (798x1153 JPEG):

<title>Warren Buffett (1930–2026): Memorial Tribute & Legacy</title>
- Title text: "Warren Buffett (1930–2026): Memorial Tribute & Legacy" (53 characters)

<meta name="description" content="Remembering the Oracle of Omaha. Explore Warren Buffett's life timeline, Berkshire Hathaway compounding, six investing lessons, letters, and guestbook.">
- Content: "Remembering the Oracle of Omaha. Explore Warren Buffett's life timeline, Berkshire Hathaway compounding, six investing lessons, letters, and guestbook." (151 characters)

<link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
- Href: "https://muse-kien.github.io/warren-buffett-tribute/" (51 characters)

<meta property="og:type" content="website">
- Content: "website" (7 characters)

<meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
- Content: "https://muse-kien.github.io/warren-buffett-tribute/" (51 characters)

<meta property="og:site_name" content="The Oracle of Omaha">
- Content: "The Oracle of Omaha" (19 characters)

<meta property="og:locale" content="en_US">
- Content: "en_US" (5 characters)

<meta property="og:title" content="Warren Buffett (1930–2026): Memorial Tribute & Legacy">
- Content: "Warren Buffett (1930–2026): Memorial Tribute & Legacy" (53 characters)

<meta property="og:description" content="His life timeline, Berkshire Hathaway's 60-year compounding, six investing lessons, and letters. Light a candle in his memory.">
- Content: "His life timeline, Berkshire Hathaway's 60-year compounding, six investing lessons, and letters. Light a candle in his memory." (126 characters)

<meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
- Content: "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg" (78 characters)

<meta property="og:image:type" content="image/jpeg">
- Content: "image/jpeg" (10 characters)

<meta property="og:image:width" content="798">
- Content: "798" (3 characters)

<meta property="og:image:height" content="1153">
- Content: "1153" (4 characters)

<meta property="og:image:alt" content="Portrait of Warren Buffett in Omaha, Nebraska, 2010">
- Content: "Portrait of Warren Buffett in Omaha, Nebraska, 2010" (51 characters)

<meta name="twitter:card" content="summary">
- Content: "summary" (7 characters — chosen specifically for the 798x1153 portrait aspect ratio; upgrade to "summary_large_image" if you add a 1200x630 landscape social image below)

<meta name="twitter:title" content="Warren Buffett (1930–2026): Memorial Tribute & Legacy">
- Content: "Warren Buffett (1930–2026): Memorial Tribute & Legacy" (53 characters)

<meta name="twitter:description" content="His life timeline, Berkshire Hathaway's 60-year compounding, six investing lessons, and letters. Light a candle in his memory.">
- Content: "His life timeline, Berkshire Hathaway's 60-year compounding, six investing lessons, and letters. Light a candle in his memory." (126 characters)

<meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
- Content: "https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg" (78 characters)

<meta name="twitter:image:alt" content="Portrait of Warren Buffett in Omaha, Nebraska, 2010">
- Content: "Portrait of Warren Buffett in Omaha, Nebraska, 2010" (51 characters)

Note on HTML entity encoding: in HTML attribute values, "&" in "Memorial Tribute & Legacy" works in modern HTML5 browsers, or can be written as "&amp;" ("Memorial Tribute &amp; Legacy") for strict HTML validity; the rendered title/description text remains 53 characters.

==================================================
3. SUGGESTIONS (SEO-META & TASTEFUL ENHANCEMENTS)
==================================================

[S1] Create a dedicated 1200x630 landscape social card image (assets/og-card.jpg)
- The current portrait (798x1153) will get cropped awkwardly on Facebook and LinkedIn's 1.91:1 link previews. Exporting a dedicated 1200x630 JPEG styled like the dark hero section (#100d09 background, framed portrait on the left, "Warren Buffett · 1930–2026" and the tree-shade quote in Playfair Display on the right, plus Aaron Friedman CC BY 2.0 credit in small type) lets you update og:image:width to 1200, og:image:height to 630, and switch twitter:card from "summary" to "summary_large_image" for full-width social cards.

[S2] Add <meta name="robots"> and <meta name="theme-color">
- Add <meta name="robots" content="index, follow, max-image-preview:large"> so Google Search and Discover can display large image thumbnails alongside the snippet.
- Add <meta name="theme-color" content="#100d09"> so mobile browser chrome and share sheets seamlessly match the dark hero/nav (--dark: #100d09).

[S3] Add Person + WebPage JSON-LD, sitemap.xml, and robots.txt
- Since none exist yet per live checks, adding a compact JSON-LD block in <head> marking up the WebPage (with headline, description, primaryImageOfPage, and about -> Person: Warren Edward Buffett, birthDate "1930-08-30", deathDate "2026-12-01", birthPlace/deathPlace "Omaha, Nebraska") plus a minimal robots.txt and single-URL sitemap.xml on GitHub Pages helps search engines classify the tribute accurately and fast.

[S4] Replace or supplement the emoji SVG favicon for SERP and mobile share quality
- Current <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🕯️</text></svg>"> uses unencoded characters and an emoji text node, which renders inconsistently across platforms and often misses Google SERP favicon guidelines. Adding a clean static 48x48 or 32x32 PNG icon plus a 180x180 apple-touch-icon (for example, a minimal gold-on-obsidian monogram or candle vector) improves both search result branding and mobile bookmarks.

[S5] Tasteful matching effect: Subtle "Share this tribute" action beside the candle
- Once the Open Graph and Twitter cards are fixed, a quiet "Share this tribute" text button next to #candleBtn (using Web Share API where supported, with graceful clipboard copy fallback and a gentle muted-gold status line matching #candleMsg) lets visitors actually put the new social preview cards to use in a dignified, low-noise way. Also consider pairing the lit candle (#candleZone.lit) with a very subtle warm ambient radial glow behind the portrait frame so lighting the candle illuminates his corner of the hero like a real vigil.

==================================================
SCORE & TOP 3 ACTIONS
==================================================

SCORE: 4/10
(Good core intent and readable initial og:title/og:description, but penalized by a relative og:image URL that breaks social previews, missing og:url and canonical tags, zero Twitter card tags, missing image dimensions/alt, and over-length SERP title and meta description.)

TOP 3 ACTIONS (RANKED):
1. Fix og:image to the absolute HTTPS URL and add og:image:width (798), og:image:height (1153), og:image:type, og:image:alt, og:url, and <link rel="canonical"> so social crawlers actually display the portrait and stop fragmenting URLs.
2. Add the missing Twitter/X card meta tags (using twitter:card="summary" for the current 798x1153 portrait, or "summary_large_image" paired with a new 1200x630 landscape social card image).
3. Tighten <title> from 69 to 53 characters and <meta name="description"> from 192 to 151 characters (while tuning og:description to 126 characters) so Google Search and social previews render intact without mid-sentence truncation.
