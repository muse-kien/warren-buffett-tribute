# Agent 7/40 — lens: accessibility — model: gemini-4-hydrogen-xhigh

ACCESSIBILITY QA/QC REVIEW (WCAG 2.1/2.2 AA) — AGENT 7 OF 40
LENS: Contrast (gold on ivory/dark), focus states, alt text, ARIA (candle button & calculator sliders), keyboard navigation, reduced-motion.

======================================================================
PART 1: CONFIRMED ISSUES (VISIBLE IN SOURCE)
======================================================================

1. GOLD-ON-IVORY & BUTTON CONTRAST FAILURES (WCAG 1.4.3 Contrast Minimum)
----------------------------------------------------------------------
Note: Gold on dark (#a8852f on #100d09 = 5.59:1, #c9a959 on #100d09 = 8.59:1, and #c9a959 on #171410 = 8.14:1) PASSES WCAG AA. The contrast failures occur on light ivory/cream surfaces and on the guestbook submit button:

a) --gold (#a8852f, relative luminance 0.253) on ivory surfaces fails 4.5:1 for normal text:
- On --paper (#f6f1e6, L=0.882): 3.08:1
- On --paper-2 (#efe7d6, L=0.804): 2.82:1 (fails even 3.0:1 large-text minimum)
- On #fbf8f1 (L=0.940): 3.27:1

Quoted code:
  :root{ ... --paper:#f6f1e6; --paper-2:#efe7d6; --gold:#a8852f; ... }
  a{color:var(--gold)}
  .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
  .card .no{font-family:"Playfair Display",serif;color:var(--gold);font-size:15px;letter-spacing:.24em}
  .entry .nm{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold)}

(Note: .tl-year is 24px font-weight:700 on #f6f1e6, which at 3.08:1 barely clears 3.0:1 large-text, whereas 12px kickers, 15px lesson labels, 18px non-bold guestbook names, and links all fail 4.5:1. On <section class="day">, .sec-head .kicker is on --paper-2 at 2.82:1.)

b) Guestbook submit button white text on --gold fails 4.5:1 in both default and hover states:
Quoted code:
  .guest button{background:var(--gold);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
  .guest button:hover{background:#93762a}

- #ffffff on #a8852f = 3.46:1 (17px weight 600 requires 4.5:1).
- #ffffff on #93762a (:hover) = 4.32:1 (still below 4.5:1).

Exact replacement:
Add a high-contrast bronze-gold text/button token (--gold-ink:#785c18, L=0.117) for light surfaces while keeping --gold-soft (#c9a959) on dark sections:

  :root{
    ...
    --gold:#a8852f; --gold-ink:#785c18; --gold-soft:#c9a959;
  }
  a{color:var(--gold-ink)}
  .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold-ink);font-weight:600}
  .compound .sec-head .kicker,.letters .sec-head .kicker{color:var(--gold-soft)}
  .tl-year{font-family:"Playfair Display",serif;font-size:24px;font-weight:700;color:var(--gold-ink)}
  .card .no{font-family:"Playfair Display",serif;color:var(--gold-ink);font-size:15px;letter-spacing:.24em}
  .entry .nm{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-ink)}
  .guest button{background:var(--gold-ink);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
  .guest button:hover{background:#634b12}

Verified contrast of #785c18:
- on #f6f1e6 (--paper): 5.58:1
- on #efe7d6 (--paper-2): 5.11:1
- on #fbf8f1 (.card / .entry): 5.92:1
- #ffffff on #785c18 (.guest button): 6.28:1
- #c9a959 on #100d09 (dark section kickers): 8.59:1

2. INPUT BORDER NON-TEXT CONTRAST FAILURE (WCAG 1.4.11 Non-text Contrast)
----------------------------------------------------------------------
Quoted code:
  .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line);color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}

--line (#d8cdb4, L=0.616) provides only 1.56:1 contrast against #fffdf8 and 1.40:1 against #f6f1e6 (while #fffdf8 vs #f6f1e6 is 1.11:1), falling below the 3.0:1 boundary contrast required for form controls.

Exact replacement:
  .guest input,.guest textarea{background:#fffdf8;border:1px solid #8c7e62;color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}

Verified contrast of #8c7e62: 3.92:1 against #fffdf8 and 3.53:1 against #f6f1e6.

3. CALCULATOR SLIDERS UNLABELED & SILENT UPDATES (WCAG 1.3.1, 4.1.2, 4.1.3)
----------------------------------------------------------------------
Quoted code:
  <div class="ctl">
    <label>Starting amount <output id="oAmt">$10,000</output></label>
    <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
  </div>
  <div class="ctl">
    <label>Annual return <output id="oRate">10%</output></label>
    <input type="range" id="rRate" min="1" max="20" step="0.5" value="10">
  </div>
  <div class="ctl">
    <label>Years left untouched <output id="oYrs">30 years</output></label>
    <input type="range" id="rYrs" min="1" max="60" step="1" value="30">
  </div>
  <div class="result">
    <div class="big" id="calcOut">$174,494</div>
    <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
  </div>

Defects:
a) None of the <label> elements wrap an <input> or use a for="..." attribute, leaving all three range inputs with NO accessible name.
b) Placing <output> inside <label> would corrupt the accessible name as values change once associated.
c) No aria-valuetext is set, so screen readers announce raw numbers (e.g., "10000", "30") without units ("$10,000", "10%", "30 years").
d) Updating #calcOut and #calcNote is silent to assistive technology (no live region).

Exact replacement (HTML, CSS, JS):
HTML:
  <div class="ctl">
    <div class="ctl-head"><label for="rAmt">Starting amount</label><output id="oAmt" for="rAmt">$10,000</output></div>
    <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000" aria-valuetext="$10,000">
  </div>
  <div class="ctl">
    <div class="ctl-head"><label for="rRate">Annual return</label><output id="oRate" for="rRate">10%</output></div>
    <input type="range" id="rRate" min="1" max="20" step="0.5" value="10" aria-valuetext="10%">
  </div>
  <div class="ctl">
    <div class="ctl-head"><label for="rYrs">Years left untouched</label><output id="oYrs" for="rYrs">30 years</output></div>
    <input type="range" id="rYrs" min="1" max="60" step="1" value="30" aria-valuetext="30 years">
  </div>
  <div class="result" aria-live="polite" aria-atomic="true">
    <div class="big" id="calcOut">$174,494</div>
    <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
  </div>

CSS (replace .calc label and .calc label output):
  .calc .ctl-head{display:flex;justify-content:space-between;font-size:15px;color:#ddd3ba}
  .calc .ctl-head output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft)}

JS inside calc():
  var sAmt=fmt(a),sRate=(+rRate.value)+'%',sYrs=y+(y===1?' year':' years');
  oAmt.textContent=sAmt;rAmt.setAttribute('aria-valuetext',sAmt);
  oRate.textContent=sRate;rRate.setAttribute('aria-valuetext',sRate);
  oYrs.textContent=sYrs;rYrs.setAttribute('aria-valuetext',sYrs);

4. CANDLE BUTTON LACKS ARIA STATE & LIVE ANNOUNCEMENT (WCAG 4.1.2, 4.1.3)
----------------------------------------------------------------------
Quoted code:
  <div class="candle-zone" id="candleZone">
    <div class="flame"></div>
    <div class="candle-stick"></div>
    <button id="candleBtn" type="button">Light a candle in his memory</button>
    <div id="candleMsg"></div>
  </div>

  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });

Defects:
a) #candleBtn conveys toggle state only visually and via text replacement, with no aria-pressed attribute (and clicking again does nothing).
b) #candleMsg has no role="status" or aria-live="polite", so screen readers miss the confirmation message when lighting the candle.

Exact replacement:
HTML:
  <div class="candle-zone" id="candleZone">
    <div class="flame" aria-hidden="true"></div>
    <div class="candle-stick" aria-hidden="true"></div>
    <button id="candleBtn" type="button" aria-pressed="false" aria-describedby="candleMsg">Light a candle in his memory</button>
    <div id="candleMsg" role="status" aria-live="polite"></div>
  </div>

JS:
  function renderCandle(){
    var lit=localStorage.getItem('wb_candle')==='1';
    zone.classList.toggle('lit',lit);
    btn.setAttribute('aria-pressed',String(lit));
    btn.textContent=lit?'Candle lit in his memory':'Light a candle in his memory';
    msg.textContent=lit?'You have lit a candle in his memory. Thank you.':'';
  }
  btn.addEventListener('click',function(){
    var next=localStorage.getItem('wb_candle')==='1'?'0':'1';
    localStorage.setItem('wb_candle',next);
    renderCandle();
  });

5. MISSING FOCUS STATES, SKIP LINK, MAIN LANDMARK, AND STICKY-NAV OBSCURATION (WCAG 2.4.1, 2.4.7, 2.4.11, 1.3.1)
----------------------------------------------------------------------
Defects:
a) No :focus or :focus-visible styles exist anywhere in <style>. On dark sections (#100d09 nav, .hero, .letters, .compound, footer) and ivory sections, default browser focus outlines often lack 3:1 contrast or get clipped.
b) <nav> is position:sticky;top:0;z-index:50, yet target sections (<header id="top">, <section id="life">, #compound, #lessons, #quotes, #letters, #guestbook) lack scroll-margin-top, causing anchor jumps and keyboard focus scroll-into-view to land partly behind the sticky navbar.
c) No "Skip to main content" link before <nav>, and no <main> landmark (nor aria-label on <nav>).

Exact replacement:
CSS:
  .skip-link{position:absolute;left:-9999px;top:0;background:var(--dark);color:#efe8d8;padding:12px 18px;z-index:100;border:2px solid var(--gold-soft)}
  .skip-link:focus{left:12px;top:12px}
  :is(a,button,input,textarea):focus-visible{outline:2px solid var(--gold-ink);outline-offset:3px}
  :is(nav,.hero,.compound,.letters,footer) :is(a,button,input):focus-visible{outline-color:var(--gold-soft)}
  header[id],section[id]{scroll-margin-top:68px}

HTML:
Add right after <body>:
  <a class="skip-link" href="#main">Skip to main content</a>
  <nav aria-label="Primary">...</nav>
  <main id="main" tabindex="-1">
  ... (wrap <header class="hero"> through </section> of #guestbook) ...
  </main>
  <footer>...</footer>

6. ZERO REDUCED-MOTION SUPPORT & OPACITY:0 REVEAL TRAP (WCAG 2.2.2, 2.3.3, 2.4.7)
----------------------------------------------------------------------
Quoted code:
  html{scroll-behavior:smooth}
  .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
  .candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
  .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}

Defects:
a) No @media (prefers-reduced-motion: reduce) rule exists anywhere: smooth scrolling, 22px slide-ins, 1.6s bar growth, and infinite flame flickering all run unconditionally.
b) Because <div class="calc reveal"> defaults to opacity:0 until IntersectionObserver fires, keyboard users tabbing directly to #rAmt before intersection (or visitors with JS blocked/failing) encounter invisible interactive sliders.

Exact replacement:
Remove .reveal from <div class="calc reveal"> -> <div class="calc">, and gate CSS hiding on .js + no-reduced-motion:
CSS:
  .js .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
  .js .reveal.in{opacity:1;transform:none}
  @media(prefers-reduced-motion:reduce){
    html{scroll-behavior:auto}
    .js .reveal{opacity:1;transform:none;transition:none}
    .candle-zone.lit .flame{animation:none}
    .flame,.fill,#candleBtn,.letters a.lcard{transition:none}
  }

JS (at start of IIFE, and add document.documentElement.classList.add('js') in <head> or check reduced motion):
  var reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if('IntersectionObserver' in window && !reduceMotion){ ... }
  else { rev.forEach(function(el){el.classList.add('in')}); }
(And for .fill bars, set target width immediately if reduceMotion is true.)

7. GUESTBOOK INPUTS LACK LABELS & LIVE SUBMISSION FEEDBACK (WCAG 1.3.1, 1.3.5, 3.3.2, 4.1.3)
----------------------------------------------------------------------
Quoted code:
  <form id="guestForm">
    <input id="gName" type="text" maxlength="60" placeholder="Your name" required>
    <textarea id="gText" maxlength="600" placeholder="What you want to say to him…" required></textarea>
    <button type="submit">Sign the guestbook</button>
  </form>
  <div class="entries" id="entries"></div>

Defects:
a) Placeholder text is not a valid accessible label (disappears once typed).
b) #gName lacks autocomplete="name" (WCAG 1.3.5 Identify Input Purpose).
c) Submitting the form updates #entries silently for screen-reader users.

Exact replacement:
HTML:
  <form id="guestForm">
    <div class="field">
      <label for="gName">Your name</label>
      <input id="gName" type="text" maxlength="60" autocomplete="name" placeholder="Your name" required>
    </div>
    <div class="field">
      <label for="gText">Your tribute</label>
      <textarea id="gText" maxlength="600" placeholder="What you want to say to him…" required></textarea>
    </div>
    <button type="submit">Sign the guestbook</button>
    <p id="guestStatus" class="sr-only" role="status" aria-live="polite"></p>
  </form>

CSS:
  .guest .field{display:grid;gap:6px}
  .guest label{font-size:14.5px;font-weight:500;color:var(--ink-soft)}
  .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}

JS inside submit handler (after render()):
  document.getElementById('guestStatus').textContent='Your tribute has been saved to the guestbook.';

8. PORTRAIT ALT TEXT, DECORATIVE EMOJIS/DIVIDERS & EXTERNAL LINK CONTEXT (WCAG 1.1.1, 1.3.1, 3.2.5)
----------------------------------------------------------------------
Quoted code:
  <figure class="portrait">
    <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
    <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
  </figure>

  <div class="item reveal"><div class="ic">📚</div><h3>500 Pages a Day</h3>...
  <div class="item reveal"><div class="ic">🍔</div><h3>The $3.17 Breakfast</h3>...
  <div class="item reveal"><div class="ic">♠️</div><h3>Bridge on Sundays</h3>...
  <div class="item reveal"><div class="ic">🎵</div><h3>The Ukulele</h3>...

  .quote::after{content:"· · ·";display:block;color:var(--gold);margin-top:22px;letter-spacing:.5em}

  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener">...

Defects:
a) The portrait alt text repeats the caption's location/year instead of describing Buffett's visual appearance in the portrait, and omits intrinsic width="798" height="1153" attributes.
b) Decorative emojis in .ic are spoken aloud before headings ("books", "hamburger", "spade suit", "musical note"), and CSS content:"· · ·" can be read aloud by screen readers between quotes.
c) Letter links open in a new tab (target="_blank") and three of four link directly to PDFs without warning screen-reader or keyboard users.

Exact fixes:
- Portrait img:
  <img src="assets/buffett-portrait.jpg" width="798" height="1153" alt="Portrait of Warren Buffett [describe pose, expression, and attire visible in the photo]">
- Emojis: add aria-hidden="true" to all four <div class="ic" aria-hidden="true"> elements.
- Quote dividers: use CSS alt text syntax or a border rule so AT ignores it:
  .quote::after{content:"· · ·" / "";display:block;color:var(--gold);margin-top:22px;letter-spacing:.5em}
  (Or replace with a border-bottom/width rule, which has zero speech output across all browsers.)
- Letters cards: include clear file/new-tab context inside or via sr-only span, e.g.:
  <span class="sr-only"> (PDF, opens in a new tab)</span>
  on the 2023, 2024, and Nov 2025 links, and <span class="sr-only"> (opens in a new tab)</span> on 1977.

9. HEADING HIERARCHY GAPS & REFLOW AT 320PX VIEWPORT (WCAG 1.3.1, 1.4.10)
----------------------------------------------------------------------
Quoted code:
  <section class="farewell"> ... <blockquote>...</blockquote> ... </section>
  ...
  <section class="friend"> ... <h3>Warren &amp; Charlie</h3> ... </section>

  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}

Defects:
a) <section class="friend"> has <h3> headings with no parent <h2>, nesting "Warren & Charlie" and "He Was a Part of Me" under the preceding "A Day in His Life" <h2> in the accessibility tree. <section class="farewell"> has no heading, and the #quotes items use <div class="quote"><div class="en"> instead of <blockquote>.
b) Inside .wrap (padding: 0 24px), a 320px viewport has only 272px of inner width; minmax(300px, 1fr) on .cards forces 28px horizontal overflow (fails WCAG 1.4.10 Reflow).

Exact fixes:
- Add <h2 class="sr-only">Official Farewell Statement</h2> inside <section class="farewell"> and <h2 class="sr-only">Warren Buffett and Charlie Munger</h2> (or a visible .sec-head <h2>) inside <section class="friend">.
- Change <div class="quote reveal"><div class="en">“...”</div></div> to <blockquote class="quote reveal">“...”</blockquote> (updating CSS .quote .en -> .quote).
- Update grid tracks to prevent 320px overflow:
  .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:1px;...}
  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:22px}
  .day .items{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:22px}
  .letters .lgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:18px;...}


======================================================================
PART 2: SUGGESTIONS (ENHANCEMENTS & TASTEFUL ACCESSIBLE EFFECTS)
======================================================================

1. Add a subtle, reduced-motion-safe ambient warm glow behind the candle when lit, and give the candle button a calm radial highlight rather than relying solely on the 16px flame and text change. Gate the flicker animation inside @media (prefers-reduced-motion: no-preference) so static users still see a rich, warm steady lantern glow.

2. Add quick preset buttons to the Compound Interest Calculator (e.g., "Age 11 ($114, 60 yrs)", "Buffett Partnership (30%)", "Berkshire Avg (19.9%)") using standard <button type="button"> elements so keyboard and motor-impaired users who struggle with fine range-slider dragging can jump straight to meaningful historical scenarios with a single click/Enter.

3. Add subtle visual badges ("HTML", "PDF", external-link arrow with aria-hidden="true" plus sr-only text) on the .lcard letter cards so sighted users also know before clicking that 2023/2024/Nov 2025 are PDFs opening in a new tab.

4. Add a "Clear my guestbook entries" or per-entry delete button (with confirmation) for visitor-saved localStorage entries, ensuring accessible button labels like aria-label="Delete tribute from [name]".

5. Add .track{aria-hidden="true"} (or role="img" with descriptive aria-label on each .bar-row) and optionally a short parenthetical note clarifying that the 4% bar width on S&P 500 is a minimum visible sliver rather than linear to 0.64%, aiding cognitive accessibility and numerical clarity.

6. On mobile (<820px), let <nav> wrap cleanly with min-height/padding ensuring >= 44x44 CSS px touch/click targets on links (WCAG 2.5.5 / 2.5.8 Target Size — currently nav links have no vertical padding beyond .wrap's 12px top/bottom, making each link's hit height roughly 19-22px). Adding padding: 8px 4px on nav a gives comfortable ~36-40px targets without altering the sleek navbar look.


======================================================================
SCORE & TOP 3 ACTIONS
======================================================================

SCORE: 5/10

TOP 3 ACTIONS (RANKED):
1. Fix gold-on-ivory and button/input contrast: introduce --gold-ink (#785c18) for light-background text and .guest button (raising contrast from 2.82-3.46:1 to 5.11-6.28:1), keep --gold-soft (#c9a959) on dark section kickers, and darken input borders from #d8cdb4 to #8c7e62 (3.53-3.92:1).
2. Wire up semantic labels and ARIA across interactive widgets: add explicit for/id <label>s, <output> separation, aria-valuetext, and aria-live="polite" on the 3 calculator sliders; add <label>s + autocomplete="name" + live status on the guestbook form; and add aria-pressed + role="status"/aria-live="polite" on the candle button/message.
3. Implement keyboard ergonomics and reduced-motion safety: add high-contrast :focus-visible outlines, a skip link + <main> landmark, scroll-margin-top on anchored sections, min(100%, ...) grid widths to stop 320px overflow, and full @media (prefers-reduced-motion: reduce) handling (removing .reveal from .calc).
