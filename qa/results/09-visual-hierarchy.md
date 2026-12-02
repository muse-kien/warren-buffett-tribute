# Agent 9/40 — lens: visual-hierarchy — model: gemini-4-hydrogen-xhigh

INDEPENDENT QA/QC REVIEW — VISUAL HIERARCHY (AGENT 9 OF 40)
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, 32,209 bytes)
Lens: visual-hierarchy (Astryx standard: token-first, 4/8px grid, editorial craft, no AI slop)

----------------------------------------------------------------------
CONFIRMED ISSUES (VISIBLE IN SOURCE)
----------------------------------------------------------------------

1. Incomplete Token-First System & 20+ Hardcoded One-Off Colors
The palette declares 10 color tokens, leaves --dark-2 completely unused, and scatters over 20 un-tokenized hex colors across nav, hero, dark cards, light cards, and inputs. Meanwhile, spacing, radius, and type scales have zero tokens.

Quoted code:
  :root{
    --ink:#17130c; --ink-soft:#3d362a; --paper:#f6f1e6; --paper-2:#efe7d6;
    --gold:#a8852f; --gold-soft:#c9a959; --line:#d8cdb4; --dark:#100d09; --dark-2:#1a1610;
    --muted:#6f6450;
  }
  nav{...background:rgba(16,13,9,.92);...border-bottom:1px solid #2c2618}
  nav a{color:#cfc4a4;...}
  nav .brand{...color:#efe8d8}
  .portrait img{...border:1px solid #4a3f24;outline:6px solid #1d1912;...}
  .portrait figcaption{...color:#8d8268;...}
  .hero .years{...color:#cbbd97;...}
  .hero .epitaph{...color:#d9d0ba;...}
  .hero .oracle{...color:#9a8f74;...}
  #candleBtn:hover{...color:#14100a}
  #candleMsg{...color:#bdb193;...}
  .track{...background:#2a251b;...}
  .calc{...border:1px solid #3a3425;background:#171410;...}
  .card{...background:#fbf8f1;...}
  .letters a.lcard{...border:1px solid #3a3425;background:#171410;...}
  .guest input,.guest textarea{background:#fffdf8;...}
  .guest button:hover{background:#93762a}
  .entry{...background:#fbf8f1;...}

Exact fix:
Consolidate all surface, border, and ink tiers into semantic tokens in :root (alongside spacing, radius, and type tokens), and remove unused --dark-2 or actually wire it to dark cards:
  :root{
    --ink:#17130c; --ink-soft:#3d362a; --muted:#6f6450;
    --paper:#f6f1e6; --paper-2:#efe7d6; --paper-card:#fbf8f1; --paper-input:#fffdf8;
    --dark:#100d09; --dark-2:#171410; --dark-track:#2a251b;
    --dark-ink:#f2ead6; --dark-ink-soft:#c9bfa4; --dark-muted:#a99e83;
    --gold:#8c6b1f; --gold-hover:#745716; --gold-soft:#c9a959;
    --line:#d8cdb4; --line-dark:#3a3425;
    --radius-sm:4px;
    --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px;
    --space-6:24px; --space-8:32px; --space-10:40px; --space-12:48px; --space-16:64px; --space-20:80px;
  }

2. Permanent Orphan Grid on Letters Section (3+1 Desktop Split)
Because .letters .lgrid constrains width to 900px while requiring four columns of at least 230px plus three 18px gaps (4*230 + 3*18 = 974px > 900px), four cards can NEVER sit in one row on any screen size. "Nov 2025" is permanently stranded alone on row 2 next to two empty slots.

Quoted code:
  .letters .lgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;max-width:900px;margin:0 auto}

Exact fix:
Use an explicit responsive 4 -> 2 -> 1 grid that matches the 4-item count and the 1060px container on an 8px gap:
  .letters .lgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;max-width:1012px;margin:0 auto}
  @media(max-width:960px){.letters .lgrid{grid-template-columns:repeat(2,1fr)}}
  @media(max-width:560px){.letters .lgrid{grid-template-columns:1fr}}

3. Asymmetric 4+2 Orphan Grid on Stats Bento & Mobile Card Overflow
Inside .wrap (1060px - 48px padding - 2px border = 1010px), .stats fits 4 columns (4*210 + 3*1 = 843px) and rejects 5 (1054px). With 6 .stat items, desktop always renders 4 narrow cells on top and 2 oversized cells below. Meanwhile, .cards uses minmax(300px,1fr), which overflows narrow 320px viewports (where inner width is 272px).

Quoted code:
  .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}

Exact fix:
Lock .stats to a balanced 3x2 grid (collapsing to 2x3 and 1x6), and clamp .cards min width to 100%:
  .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line)}
  @media(max-width:760px){.stats{grid-template-columns:repeat(2,1fr)}}
  @media(max-width:480px){.stats{grid-template-columns:1fr}}
  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,288px),1fr));gap:24px}

4. Hero Double Horizontal Padding & Mobile Portrait Clipping + Missing Dimensions
.hero adds 24px left/right padding on top of .wrap's 24px left/right padding (96px total horizontal inset). On a 375px phone, inner container width drops to 279px, while .portrait requests max-width:78vw (292.5px) plus a 6px outline on each side — overflowing the wrapper and getting clipped by overflow:hidden. Also, the 798x1153 portrait img omits width/height attributes, causing CLS on initial paint.

Quoted code:
  .hero{background:var(--dark);color:#efe8d8;padding:84px 24px 90px;position:relative;overflow:hidden}
  .portrait{width:300px;max-width:78vw}
  .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">

Exact fix:
Remove horizontal padding from .hero (let .wrap handle the 24px gutter), set portrait max-width to 100%, replace the border+outline hack with a single clean token frame, and add intrinsic image dimensions:
  .hero{background:var(--dark);color:var(--dark-ink);padding:80px 0 88px;position:relative;overflow:hidden}
  .portrait{width:100%;max-width:296px}
  .portrait img{width:100%;height:auto;display:block;border:1px solid #4a3f24;padding:8px;background:#171410;filter:sepia(.2) contrast(1.03)}
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010" width="798" height="1153" decoding="async">

5. Broken Typography Inheritance: Missing Playfair Weight 400 & Loose 1.75 Heading Line-Height
body sets font-weight:300 and line-height:1.75. Google Fonts only imports Playfair Display at weights 500, 700, 900 (plus italic 500, 600). Every Playfair element that omits font-weight (.hero .years, .hero .epitaph, .farewell blockquote, .quote .en, .card .no, .letters .lyr, .entry .nm, .calc label output, nav .brand, footer .big) requests weight 300 from a stylesheet that lacks 300 and 400. Worse, headings and display numerals (.sec-head h2, .tl-year, .card h3, .calc h3, .friend h3) inherit line-height:1.75 from body, bloating multi-line titles and misaligning timeline years from their dots. Meanwhile, h3 jumps unpredictably across 5 sizes (19px, 20px, 21px, 23px, 26px) while .stat .num (40px) and .calc .result .big (up to 50px) visually overpower section h2s (30px–44px).

Quoted code:
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500;1,600&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">
  body{background:var(--paper);color:var(--ink);font-family:"Be Vietnam Pro",system-ui,sans-serif;font-weight:300;line-height:1.75;font-size:17px}
  h1,h2,h3,.serif{font-family:"Playfair Display",Georgia,serif}
  .tl-item h3{font-size:20px;margin:2px 0 4px}
  .calc h3{font-size:23px;text-align:center;margin-bottom:6px}
  .card h3{font-size:21px;margin:8px 0 8px}
  .day .item h3{font-size:19px;margin:8px 0 6px}
  .friend h3{font-size:26px;margin-bottom:12px}

Exact fix:
Load Playfair Display 400/500/700/900 + italic 400/600 and use Be Vietnam Pro 400 for body copy (300 looks spindly on warm cream paper); reset display line-height and unify h3 scale:
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,700;0,900;1,400;1,600&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
  body{background:var(--paper);color:var(--ink);font-family:"Be Vietnam Pro",system-ui,sans-serif;font-weight:400;line-height:1.7;font-size:16px}
  h1,h2,h3,.serif{font-family:"Playfair Display",Georgia,serif;line-height:1.2}
  .tl-year{font-family:"Playfair Display",Georgia,serif;font-size:24px;font-weight:700;line-height:1.2;color:var(--gold)}
  /* Standardize h3 to 22px across cards/items/timeline, and promote .friend columns to h2 or 28px lead headings */

6. Pervasive 4/8px Grid Violations & Asymmetric Inline Section Padding
Multiple sizes, gaps, padding, and border radii ignore the 4/8px rhythm, and section#life breaks section cadence with inline style="padding-top:20px" while neighboring sections use 84px. Also, .tl-item:last-child keeps padding-bottom:40px while .timeline::before runs to bottom:6px, leaving a 34px dangling vertical line below the last timeline entry, and .quote::after sits 22px below its quote and 44px above the next quote.

Quoted code:
  body{...font-size:17px}
  .reveal{opacity:0;transform:translateY(22px);...}
  nav .wrap{...gap:26px;...}
  nav a{...font-size:13.5px;...}
  .hero{...padding:84px 24px 90px;...}
  .hero h1{...margin:18px 0 6px}
  .hero .epitaph{...margin:26px 0 0;font-size:19px;...}
  .hero .oracle{margin-top:14px;font-size:13.5px;...}
  #candleBtn{...padding:12px 28px;font-size:15px;...border-radius:2px;...}
  section{padding:84px 0}
  <section id="life" style="padding-top:20px">
  .cards{...gap:22px}
  .day .items{...gap:22px}
  .card{...padding:30px 28px;border-radius:3px}
  .stat{...padding:34px 22px;...}
  .entry{...padding:20px 22px;border-radius:3px}
  footer{...padding:60px 24px 72px;...}
  .quote{max-width:800px;margin:0 auto 44px;text-align:center}
  .quote::after{content:"· · ·";display:block;color:var(--gold);margin-top:22px;...}

Exact fix:
Snap all spacing, sizing, and radii to the 4/8px grid, remove the inline style on #life, trim the final timeline item padding, and center the quote dinkus evenly:
  body{...font-size:16px}
  .reveal{opacity:0;transform:translateY(24px);...}
  nav .wrap{...gap:24px;padding:12px 24px}
  nav a{...font-size:12px;...}
  section{padding:80px 0}
  #life{padding-top:32px} /* in stylesheet via class, not inline */
  .cards,.day .items,.letters .lgrid{gap:24px}
  .card,.entry{padding:24px;border-radius:4px}
  .stat{padding:32px 24px}
  #candleBtn{padding:12px 24px;font-size:16px;border-radius:4px}
  .tl-item:last-child{padding-bottom:0}
  .quote{max-width:800px;margin:0 auto 32px;text-align:center}
  .quote::after{content:"· · ·";display:block;color:var(--gold);margin-top:32px;letter-spacing:.48em}

7. WCAG Contrast Failures on Light Gold Text & Primary Guestbook Button
--gold (#a8852f) on --paper (#f6f1e6) yields only ~3.08:1 contrast, failing WCAG AA (4.5:1) on body links (a{color:var(--gold)}), 12px uppercase kickers (.sec-head .kicker), .card .no, and .entry .nm. Similarly, .guest button sets white (#fff) on --gold (#a8852f), yielding ~3.46:1 (and ~4.3:1 on #93762a hover), below 4.5:1 for normal-size text.

Quoted code:
  --gold:#a8852f;
  a{color:var(--gold)}
  .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
  .guest button{background:var(--gold);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
  .guest button:hover{background:#93762a}

Exact fix:
Darken light-surface gold to #866518 (~5.0:1 on #f6f1e6 and ~5.3:1 against #fff) while reserving --gold-soft (#c9a959) strictly for dark surfaces:
  --gold:#866518; --gold-hover:#6d5112; --gold-soft:#c9a959;
  .guest button{background:var(--gold);color:#fff;border:0;padding:12px 24px;font:inherit;font-weight:600;letter-spacing:.04em;cursor:pointer;border-radius:4px}
  .guest button:hover{background:var(--gold-hover)}

8. Cheap Visual Tells ("AI Slop") & Broken Candle / Chart Proportions
- Raw OS emojis in the favicon and "A Day in His Life" (a cartoon cheeseburger and music note next to an obituary) break editorial dignity and render inconsistently across platforms.
- The CSS candle places a 16px flame atop a 3px stick (5.3x wider than the candle itself), making it look like a glowing matchstick/pin.
- The compounding bar chart encodes $6,088,896 at data-w="100" and $39,154 at data-w="4", inflating the S&P 500 bar by more than 6x (actual ratio is 0.64%), while the headline says "$100, Left Alone for 60 Years" (1965) and the note switches to "1964–2024" and "through 2025".
- The calculator note unconditionally asserts "the gap is not the rate. It's the decades." even when the user varies the rate slider at 1 year.

Quoted code:
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🕯️</text></svg>">
  .flame{width:16px;height:16px;...}
  .candle-stick{width:3px;height:40px;...margin-top:2px}
  <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
  <div class="track"><div class="fill" data-w="100"></div></div>
  <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
  <div class="track"><div class="fill sp" data-w="4"></div></div>
  <div class="item reveal"><div class="ic">📚</div><h3>500 Pages a Day</h3>...</div>
  <div class="item reveal"><div class="ic">🍔</div><h3>The $3.17 Breakfast</h3>...</div>
  <div class="item reveal"><div class="ic">♠️</div><h3>Bridge on Sundays</h3>...</div>
  <div class="item reveal"><div class="ic">🎵</div><h3>The Ukulele</h3>...</div>

Exact fix:
- Replace the favicon emoji with a geometric SVG monogram ("WB" in gold serif on #100d09).
- Replace the 4 emoji .ic blocks with crisp 24x24 single-stroke SVG line icons (1.5px stroke in var(--gold)) or editorial uppercase tags (e.g., "01 · READING", "02 · RITUAL", "03 · MIND", "04 · JOY").
- Rebuild the candle as a proportional inline SVG (12px ivory wax body, 2px wick, brass dish base, 14px flame) aligned cleanly beside #candleBtn.
- Replace the distorted 100% vs 4% bars with a clean inline SVG decade-by-decade growth curve (1965–2025) or an explicitly labeled dual-scale comparison, and align the headline period with the cited source year.

9. Hero Text Order, Sticky Nav Occlusion, Form Width Mismatch & Missing Accessibility Polish
- Inside .hero, .oracle ("The Oracle of Omaha") appears AFTER .epitaph, reading like a signature/attribution for the quote rather than Buffett's title under his name.
- nav is position:sticky;top:0 (~52px tall), yet none of the #life, #compound, #lessons, #quotes, #letters, #guestbook targets define scroll-margin-top, causing anchor clicks to hide section kickers under the sticky bar. Also, nav .brand sits inside justify-content:center with gap:26px, offering no visual anchor separating site identity from section links.
- .guest form is max-width:560px while .entries directly beneath it is max-width:680px, creating a jarring 120px step-out between form and entries.
- No :focus-visible styles and no @media (prefers-reduced-motion: reduce) rule exist for .reveal, .flame, .fill, or html{scroll-behavior:smooth}.

Quoted code:
  <div class="kicker">In Memoriam</div>
  <h1>Warren Buffett</h1>
  <div class="years">1930 — 2026</div>
  <p class="epitaph">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</p>
  <div class="oracle">The Oracle of Omaha</div>
  ...
  .guest form{max-width:560px;margin:0 auto 46px;display:grid;gap:14px}
  .entries{max-width:680px;margin:0 auto;display:grid;gap:16px}

Exact fix:
Move .oracle above .epitaph (or merge with years: "The Oracle of Omaha · 1930 — 2026"); add scroll-margin-top:64px to section[id]; set both .guest form and .entries to max-width:640px; style custom range sliders and visible focus rings; and disable reveal/flicker animations under prefers-reduced-motion: reduce.

----------------------------------------------------------------------
SUGGESTIONS (ENHANCEMENTS & TASTEFUL EFFECTS)
----------------------------------------------------------------------

1. Ambient Candlelight Hero Illumination (Tasteful New Effect)
When the visitor lights the candle (#candleZone.lit), expand a subtle, multi-stop radial-gradient warm amber glow behind the hero portrait and epitaph using a ::before pseudo-element on .hero (transitioning opacity from 0 to 1 over 1.2s). It makes the tribute interaction transform the atmosphere of the entire opening fold rather than only lighting a 16px flame.

2. Break the Repetitive Centered-Header Cadence
Eight consecutive sections use the exact same centered kicker + h2 + 64px gold rule template, while .friend skips headers altogether. Give #life (Timeline) and #lessons a 2-column sticky left-rail header on desktop (grid-template-columns: 320px 1fr; position: sticky; top: 88px), add a balanced header to .friend ("Friendship & Succession"), and add an understated editorial drop-cap (Playfair Display, 3.4em, float:left) to the opening paragraph of .farewell or .friend.

3. Reading Progress Hairline & Active Section Tracking
Add a 2px --gold-soft reading-progress hairline along the bottom edge of the sticky nav (driven by scrollY / scrollable height via requestAnimationFrame) and highlight the active nav anchor with a subtle gold underline as sections cross the viewport.

4. Decade Era Dividers & Custom Range Sliders
Group the 14-item timeline under 3 subtle era sub-labels (Foundations 1930–1958, Building Berkshire 1965–1988, Stewardship & Legacy 2006–2026) so the scroll feels structured rather than an unbroken 14-item list. Style input[type=range] explicitly with ::-webkit-slider-runnable-track / ::-webkit-slider-thumb in #2a251b and #c9a959 so the calculator matches the bespoke dark aesthetic instead of showing default OS sliders.

5. Guestbook Visual Polish & Form Structure
Add accessible <label> elements paired with a subtle live character count ("0 / 600") on the guestbook textarea, and frame .empty-note inside a dashed --line card so the bottom of the light section lands with intentional balance above the dark footer.

----------------------------------------------------------------------
SCORE: 5/10
----------------------------------------------------------------------
Rationale: Strong foundational palette and serif/cream editorial mood, held back by an incomplete token layer (~20 hardcoded colors, unused --dark-2), widespread 4/8px grid drift, two guaranteed orphan grids (.letters 3+1 and .stats 4+2), mobile hero clipping, broken Playfair weight/line-height inheritance, low gold-on-paper contrast, and several AI-slop touches (raw emojis, toothpick candle, distorted 4% comparison bar).

TOP 3 ACTIONS (RANKED)
1. Refactor CSS around a strict token layer and 4/8px scale: eliminate the 20+ hardcoded hex colors, fix WCAG contrast on --gold (#866518 on light surfaces, --gold-soft on dark), load Playfair Display 400 + Be Vietnam Pro 400, reset display line-heights, and unify the 5 conflicting h3 sizes.
2. Repair broken grids and mobile hero geometry: convert .letters .lgrid to 4->2->1 and .stats to 3->2->1 so zero cards orphan; remove .hero's duplicate horizontal padding, add width="798" height="1153" on the portrait, add scroll-margin-top:64px for sticky nav offsets, and align .guest form and .entries to 640px.
3. Strip AI-slop details and elevate interactive craft: replace the 4 emoji icons and candle favicon with bespoke SVG line marks, replace the 3px-stick candle with a proportional SVG taper + ambient hero glow on light-up, and replace the distorted 4% S&P bar with an accurate SVG compounding curve.
