# Agent 12/40 — lens: hero-impact — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: hero-impact (Agent 12 of 40)
Target: https://muse-kien.github.io/warren-buffett-tribute/

The bones of this hero are dignified: Playfair Display on #100d09 with warm gold accents immediately reads like an editorial obituary rather than a finance blog. However, several concrete layout bugs, image/CLS issues, a duplicated epitaph, and an undersized candle hold the first fold back from feeling unforgettable in the first 5 seconds.

================================================================
CONFIRMED ISSUES (visible in index.html & live check metrics)
================================================================

1. Desktop candle stick is misaligned with its own flame and looks like a 3px pin
   Source:
     .flame{width:16px;height:16px;...opacity:.16;transform:scale(.72);transition:all .8s ease}
     @media(max-width:820px){.flame{margin:0 auto}}
     .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
     @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}
   Problem:
     Above 820px, both .flame (16px wide) and .candle-stick (3px wide) are left-aligned block elements with no centering container. The flame's center sits at x=8px while the stick sits at x=0..3px, leaving the flame overhanging 13px to the right of the stick. In addition, a 3px-wide cylinder beneath a 16px flame reads like a matchstick, and opacity:.16 leaves a faint orange smudge floating in midair before the visitor clicks.
   Fix:
     Wrap the flame and a true wax pillar (e.g., 14px wide with a 2px wick) in a centered column container, and remove the unlit ghost flame:
       .candle-graphic{display:flex;flex-direction:column;align-items:center;width:28px;flex-shrink:0}
       .flame{width:14px;height:20px;border-radius:50% 50% 50% 50%/65% 65% 35% 35%;background:radial-gradient(circle at 50% 72%,#fff9e6 0 22%,#ffd76a 48%,#f59d23 78%,rgba(245,157,35,0) 82%);opacity:0;transform:scale(.5) translateY(4px);transition:opacity .7s ease,transform .7s ease}
       .candle-zone.lit .flame{opacity:1;transform:scale(1) translateY(0);box-shadow:0 0 28px 10px rgba(255,183,64,.42);animation:flick 2.6s ease-in-out infinite}
       .candle-wick{width:2px;height:6px;background:#594d38;border-radius:1px;margin-top:-1px}
       .candle-stick{width:14px;height:38px;background:linear-gradient(90deg,#cfc3a4,#efe8d6 45%,#b5a684);border-radius:2px 2px 3px 3px;box-shadow:inset 0 2px 3px rgba(0,0,0,.22)}

2. Portrait <img> lacks width/height (CLS), preload/priority, and serves an unoptimized 343,612-byte JPEG
   Source:
     <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
   Live check:
     798x1153 JPEG, 343,612 bytes, displayed in a 300px slot (.portrait{width:300px;max-width:78vw}).
   Problem:
     Without width and height attributes, the browser reserves 0px of image height before download completes, causing a severe layout shift (shifting the desktop text via align-items:center and dropping the entire mobile hero ~433px downward once the JPEG decodes). Serving 344 KB for a 300px CSS frame also slows Largest Contentful Paint on the single most important emotional element on the page.
   Fix:
     Add explicit dimensions, fetchpriority="high", and decoding="async" on the img, plus a head preload (and ideally a compressed 600px WebP + JPEG fallback):
       In <head>:
       <link rel="preload" as="image" href="assets/buffett-portrait.jpg" fetchpriority="high">
       In <figure class="portrait">:
       <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010" width="798" height="1153" fetchpriority="high" decoding="async">

3. Mobile & laptop first-fold overflow pushes the epitaph, dates, or candle CTA off-screen
   Source:
     nav .wrap{display:flex;gap:26px;align-items:center;justify-content:center;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
     .wrap{max-width:1060px;margin:0 auto;padding:0 24px}
     .hero{background:var(--dark);color:#efe8d8;padding:84px 24px 90px;position:relative;overflow:hidden}
     .portrait{width:300px;max-width:78vw}
     .candle-zone{margin-top:40px}
     #candleMsg{margin-top:12px;font-size:14px;color:#bdb193;min-height:22px}
   Problem:
     a) Double horizontal padding: .hero adds 24px left/right padding around .wrap, which already has padding:0 24px — wasting 96px of width on mobile/tablet and cramping the 300px 1fr grid between 821px and 1060px.
     b) On phones (<=820px), nav .wrap wraps 7 items with gap:26px into a tall multi-row sticky header, followed by 84px top padding and a 300px-wide x 433px-tall portrait stacked above the text. A mobile visitor's entire first viewport is consumed by the nav and portrait; the years, epitaph, and "Light a candle" button fall below the fold.
     c) Even on 1280x720 / 1366x768 laptops, 84px + 90px hero vertical padding plus the 190px vertical candle stack puts #candleBtn right at or below the bottom edge.
   Fix:
     Remove redundant horizontal padding on .hero, make mobile nav a sleek horizontal row, and compact vertical spacing + mobile portrait sizing:
       .hero{background:var(--dark);color:#efe8d8;padding:56px 0 64px;position:relative;overflow:hidden}
       @media(max-width:820px){
         nav .wrap{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;gap:18px;scrollbar-width:none}
         nav a{white-space:nowrap;font-size:12px}
         .hero{padding:32px 0 44px}
         .portrait{width:176px}
         .portrait img{aspect-ratio:4/5;object-fit:cover;object-position:50% 18%}
       }

4. Portrait frame uses a murky double border, flat sepia wash, and distracting license boilerplate
   Source:
     .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
     <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
   Problem:
     outline:6px solid #1d1912 on a #100d09 background produces a muddy, near-black slab around the photo rather than an intentional matte. Meanwhile, placing the full Wikimedia Commons license string directly under the portrait drags legal metadata into the hero's emotional focal point, even though footer .src already displays "Portrait: Aaron Friedman via Wikimedia Commons (CC BY 2.0)."
   Fix:
     Use a subtle recessed museum matte + tonal contrast and trim the hero caption to quiet location context (retaining full CC BY 2.0 attribution in footer .src):
       .portrait img{width:100%;height:auto;display:block;padding:8px;background:#16120c;border:1px solid rgba(201,169,89,.28);box-shadow:0 24px 60px rgba(0,0,0,.65);filter:grayscale(.28) sepia(.18) contrast(1.06)}
       <figcaption>Omaha, 2010 · <a href="#colophon" style="color:inherit;text-decoration:none;border-bottom:1px dotted #5a503c">Photo credit</a></figcaption>
       (And add id="colophon" to footer .src.)

5. Inverted identity hierarchy, missing exact dates, and verbatim duplicate epitaph
   Source:
     <div class="kicker">In Memoriam</div>
     <h1>Warren Buffett</h1>
     <div class="years">1930 — 2026</div>
     <p class="epitaph">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</p>
     <div class="oracle">The Oracle of Omaha</div>
     ...
     (Later in #quotes):
     <div class="quote reveal"><div class="en">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</div></div>
   Problem:
     a) Placing <div class="oracle">The Oracle of Omaha</div> below .epitaph disconnects the sobriquet from his name and makes it read like a quote attribution or orphan line.
     b) The exact tree-planting quote is repeated verbatim in #quotes (and paraphrased a third time in <footer>), dulling both occurrences. Worse, it uses a straight apostrophe ("Someone's") inside curly quotes.
     c) The full dates and place ("August 30, 1930 – December 1, 2026 · Omaha, Nebraska") and his age (96) are missing from the hero, leaving a 5-second visitor without immediate memorial closure until they scroll to .farewell or <footer>.
   Fix:
     Anchor identity, dates, and place cleanly under H1, then lead with a concise, un-duplicated epitaph:
       <div class="kicker">In Memoriam · Omaha, Nebraska</div>
       <h1>Warren Buffett</h1>
       <div class="years">The Oracle of Omaha · Aug 30, 1930 – Dec 1, 2026</div>
       <p class="epitaph">“Ninety-six years of patience, plain speaking, and compounding — a fortune built to be given away.”</p>
     (Keep the tree-planting quote in #quotes, where it lands freshly as one of his timeless sayings.)

6. Candle CTA lacks state feedback, ARIA semantics, and reduced-motion support
   Source:
     <button id="candleBtn" type="button">Light a candle in his memory</button>
     <div id="candleMsg"></div>
     ...
     .candle-zone.lit .flame{...animation:flick 2.6s ease-in-out infinite}
     ...
     function renderCandle(){
       if(localStorage.getItem('wb_candle')==='1'){
         zone.classList.add('lit');btn.textContent='Your candle is lit';
         msg.textContent='You have lit a candle in his memory. Thank you.';
       }
     }
   Problem:
     a) #candleBtn has no :focus-visible style and no aria-pressed attribute; #candleMsg has no aria-live="polite".
     b) Once lit, the button still looks clickable (cursor:pointer and gold hover fill) even though clicking it again produces zero visual or text feedback.
     c) @keyframes flick runs infinitely with no @media (prefers-reduced-motion: reduce) guard.
   Fix:
     Add aria-pressed="false" on #candleBtn, aria-live="polite" on #candleMsg, a distinct lit/settled button state (.candle-zone.lit #candleBtn{border-color:rgba(201,169,89,.45);color:var(--gold-soft);cursor:default;background:rgba(201,169,89,.08)}), visible keyboard focus rings (:focus-visible{outline:2px solid var(--gold-soft);outline-offset:3px}), and:
       @media(prefers-reduced-motion:reduce){.candle-zone.lit .flame{animation:none}}

================================================================
SUGGESTIONS (tasteful enhancements for 5-second memorability)
================================================================

1. Make the whole hero "room" warm up when the candle is lit
   Right now, .hero is a flat #100d09 box and lighting the candle only changes a 16px span. Add a soft ambient radial wash behind the portrait and candle column that blooms smoothly when .lit is active:
     .hero::before{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 55% 65% at 28% 50%,rgba(201,169,89,.07),transparent 70%);transition:opacity 1.2s ease}
     .hero::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;background:radial-gradient(circle at 52% 68%,rgba(255,183,64,.12),transparent 48%);transition:opacity 1.2s ease}
     .hero:has(.candle-zone.lit)::after, .hero.has-lit::after{opacity:1}
   (Toggle hero.classList.add('has-lit') in renderCandle() alongside zone.classList.add('lit') for universal browser support.) When a visitor clicks "Light a candle," the golden light gently washes the dark room and warms the edge of Buffett's portrait frame.

2. Merge the candle and CTA into an inline horizontal "vigil bar"
   Instead of stacking the candle vertically above the button (which wastes ~80px of first-fold height), pair the candle graphic directly to the left of the button and message inside a subtle hairline divider:
     <div class="candle-zone" id="candleZone">
       <div class="candle-row">
         <div class="candle-graphic" aria-hidden="true">
           <div class="flame"></div>
           <div class="candle-wick"></div>
           <div class="candle-stick"></div>
         </div>
         <div>
           <button id="candleBtn" type="button" aria-pressed="false">Light a candle in his memory</button>
           <div id="candleMsg" aria-live="polite"></div>
         </div>
       </div>
     </div>
   With .candle-zone{margin-top:28px;padding-top:24px;border-top:1px solid rgba(201,169,89,.18)} and .candle-row{display:flex;align-items:flex-end;gap:18px} (centered on <=820px), the flame sits right beside the action and the entire hero comfortably clears a 720px laptop fold.

3. Soften the bottom edge of the portrait into the dark hero canvas
   Add a subtle vignette overlay via .portrait-frame::after (background:linear-gradient(to top,rgba(16,13,9,.45),transparent 35%)) inside the matte border so the portrait feels illuminated from above rather than pasted as a bright rectangle onto dark charcoal.

4. Add a quiet scroll-cue / memorial anchor at the bottom edge of the hero
   A whisper-quiet link below the fold line (e.g., "Read Berkshire's farewell ↓" pointing to the .farewell section) creates an immediate editorial rhythm from the hero's stillness into the December 1, 2026 announcement without breaking the 5-second visual calm.

SCORE: 6/10

TOP 3 ACTIONS (RANKED)
1. Fix first-fold framing & portrait delivery: add width="798" height="1153", fetchpriority="high", and a <link rel="preload"> for the portrait (plus compress assets/buffett-portrait.jpg from 343 KB down to <70 KB WebP/JPEG), remove double .hero/.wrap horizontal padding, turn mobile nav into a single horizontal strip, and cap mobile portrait size so name, dates, epitaph, and candle fit above the fold on both phones and 720p laptops.
2. Rebuild the candle as a centered, room-warming ritual: replace the misaligned 3px stick and .16-opacity ghost flame with a centered 14px wax pillar inside an inline horizontal vigil bar, disable/settle the button after lighting with ARIA feedback and reduced-motion support, and illuminate the hero backdrop with a warm radial glow when lit.
3. Restructure hero hierarchy & fix the duplicated epitaph: place "The Oracle of Omaha · Aug 30, 1930 – Dec 1, 2026" directly beneath <h1>Warren Buffett</h1>, replace the verbose Wikimedia caption under the portrait with quiet location text, and write a dedicated memorial epitaph so the tree-planting quote in #quotes is no longer duplicated.
