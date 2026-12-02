# Agent 33/40 — lens: engagement — model: gemini-4-neon-xhigh

QA/QC REVIEW — AGENT 33 OF 40
LENS: Engagement & Shareability
TARGET: https://muse-kien.github.io/warren-buffett-tribute/

This tribute already has strong emotional bones: dignified typography, warm editorial contrast, a clear life narrative, and three distinct interactive hooks (candle, compound calculator, guestbook) inside a single 32 KB file. Where it loses visitors — and fails to get forwarded to friends — is in broken link previews, missing share mechanics, an uncaught localStorage hazard that can kill every interactive element in restricted browsers, credibility slips in the calculator and quotes, and a local-only guestbook placed after four outbound PDF exits.

======================================================================
PART 1: CONFIRMED ISSUES (VISIBLE IN SOURCE)
======================================================================

1. BROKEN SOCIAL SHARE PREVIEW (RELATIVE og:image + MISSING SHARE METADATA)
Source:
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/buffett-portrait.jpg">

Why this hurts engagement/shareability:
- og:image uses a relative path. Open Graph parsers (X/Twitter, WhatsApp, iMessage, LinkedIn, Slack, Discord, Facebook) require an absolute https:// URL; relative paths routinely fail to render an image preview, leaving friends with a bare URL that gets ignored.
- Missing og:url, og:site_name, og:image:alt, og:image:width/height, canonical link, and all twitter:* tags.
- The portrait is 798x1153 (vertical portrait). On landscape preview cards (1.91:1), this crops heavily and risks cutting off Buffett's face unless a dedicated 1200x630 OG card is used (or twitter:card="summary" is used as an interim fallback).

Exact fix (immediate — replace lines 7–11, and upgrade og:image to a 1200x630 assets/og-card.jpg once created):
  <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:site_name" content="Warren Buffett Memorial Tribute">
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, test his compounding snowball, read his letters, and leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
  <meta property="og:image:width" content="798">
  <meta property="og:image:height" content="1153">
  <meta property="og:image:alt" content="Portrait of Warren Buffett in Omaha, 2010">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta name="twitter:description" content="Light a candle, explore 60 years of compounding, and leave a tribute for the Oracle of Omaha.">
  <meta name="twitter:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">

---

2. UNCAUGHT localStorage ACCESS CAN CRASH ALL INTERACTIVE FEATURES
Source:
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
  renderCandle();

and in guestbook submit:
  localStorage.setItem(KEY,JSON.stringify(list.slice(0,100)));

Why this hurts engagement:
- Guestbook's load() wraps localStorage in try/catch, but renderCandle(), the candle click handler, and guestbook's setItem() do NOT.
- Because renderCandle() executes BEFORE the compound bar observer, compound calculator, and guestbook listeners are attached, any strict in-app browser, sandboxed webview, or cookie-blocked session that throws SecurityError on localStorage.getItem() aborts the entire script IIFE — freezing the compound bars at width:0, breaking the calculator sliders, and disabling the guestbook form.

Exact fix (add a tiny safe storage wrapper at the top of the IIFE):
  var store={
    get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},
    set:function(k,v){try{localStorage.setItem(k,v);return true}catch(e){return false}}
  };

Then replace all localStorage.getItem / localStorage.setItem calls with store.get / store.set (and track an in-memory fallback flag so lighting the candle still works visibly even when storage is blocked).

---

3. CANDLE RITUAL: DESKTOP ALIGNMENT BUG, DEAD SECOND CLICK, AND NO NEXT-STEP BRIDGE
Source (CSS):
  .flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;...}
  @media(max-width:820px){.flame{margin:0 auto}}
  .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
  @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}

Source (JS):
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });

Why this hurts engagement:
- Visual bug on desktop (>820px): .flame is 16px wide starting at left:0 while .candle-stick is 3px wide starting at left:0. The candle stick sits under the far-left edge of the flame instead of centered under it.
- Dead-end button: after lighting, #candleBtn remains enabled with hover/pointer affordance, yet clicking it does nothing — it feels broken.
- Missed conversion bridge: the moment a visitor lights the candle is their highest point of emotional commitment, yet there is no prompt to sign the guestbook or share the tribute.

Exact fix (CSS):
  .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin:2px 0 0 6.5px}
  @media(max-width:820px){.candle-stick{margin:2px auto 0}}
  .candle-zone.lit #candleBtn{border-color:rgba(201,169,89,.45);color:var(--gold-soft);cursor:default}
  .candle-zone.lit #candleBtn:hover{background:transparent;color:var(--gold-soft)}
  .candle-next{display:none;margin-top:10px;font-size:14px;gap:16px;flex-wrap:wrap}
  .candle-zone.lit .candle-next{display:inline-flex}

Exact fix (HTML inside .candle-zone, right after #candleMsg):
  <div class="candle-next">
    <a href="#guestbook">Leave a note in the guestbook &rarr;</a>
    <a href="#top" id="heroShare">Share this tribute</a>
  </div>

Exact fix (JS — disable button cleanly after lighting and record date):
  function renderCandle(litDate){
    var saved=store.get('wb_candle');
    if(saved||litDate){
      zone.classList.add('lit');
      btn.textContent='Candle lit in his memory';
      btn.disabled=true;
      btn.setAttribute('aria-pressed','true');
      var when=litDate||(saved==='1'?'':saved);
      msg.textContent=when
        ? 'Your candle was lit on '+when+'. Thank you for remembering him.'
        : 'You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){
    var d=new Date().toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'});
    store.set('wb_candle',d);
    renderCandle(d);
  });

---

4. COMPOUND CALCULATOR: SELF-CONTRADICTORY PUNCHLINE + WRONG STATIC FALLBACK
Source (HTML):
  <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>

Source (JS):
  cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";

Why this hurts engagement:
- Mathematical contradiction: $10,000 * (1.199^30) = $2,311,682, not $2,375,704 (so the static HTML flashes an inaccurate number before JS runs).
- Worse, the copy destroys the "aha!" moment: it holds the time period identical ("for the same period") and compares two different rates (10% vs 19.9%), then claims "the gap is not the rate. It's the decades." That is logically backwards. Even worse, when the user pushes the slider to 20%, their total exceeds Berkshire's 19.9% and the line makes no sense at all.
- Engaging visitors with compounding requires showing how violently back-loaded time is (mirroring Buffett earning the vast majority of his fortune after age 50).

Exact fix (HTML fallback):
  <div class="small" id="calcNote">61% of that final sum is created in just the last 10 years — at Berkshire's 19.9% over 30 years: $2,311,682.</div>

Exact fix (JS inside calc()):
  var finalVal=a*Math.pow(1+r,y);
  var brkVal=a*Math.pow(1.199,y);
  cOut.textContent=fmt(finalVal);
  if(y>10){
    var tenYrsEarlier=a*Math.pow(1+r,y-10);
    var lastDecadePct=Math.round(((finalVal-tenYrsEarlier)/finalVal)*100);
    cNote.textContent=lastDecadePct+"% of that wealth is built in just the final 10 years. At Berkshire's 19.9% over "+y+" years: "+fmt(brkVal)+".";
  } else {
    var plusTen=a*Math.pow(1+r,y+10);
    cNote.textContent="Hold 10 more years ("+(y+10)+" yrs total) and it grows to "+fmt(plusTen)+". At Berkshire's 19.9% over "+y+" years: "+fmt(brkVal)+".";
  }

---

5. COMPOUNDING BAR CHART: MISMATCHED DATE RANGES & UNLABELED 6X SCALE DISTORTION
Source:
  <div class="bar-row">
    <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
    <div class="track"><div class="fill" data-w="100"></div></div>
  </div>
  <div class="bar-row">
    <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
    <div class="track"><div class="fill sp" data-w="4"></div></div>
  </div>
  <p class="note">Per Berkshire Hathaway's annual reports: per-share market value rose 5,502,284% from 1964–2024 (S&amp;P 500: 39,054%) — about 19.9% compounded annually for six decades — and kept growing through 2025, his final year.</p>

Why this hurts engagement:
- Financially literate readers (Buffett's core audience and primary sharers) immediately spot that $6,088,896 includes 2025 while $39,154 ($100 * 391.54) stops at 2024 — comparing 61 years against 60 years.
- True visual ratio is $39,154 / $6,088,896 = 0.64%, yet data-w="4" draws the S&P bar more than 6x larger without telling the reader. Showing the true ~1% sliver alongside a "155x larger" callout is actually far more jaw-dropping and shareable.

Exact fix:
- Align both bars to the exact same Berkshire 2024 annual report window (1964–2024: $5,502,384 vs. $39,154 — 140.5x) OR update both consistently through 2025.
- Set data-w="1" (with min-width:4px on .fill.sp so it stays visible) and add a parenthetical note:
  <div class="bar-lbl"><span>S&amp;P 500 with dividends (1964–2024 · ~0.7% of Berkshire's bar)</span><b>$39,154</b></div>

---

6. ZERO SHARE BUTTONS ANYWHERE + UNLINKED OFFICIAL MEMORIAL EMAIL
Source:
- No share controls exist anywhere in index.html.
- Farewell section:
  Memorial messages: rememberingwarren@brka.com.</p>

Why this hurts engagement/shareability:
- People share memorials at three exact emotional peaks: (1) right after lighting a candle, (2) when reading a quote that hits home, and (3) right after signing the guestbook or reaching the closing epitaph. Without a one-tap share/copy button, mobile users have to tap the address bar, copy, switch apps, and paste — most won't bother.
- Leaving rememberingwarren@brka.com as unlinked plain text adds unnecessary friction for visitors moved enough to send condolences to Berkshire.

Exact fix for the email:
  Memorial messages: <a href="mailto:rememberingwarren@brka.com?subject=In%20Memory%20of%20Warren%20Buffett">rememberingwarren@brka.com</a>.</p>

Exact fix for a lightweight native Share + Copy Link bar (add in footer above .src, and hook #heroShare to the same handler):
  <div class="share-bar">
    <button type="button" class="share-btn" data-share="native">Share this memorial</button>
    <button type="button" class="share-btn" data-share="copy">Copy link</button>
    <span class="share-status" aria-live="polite"></span>
  </div>

JS handler:
  var SHARE_URL='https://muse-kien.github.io/warren-buffett-tribute/';
  var SHARE_TITLE='Warren Buffett (1930–2026) — A Memorial Tribute';
  var SHARE_TEXT='Light a candle, explore 60 years of compounding, and leave a tribute for the Oracle of Omaha.';
  function sharePage(statusEl,forceCopy){
    if(!forceCopy && navigator.share){
      navigator.share({title:SHARE_TITLE,text:SHARE_TEXT,url:SHARE_URL}).catch(function(){});
      return;
    }
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(SHARE_URL).then(function(){
        if(statusEl) statusEl.textContent='Link copied — thank you for sharing.';
      });
    } else {
      window.prompt('Copy this memorial link:',SHARE_URL);
    }
  }

---

7. REPEATED QUOTES + ONE MISATTRIBUTED VIRAL QUOTE UNDERMINE CREDIBILITY
Source:
- Repeated 3 times:
  Hero: “Someone's sitting in the shade today because someone planted a tree a long time ago.”
  #quotes #5: “Someone's sitting in the shade today because someone planted a tree a long time ago.”
  Footer: “He may be gone, but every lesson on this page is a tree he planted — and we are all sitting in its shade.”
- Repeated twice:
  Lesson V & #quotes #4: “It takes 20 years to build a reputation and five minutes to ruin it.”
  Lesson VI & #quotes #6: “The most important investment you can make is in yourself.”
- Misattributed quote (#quotes #7):
  <div class="quote reveal"><div class="en">“If you don't find a way to make money while you sleep, you will work until you die.”</div></div>

Why this hurts engagement/shareability:
- Readers scrolling down hit déjà vu on 3 of the 7 quotes, slowing reading momentum right before the end of the page.
- "Make money while you sleep" is widely documented as internet apocrypha with no verified Buffett source. Buffett's actual fans and value-investing communities routinely refuse to share tributes containing fake Buffett quotes.

Exact fix (replace #quotes items 4–7 with verified, unrepeated Buffett quotes that deepen the emotional arc):
  <div class="quote reveal"><div class="en">“Only when the tide goes out do you discover who's been swimming naked.”</div></div>
  <div class="quote reveal"><div class="en">“Games are won by players who focus on the playing field — not by those whose eyes are glued to the scoreboard.”</div></div>
  <div class="quote reveal"><div class="en">“The stock market is a device for transferring money from the impatient to the patient.”</div></div>
  <div class="quote reveal"><div class="en">“When you get to my age, you'll really measure your success in life by how many of the people you want to have love you actually do love you.”</div></div>

---

8. GUESTBOOK EMPTY-ROOM PARADOX, MISSING FEEDBACK/CONTROLS, AND POOR FUNNEL PLACEMENT
Source:
  <p>Your words are saved in this browser, so every time you return, your candle and your message to him are still here.</p>
  ...
  <input id="gName" type="text" maxlength="60" placeholder="Your name" required>
  <textarea id="gText" maxlength="600" placeholder="What you want to say to him…" required></textarea>
  <button type="submit">Sign the guestbook</button>
  ...
  if(!list.length){entriesEl.innerHTML='<p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p>';return;}

Why this hurts engagement:
- Contradictory framing: telling the user "The guestbook is still empty — be the first" implies a public guestbook while the subtitle admits only their browser will ever see it. That reduces motivation to write.
- Blank-page friction: "What you want to say to him…" is intimidating with no guiding prompt, no character counter (despite maxlength="600"), no confirmation message after submission, no delete button if the user makes a typo, and no way to share or forward what they just wrote.
- Funnel leak: #letters sits directly above #guestbook with four target="_blank" links to multi-page Berkshire PDFs/HTML pages. Clicking any letter pulls engaged readers off-site right before they reach the guestbook!

Exact fix:
1) Move <section class="guest" id="guestbook"> ABOVE <section class="letters" id="letters"> (and reorder the last two nav links to match) so readers hit the guestbook right after the emotional high of "Warren & Charlie" and "In His Own Words," then read external letters afterward.
2) Fix the empty-state copy to match reality and reduce blank-page friction:
  <textarea id="gText" maxlength="600" placeholder="A lesson he taught you, a memory, or a line of gratitude…" required></textarea>
  <div class="gmeta"><span id="gCount">0 / 600</span></div>
3) After submitting, show a tasteful inline confirmation + action links on each entry: "Copy tribute" and "Also send to rememberingwarren@brka.com" (pre-filled mailto:) + a subtle "Remove" button for typos. That gives writing a tribute real-world meaning even on a static site.

---

9. STICKY NAV CLIPS ANCHORED SECTIONS (ESPECIALLY #life) & BLOATS MOBILE VIEWPORT
Source:
  nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.92);backdrop-filter:blur(8px);border-bottom:1px solid #2c2618}
  nav .wrap{display:flex;gap:26px;align-items:center;justify-content:center;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
  ...
  <section id="life" style="padding-top:20px">

Why this hurts engagement:
- None of the anchored sections (#life, #compound, #lessons, #quotes, #letters, #guestbook) have scroll-margin-top. Clicking "Life" in the nav scrolls right over "1930 — 2026" and clips the heading behind the sticky bar because #life only has padding-top:20px.
- On narrow mobile screens (360–420px), 7 links with gap:26px and flex-wrap:wrap stack into 2–3 rows (~95–120px tall), consuming ~15–18% of the screen while reading.

Exact fix (CSS):
  section[id]{scroll-margin-top:68px}
  @media(max-width:640px){
    nav .wrap{flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto;gap:18px;padding:10px 16px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
    nav .wrap::-webkit-scrollbar{display:none}
    nav a{white-space:nowrap;font-size:12px}
  }

---

10. HERO PORTRAIT LAYOUT SHIFT & UNOPTIMIZED WEIGHT HURT FIRST-IMPRESSION RETENTION
Source:
  <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">

Live check confirms: 343,612 bytes (798x1153 JPEG), rendered at 300px wide.
Why this hurts engagement/SEO:
- Missing width and height attributes causes Cumulative Layout Shift (CLS) on initial load, pushing the hero epitaph and candle button down just as a mobile visitor arriving from a shared link tries to read or tap.
- 344 KB for a 300px portrait slows LCP on mobile cellular connections (where most shared-link traffic arrives).

Exact fix (HTML):
  <img src="assets/buffett-portrait.jpg" width="798" height="1153" decoding="async" fetchpriority="high" alt="Warren Buffett in Omaha, 2010">
(And re-encode to ~600px wide WebP/AVIF + compressed JPEG fallback ~45–65 KB using <picture>.)

======================================================================
PART 2: SUGGESTIONS (TASTEFUL NEW EFFECTS, ENGAGEMENT & SEO)
======================================================================

1. TASTEFUL CANDLELIGHT ATMOSPHERE + UNIFIED RITUAL ACROSS THE PAGE
- When the visitor lights the candle in the hero, softly warm the hero background with a faint radial golden aura behind the flame (CSS transition on a ::before pseudo-element, disabled under @media (prefers-reduced-motion: reduce)) and let 3–4 subtle golden embers drift upward and fade.
- Carry the lit state down to the guestbook: if the visitor already lit their candle, render a tiny glowing flame next to their signed entry; if not, include a quiet opt-in checkbox inside the guestbook form ("Also light a candle with my tribute"). Unifying both rituals dramatically raises completion of both actions.

2. ONE-TAP "SHAREABLE KEEPSAKE CARD" FOR QUOTES & GUESTBOOK TRIBUTES (ZERO DEPENDENCIES)
- Add a subtle "Copy" and "Save card" button beneath each quote in #quotes and on each signed guestbook entry.
- Using ~40 lines of vanilla HTML5 Canvas, render a crisp 1080x1080 dark-parchment-and-gold image card (Playfair Display quote/tribute + subtle lit candle motif + "Warren Buffett · 1930–2026 · muse-kien.github.io/warren-buffett-tribute"). People rarely screenshot plain web text cleanly; giving them a museum-quality keepsake card to post to Instagram Stories, LinkedIn, or WhatsApp is one of the highest-leverage organic sharing engines a memorial page can have.

3. UPGRADE THE COMPOUND CALCULATOR INTO A SHAREABLE "SNOWBALL" WIDGET
- Add three one-tap preset buttons right above the sliders so visitors interact immediately instead of scrolling past:
  [ Age 11: $114 in 1942 ]  [ $100 in Berkshire (1965) ]  [ Starting Today ]
- Add a minimal inline SVG curve that updates live as sliders move, shading the final 10 years in gold so visitors visually feel why patience is everything.
- Add a "Share my snowball" button that copies a URL with query parameters (e.g., ?amt=10000&rate=10&yrs=40#compound) and hydrates the sliders on page load when a friend opens it.

4. REAL GLOBAL CANDLE COUNTER (OPTIONAL TINY SERVERLESS UPGRADE) & CURATED TRIBUTES
- A memorial page feels alive when visitors sense they are standing beside thousands of others. Even on static GitHub Pages, a free Cloudflare Worker + KV (or Upstash/Counter API) takes ~25 lines and lets the hero show: "14,280 candles lit around the world" — and lets the guestbook optionally accept moderated/public entries (or embed Giscus via GitHub Discussions).
- If staying 100% static with no backend at all, solve the "empty room" effect by placing 3–4 short, verified, attributed public tributes (e.g., Greg Abel, Bill Gates, Tim Cook, Howard Buffett) in a "Voices Remembering Him" block above the personal remembrance form so the space feels warm and inhabited before the visitor writes.

5. SUBTLE READING-PROGRESS HAIRLINE, ACTIVE NAV STATE & STAT ROLL-UP
- Add a 2px gold reading-progress line along the bottom border of the sticky <nav> (driven by a single passive scroll listener) plus active-link highlighting via IntersectionObserver. On a 10-section page, subtle visual progress measurably improves scroll-to-end completion.
- Add a gentle 900ms number count-up on the 6 .stat .num tiles when scrolled into view (strictly gated behind !matchMedia('(prefers-reduced-motion: reduce)').matches) and add @media print { .reveal { opacity:1 !important; transform:none !important; } } so anyone printing the tribute gets the complete page.

6. DEDICATED 1200x630 OG CARD + SEO DISCOVERABILITY PACKAGE
- Create assets/og-card.jpg (1200x630): charcoal #100d09 background, Buffett's portrait framed on the left, Playfair Display "Warren Buffett · 1930–2026" and the shade/tree quote on the right, and switch twitter:card to summary_large_image. This single asset has the largest effect on link-preview click-through rates across X, LinkedIn, WhatsApp, and iMessage.
- Add JSON-LD (<script type="application/ld+json">) defining a WebPage + mainEntity Person for Warren E. Buffett (birthDate "1930-08-30", deathDate "2026-12-01", birthPlace/deathPlace "Omaha, Nebraska", sameAs Wikipedia/Berkshire URLs).
- Add robots.txt and sitemap.xml at the repo root so search engines index the tribute quickly during peak memorial search demand.
- Add a lightweight privacy-friendly analytics snippet (Cloudflare Web Analytics or GoatCounter — free, cookie-free) so the owner can measure actual scroll depth, candle clicks, calculator interactions, and shares.

======================================================================
SCORE & TOP 3 ACTIONS
======================================================================

SCORE: 6/10

TOP 3 ACTIONS (RANKED BY ENGAGEMENT & SHAREABILITY IMPACT):
1. Fix social share previews & add native share hooks everywhere: make og:image an absolute URL (ideally a dedicated 1200x630 assets/og-card.jpg), add og:url/canonical/twitter:* tags, link rememberingwarren@brka.com, and add Web Share API + Copy Link controls after the candle, on quotes, after guestbook submission, and in the footer.
2. Fix the broken interactive foundations & credibility slips: wrap all localStorage calls in try/catch (preventing full-script failure in restricted browsers), fix the desktop candle wick alignment and dead post-lit click state, fix the calculator's self-contradictory "not the rate, it's the decades" copy + static fallback + mismatched S&P timeframe, and replace the 3 duplicate quotes and 1 misattributed quote.
3. Rework the guestbook funnel so visitors actually sign: move #guestbook above the outbound #letters PDF links, resolve the "empty room" contradiction (with either a lightweight real counter/guestbook backend or curated attributed tributes + one-click shareable keepsake card & mailto:rememberingwarren@brka.com bridge), and add scroll-margin-top + single-row mobile nav scrolling so getting there feels effortless.
