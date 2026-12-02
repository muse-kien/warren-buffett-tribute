# Agent 8/40 — lens: mobile-ux — model: gemini-4-hydrogen-xhigh

MOBILE-UX QA/QC REVIEW (Agent 8 of 40)
Target: Warren Buffett Memorial Tribute (index.html, 32,209 bytes)
Viewport Focus: 360px mobile width, hero collapse, nav wrapping, timeline, tap targets, chart/widget legibility.
Note on tables/charts: The page contains no <table> elements; quantitative presentation relies on the .stats grid, .bars comparison bars, and .calc interactive widget, which are evaluated below.

========================================================================
CONFIRMED ISSUES (VISIBLE IN SOURCE)
========================================================================

1. Sticky navbar wraps into 3-4 tall rows at 360px, lacks 44px tap targets, and covers section headings on anchor jumps
   - Source:
     nav .wrap{display:flex;gap:26px;align-items:center;justify-content:center;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
     nav a{color:#cfc4a4;text-decoration:none;font-size:13.5px;letter-spacing:.18em;text-transform:uppercase}
     nav .brand{font-family:"Playfair Display",serif;font-size:17px;letter-spacing:.04em;text-transform:none;color:#efe8d8}
     and:
     <section id="life" style="padding-top:20px">
   - Why it fails on 360px mobile:
     (a) gap:26px applies 26px to BOTH column-gap and row-gap. Across 7 links inside 312px of .wrap content width, the nav wraps into 3-4 rows with 26px vertical gaps between every row, making the sticky header roughly 150-180px tall (around 22-28% of a 640-780px mobile viewport).
     (b) nav a has zero padding; at 13.5px with line-height:1.75, each link's tap height is ~23.6px, well below the 44px mobile touch target guideline.
     (c) Anchored targets (#life, #compound, #lessons, #quotes, #letters, #guestbook) have no scroll-margin-top, so tapping a nav link scrolls the heading underneath the sticky nav. #life is hit hardest because its inline style="padding-top:20px" reduces top clearance to 20px.
   - Exact fix:
     Add anchor clearance globally and convert the nav links at small widths into a single horizontally scrollable strip with 44px-tall tap targets:
     nav a{color:#cfc4a4;text-decoration:none;font-size:13.5px;letter-spacing:.18em;text-transform:uppercase;min-height:44px;display:inline-flex;align-items:center;padding:0 4px}
     [id]{scroll-margin-top:80px}
     @media(max-width:720px){
       nav .wrap{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;gap:4px;padding:4px 16px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
       nav .wrap::-webkit-scrollbar{display:none}
       nav a{flex:0 0 auto;padding:0 10px;font-size:12.5px;letter-spacing:.14em;white-space:nowrap}
       nav .brand{font-size:15px;padding-left:0;margin-right:6px}
       [id]{scroll-margin-top:60px}
     }
     Also remove inline style="padding-top:20px" on <section id="life"> (or move tighter spacing to a desktop-only rule).

2. Hero double horizontal padding makes the portrait overflow its grid column, pushes CTA off-screen, and triggers ~400px CLS
   - Source:
     .wrap{max-width:1060px;margin:0 auto;padding:0 24px}
     .hero{background:var(--dark);color:#efe8d8;padding:84px 24px 90px;position:relative;overflow:hidden}
     .hero .wrap{display:grid;grid-template-columns:300px 1fr;gap:56px;align-items:center}
     @media(max-width:820px){.hero .wrap{grid-template-columns:1fr;text-align:center}.hero .portrait{margin:0 auto}}
     .portrait{width:300px;max-width:78vw}
     .hero .epitaph{max-width:560px;margin:26px 0 0;font-size:19px;color:#d9d0ba;font-style:italic;font-family:"Playfair Display",serif}
     #candleMsg{margin-top:12px;font-size:14px;color:#bdb193;min-height:22px}
     <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
   - Why it fails on 360px mobile:
     (a) Double horizontal padding: .hero adds 24px left/right padding AND its child .wrap adds another 24px left/right padding (96px total), leaving only 264px of content width at 360px (224px at 320px). Meanwhile .portrait is width:300px;max-width:78vw (280.8px at 360px), which is wider than the 264px track and protrudes rightward into the padding (plus the 6px outline), rendering off-center to the right.
     (b) Above-the-fold bloat: 84px top padding + ~406px portrait height (798x1153 ratio) + 56px gap pushes <h1>Warren Buffett</h1> and #candleBtn down near or past the fold on 640-740px screens.
     (c) Missing width/height attributes on <img> causes ~400px of vertical Cumulative Layout Shift while the 343,612-byte JPEG downloads over cellular.
     (d) Between 561px and 820px, .hero .epitaph has margin:26px 0 0 with max-width:560px inside a text-align:center block, leaving the quote box flush left.
     (e) #candleMsg sets min-height:22px (1 line), but "You have lit a candle in his memory. Thank you." wraps to 2 lines at 360px, shifting subsequent sections down when tapped.
   - Exact fix:
     Remove horizontal padding from .hero so .wrap controls gutters uniformly, constrain .portrait to the column width, and reserve image and message dimensions:
     .hero{background:var(--dark);color:#efe8d8;padding:84px 0 90px;position:relative;overflow:hidden}
     .portrait{width:min(300px,100%)}
     .portrait img{width:100%;height:auto;aspect-ratio:798/1153;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
     #candleMsg{margin-top:12px;font-size:14px;color:#bdb193;min-height:44px}
     @media(max-width:820px){
       .hero{padding:36px 0 56px}
       .hero .wrap{grid-template-columns:1fr;gap:28px;text-align:center}
       .hero .portrait{margin:0 auto;width:min(230px,64vw)}
       .hero .epitaph{margin:20px auto 0}
     }
     HTML:
     <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010" width="798" height="1153" fetchpriority="high">

3. Timeline wastes horizontal space at 360px, squeezing 14 entries into a 248px strip
   - Source:
     .timeline::before{content:"";position:absolute;left:19px;top:6px;bottom:6px;width:1px;background:var(--line)}
     .tl-item{position:relative;padding:0 0 40px 64px}
     .tl-item::before{content:"";position:absolute;left:13px;top:9px;width:13px;height:13px;border-radius:50%;background:var(--paper);border:2px solid var(--gold)}
   - Why it fails on 360px mobile:
     Inside 312px of .wrap width, padding-left:64px reserves 38px of dead empty gutter after the dot (which ends at x=26px), squeezing 14 timeline descriptions into 248px and compounding vertical scroll distance with 40px bottom padding per item.
   - Exact fix:
     @media(max-width:560px){
       .wrap{padding:0 16px}
       .timeline::before{left:8px}
       .tl-item{padding:0 0 28px 34px}
       .tl-item:last-child{padding-bottom:0}
       .tl-item::before{left:2px;top:8px}
       .tl-year{font-size:21px}
     }

4. Comparison bar labels wrap awkwardly and the S&P 500 bar shrinks to a tiny ~12px sliver at 360px
   - Source:
     .bar-row .bar-lbl{display:flex;justify-content:space-between;font-size:15px;margin-bottom:8px;gap:12px;flex-wrap:wrap}
     .bar-row .bar-lbl b{font-family:"Playfair Display",serif;font-size:19px}
     <div class="track"><div class="fill sp" data-w="4"></div></div>
   - Why it fails on 360px mobile:
     (a) Both "Berkshire Hathaway (under Buffett)" + "$6,088,896" and "S&P 500 (the market average)" + "≈ $39,154" exceed 312px, causing flex-wrap:wrap to drop the bold dollar figure onto a left-aligned second line with a 12px row gap.
     (b) data-w="4" renders the S&P 500 bar at ~12.5px wide on a 312px track (visually a tiny speck that still exaggerates the true 0.64% ratio by 6x).
   - Exact fix:
     @media(max-width:560px){
       .bar-row .bar-lbl{flex-direction:column;align-items:flex-start;gap:2px}
     }
     Also add a clear visual scale note directly beside/below the track (or a toggleable linear/log view) so mobile readers understand why the S&P 500 bar is only a sliver against Berkshire's 60-year curve.

5. Compound calculator fails mobile UX: overflow at max output, double padding, 1,000 steps on 252px, tiny slider thumbs, unlinked labels
   - Source:
     .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
     .calc label{display:flex;justify-content:space-between;font-size:15px;color:#ddd3ba}
     .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px}
     .calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(34px,5.4vw,50px);font-weight:700;color:#f2ead6}
     and:
     <label>Starting amount <output id="oAmt">$10,000</output></label>
     <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
   - Why it fails on 360px mobile:
     (a) Double padding (24px .wrap + 30px .calc each side) shrinks the inner width to 252px at 360px (212px at 320px).
     (b) At max sliders ($100,000, 20%, 60 years), #calcOut outputs "$5,634,751,435" (14 unbreakable characters) at 34px Playfair bold (~252-280px wide), which overflows the 252px container and can trigger horizontal page scrolling on 320-360px phones.
     (c) Unstyled <input type="range"> renders a ~16-20px native thumb on mobile (hard to grab, far under 44x44px), and min="100" max="100000" step="100" puts 1,000 discrete steps across 252px (~4 steps per CSS pixel), making exact finger adjustments impossible.
     (d) <label> lacks for="rAmt" / for="rRate" / for="rYrs" and lacks flex-wrap:wrap + gap, so tapping the label does not focus the control and enlarged OS text can collide with <output>.
   - Exact fix:
     HTML: bind labels via for="rAmt", for="rRate", for="rYrs", and change #rAmt to step="500" (or min="500" step="500"):
     <label for="rAmt">Starting amount <output id="oAmt">$10,000</output></label>
     <input type="range" id="rAmt" min="500" max="100000" step="500" value="10000">
     (Do the same for="rRate" and for="rYrs".)
     CSS:
     .calc label{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap;font-size:15px;color:#ddd3ba}
     .calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(26px,7vw,50px);font-weight:700;color:#f2ead6;overflow-wrap:anywhere}
     .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px;min-height:44px;cursor:pointer;background:transparent}
     .calc input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:28px;height:28px;border-radius:50%;background:var(--gold-soft);border:2px solid #171410}
     .calc input[type=range]::-moz-range-thumb{width:28px;height:28px;border-radius:50%;background:var(--gold-soft);border:2px solid #171410}
     @media(max-width:560px){.calc{padding:22px 16px 20px}}

6. Lessons cards grid overflows viewports narrower than 348px
   - Source:
     .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}
   - Why it fails on small phones:
     At 360px with 24px .wrap padding, 300px leaves just 12px margin. On 320px viewports (or with OS scrollbar/zoom), 272px inner width cannot hold a 300px minimum track, forcing horizontal overflow across the page.
   - Exact fix:
     .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:22px}
     @media(max-width:560px){.card{padding:22px 20px}}

7. Guestbook inputs trigger iOS Safari auto-zoom, and entries lack word wrapping
   - Source:
     .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line);color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}
     .entry .tx{color:var(--ink-soft);margin-top:4px;white-space:pre-wrap}
   - Why it fails on mobile:
     (a) font-size:15.5px is below 16px, triggering automatic viewport zoom in iOS Safari whenever a visitor taps #gName or #gText.
     (b) .entry .tx lacks overflow-wrap:anywhere, so any pasted URL or unbroken string widens the container past 312px at 360px.
   - Exact fix:
     .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line);color:var(--ink);padding:13px 16px;font:inherit;font-size:16px;border-radius:2px;width:100%}
     .entry .nm,.entry .tx{overflow-wrap:anywhere}

8. Scroll-reveal threshold and missing reduced-motion / touch states
   - Source:
     .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
     and:
     var rio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target);}})},{threshold:.12});
   - Why it hurts mobile:
     (a) On 360px, .stats stacks into 6 tall blocks (~900px total height). Waiting for 12% intersection (~108px scrolled into view) delays visibility on short mobile screens; similarly, no prefers-reduced-motion media query disables the 22px translate, 1.6s bar fill, or 2.6s infinite flame animation.
     (b) Hover-only rules (:hover on nav a, #candleBtn, .lcard, button) have no :active tactile tap feedback and can stick on iOS after a tap.
   - Exact fix:
     Lower threshold to 0.03 (with rootMargin: '0px 0px -24px 0px'), add @media(hover:hover) around :hover rules, add :active tap feedback (e.g., transform:scale(.98)), and add:
     @media(prefers-reduced-motion:reduce){
       html{scroll-behavior:auto}
       .reveal{opacity:1;transform:none;transition:none}
       .fill,.flame,.candle-zone.lit .flame{transition:none;animation:none}
     }

========================================================================
SUGGESTIONS (MOBILE UX POLISH & TASTEFUL EFFECTS)
========================================================================

1. Compact 2-column stats grid on 360px screens
   Currently .stats uses minmax(210px,1fr), stacking all 6 cards into ~900px of vertical height on 360px. With @media(max-width:560px) using grid-template-columns:repeat(2,1fr), padding:20px 12px, and .stat .num{font-size:clamp(24px,6.8vw,34px)}, all 6 key figures read cleanly in roughly half the vertical scroll.

2. Tasteful reading progress hairline + active section pill in mobile nav
   Add a subtle 2px gold progress bar pinned along the bottom edge of <nav> (driven via requestAnimationFrame scroll ratio or CSS scroll-driven animation where supported) and highlight the currently visible section's nav link via IntersectionObserver. Combined with the single-row scrollable mobile nav, mobile readers get clear orientation across a long multi-section tribute without sacrificing screen height.

3. Touch-friendly preset chips in the Compound Calculator + gentler candle aura
   Because dragging sliders on a 360px touchscreen is coarse, add 3-4 quick preset buttons above the sliders (e.g., "$100 · 60 yrs", "$10k · 30 yrs", "$1k · 40 yrs") with min-height:44px so mobile visitors can test Buffett's snowball with single taps. Pair the lit candle (#candleZone.lit) with a soft radial amber halo behind .candle-zone for an atmospheric, zero-clutter memorial touch.

4. Mobile PDF badges and tappable memorial email
   Three of the four .lcard links point to external PDFs (2023ltr.pdf, 2024ltr.pdf, nov1025.pdf). Adding a small "PDF ↗" tag (and "↗" on 1977.html) warns mobile users before tapping triggers a full-screen PDF download. Also link rememberingwarren@brka.com as <a href="mailto:rememberingwarren@brka.com">rememberingwarren@brka.com</a> and consider a small "Share tribute" button using navigator.share on mobile devices that support it.

5. Responsive portrait asset for 4G mobile LCP
   Serve a mobile-sized portrait via <picture> / srcset (e.g., ~500w WebP alongside the 343KB 798x1153 JPEG) so mobile connections load the hero portrait faster.

========================================================================
SCORE: 5/10
========================================================================

TOP 3 ACTIONS (RANKED)
1. Fix sticky <nav> wrapping, tap targets, and scroll-margin-top: stop 7 links from stacking into a ~160px sticky block by switching mobile nav to a 44px-tall horizontal scroll strip and adding scroll-margin-top to anchored IDs so section titles (especially #life) are never hidden behind the bar.
2. Fix .hero double horizontal padding, portrait centering, and CLS: remove horizontal padding from .hero, size .portrait with min(300px,100%) (and min(230px,64vw) on mobile), add width="798" height="1153" on <img>, tighten mobile hero spacing so <h1> and #candleBtn sit cleanly in view, and set min-height:44px on #candleMsg.
3. Make .calc, .cards, .timeline, and .guest mobile-safe at 320-360px: cut .calc mobile padding, scale #calcOut safely for 14-digit results, add for="..." labels + 28px custom range thumbs + coarser step="500", fix .cards with minmax(min(100%,300px),1fr), tighten .timeline left padding to 34px on mobile, and bump .guest input/textarea font-size to 16px to prevent iOS auto-zoom.
