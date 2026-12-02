# Agent 20/40 — lens: navigation-ux — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: navigation-ux
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html)
Reviewer: 20 of 40

====================================================================
CONFIRMED ISSUES (VISIBLE IN SOURCE)
====================================================================

1. Sticky nav overlaps anchor landing positions (missing scroll-padding-top / scroll-margin-top, inline padding-top:20px on #life, and #top placement)

Quoted code:
  html{scroll-behavior:smooth}
  nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.92);backdrop-filter:blur(8px);border-bottom:1px solid #2c2618}
  <a class="brand" href="#top">Warren Buffett · 1930–2026</a>
  <header class="hero" id="top">
  <section id="life" style="padding-top:20px">

Why this breaks navigation UX:
- There is no scroll-padding-top on html (or scroll-margin-top on anchored elements). Clicking any section link scrolls that element's top border to viewport y=0, behind the sticky <nav> (~51px tall on a single desktop row, and much taller when wrapped on tablet/mobile).
- On <section id="life" style="padding-top:20px">, the inline 20px top padding is smaller than the sticky <nav> height even on desktop. Clicking "Life" (#life) pins the kicker ("1930 — 2026") directly under the translucent sticky bar and crowds the <h2> ("The Timeline of a Life").
- On viewports where <nav> wraps into 2-4 rows, every anchored section (#compound, #lessons, #quotes, #letters, #guestbook) lands with its .sec-head partially or completely hidden behind <nav>.
- Clicking <a class="brand" href="#top"> targets <header class="hero" id="top">, which sits below <nav> at y=0. Returning via #top scrolls <header> to y=0 underneath <nav>, hiding the upper portion of the hero's 84px top padding.

Exact fix:
1) Move id="top" to <body id="top"> and remove id="top" from <header class="hero"> so #top always returns to y=0.
2) Remove style="padding-top:20px" from <section id="life"> (use standard section padding and add a subtle top divider).
3) Add scroll-padding-top and reduced-motion handling in <style>:

  html{scroll-behavior:smooth;scroll-padding-top:68px}
  @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
  .life-divider{border-top:1px solid var(--line)}

Replacement HTML for #life and body/header:
  <body id="top">
  ...
  <header class="hero">
  ...
  <section class="life-divider" id="life">


2. Sticky nav wraps excessively below ~980px and creates oversized sticky bloat + tiny touch targets on mobile

Quoted code:
  nav .wrap{display:flex;gap:26px;align-items:center;justify-content:center;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
  nav a{color:#cfc4a4;text-decoration:none;font-size:13.5px;letter-spacing:.18em;text-transform:uppercase}
  nav .brand{font-family:"Playfair Display",serif;font-size:17px;letter-spacing:.04em;text-transform:none;color:#efe8d8}

Why this breaks navigation UX:
- gap:26px sets BOTH column-gap and row-gap to 26px. With 7 links, 6 horizontal gaps (156px), 48px container padding, uppercase tracking (.18em), and the brand string ("Warren Buffett · 1930–2026"), the single row overflows around ~980px.
- Below ~980px it wraps onto 2 rows (~105px sticky height); on a ~375px phone it wraps across 3-4 rows with 26px vertical gaps between rows, locking ~150-180px of permanent sticky header over the reading viewport and breaking fixed scroll-padding-top calculations.
- nav a has no vertical padding, giving mobile users ~23px tall tap targets wrapped right next to .brand.

Exact fix:
Keep the sticky bar a single compact row (~52-56px) at all widths by adding a responsive menu toggle on <=820px (or a single-line horizontal scroll strip if zero-JS is preferred; the collapsible drawer below keeps scroll-padding-top exact and avoids clipping links off-screen):

CSS replacement:
  nav .wrap{display:flex;gap:10px 22px;align-items:center;justify-content:space-between;padding-top:10px;padding-bottom:10px;flex-wrap:nowrap}
  nav .nav-links{display:flex;gap:22px;align-items:center;flex-wrap:wrap}
  nav a{color:#cfc4a4;text-decoration:none;font-size:13px;letter-spacing:.16em;text-transform:uppercase;padding:6px 2px;white-space:nowrap}
  nav a:hover{color:var(--gold-soft)}
  nav .brand{font-family:"Playfair Display",serif;font-size:17px;letter-spacing:.04em;text-transform:none;color:#efe8d8}
  .nav-toggle{display:none;background:transparent;border:1px solid #3a3425;color:#efe8d8;font:inherit;font-size:13px;letter-spacing:.14em;text-transform:uppercase;padding:8px 14px;border-radius:2px;cursor:pointer}
  @media(max-width:860px){
    nav .wrap{flex-wrap:wrap}
    .nav-toggle{display:inline-flex;align-items:center;min-height:40px}
    nav .nav-links{display:none;width:100%;flex-direction:column;align-items:flex-start;gap:2px;padding:10px 0 6px;border-top:1px solid #2c2618}
    nav .nav-links.open{display:flex}
    nav .nav-links a{width:100%;padding:10px 4px}
  }

HTML replacement:
  <nav aria-label="Primary navigation">
    <div class="wrap">
      <a class="brand" href="#top">Warren Buffett · 1930–2026</a>
      <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" aria-controls="navLinks">Menu</button>
      <div class="nav-links" id="navLinks">
        <a href="#life">Life</a>
        <a href="#compound">Compounding</a>
        <a href="#lessons">Lessons</a>
        <a href="#quotes">In His Words</a>
        <a href="#letters">Letters</a>
        <a href="#guestbook">Guestbook</a>
      </div>
    </div>
  </nav>

JS addition (inside existing IIFE):
  var navToggle=document.getElementById('navToggle'),navLinks=document.getElementById('navLinks');
  if(navToggle&&navLinks){
    navToggle.addEventListener('click',function(){
      var open=navLinks.classList.toggle('open');
      navToggle.setAttribute('aria-expanded',open?'true':'false');
    });
    navLinks.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click',function(){
        navLinks.classList.remove('open');
        navToggle.setAttribute('aria-expanded','false');
      });
    });
  }


3. Missing skip link, <main> landmark, nav aria-label, and :focus-visible styles

Quoted code:
  <body>
  <nav>
  ...
  </nav>
  <header class="hero" id="top">
  ...
  <footer>

Why this breaks navigation UX:
- Keyboard and screen-reader users must tab through all 7 links in <nav> on arrival because there is no skip-to-content link and no <main> landmark wrapping the page sections.
- <nav> lacks aria-label.
- No :focus-visible outline rule exists in <style>, leaving keyboard focus styling unstyled against dark (#100d09) and warm beige (#f6f1e6) backgrounds.

Exact fix:
Add a skip link directly after <body>, wrap content sections in <main id="main">, and add :focus-visible CSS:

CSS addition:
  .skip-link{position:absolute;left:-9999px;top:0;background:var(--gold);color:#100d09;padding:10px 16px;font-weight:600;z-index:100;text-decoration:none}
  .skip-link:focus{left:12px;top:12px}
  a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible{outline:2px solid var(--gold-soft);outline-offset:3px}

HTML structure change:
  <body id="top">
  <a class="skip-link" href="#main">Skip to content</a>
  <nav aria-label="Primary navigation">...</nav>
  <header class="hero">...</header>
  <main id="main">
    <!-- all sections from .farewell through #guestbook -->
  </main>
  <footer id="colophon">...</footer>


4. Incomplete anchor coverage (4 of 10 sections lack IDs) and broken heading hierarchy in .friend

Quoted code:
  <section class="farewell">
  <section>
    <div class="wrap">
      <div class="sec-head reveal">
        <div class="kicker">A Life in Numbers</div>
        <h2>The Legend, Quantified</h2>
  ...
  <section class="day">
  ...
  <section class="friend">
    <div class="wrap">
      <div class="cols">
        <div class="reveal">
          <h3>Warren &amp; Charlie</h3>
  ...
          <h3>“He Was a Part of Me”</h3>

Why this breaks navigation UX:
- Four full content sections (.farewell, the unnamed stats section, .day, and .friend) plus <footer> have no id attribute. Visitors and external links cannot deep-link to the Passing Announcement, A Life in Numbers, A Day in His Life, or Warren & Charlie.
- Clicking "Life" (#life) bypasses both the Announcement and "A Life in Numbers" even though both introduce his life.
- <section class="friend"> is the only content section without a .sec-head or <h2>. Its <h3> headings ("Warren & Charlie" and "“He Was a Part of Me”") fall directly after <h2>A Day in His Life</h2>, breaking document outline semantics for assistive tech and crawlers.

Exact fix:
Assign semantic IDs to every section and restore the <h2> level in .friend:
  <section class="farewell" id="announcement">
  <section class="numbers" id="numbers">
  <section class="life-divider" id="life">
  <section class="compound" id="compound">
  <section id="lessons">
  <section class="day" id="daily-life">
  <section class="friend" id="charlie">
    <div class="wrap">
      <div class="sec-head reveal">
        <div class="kicker">Partners &amp; Friends</div>
        <h2>Warren &amp; Charlie</h2>
        <div class="rule"></div>
      </div>
      <div class="cols">
        <div class="reveal">
          <h3>Sixty Years Side by Side</h3>
          ...
        </div>
        <div class="reveal">
          <h3>“He Was a Part of Me”</h3>
          ...
        </div>
      </div>
    </div>
  </section>


5. Surface/rhythm collision between .friend and #quotes (168px blank beige gap) and unlinked memorial email

Quoted code:
  <section class="friend">...</section>
  <section id="quotes">...</section>
  Memorial messages: rememberingwarren@brka.com.

Why this breaks navigation UX:
- Both .friend and #quotes inherit body background var(--paper) and section padding 84px 0 with no border or tonal transition. Scrolling from "Warren & Charlie" to "In His Own Words" passes through 168px of flat empty beige, visually blurring where one section ends and the next begins. (Earlier sections intentionally alternated --dark, --paper-2, and --paper.)
- rememberingwarren@brka.com is plain text instead of a clickable mailto: link and only appears in .farewell, leaving #guestbook visitors unaware of the official Berkshire memorial channel.

Exact fix:
1) Alternate #quotes onto --paper-2 with hairline borders so every section boundary transitions cleanly (day: paper-2 -> friend: paper -> quotes: paper-2 -> letters: dark -> guest: paper -> footer: dark):

  .quotes{background:var(--paper-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}

  <section class="quotes" id="quotes">

2) Link the memorial email in .farewell (and mirror it in #guestbook and <footer>):

  Memorial messages: <a href="mailto:rememberingwarren@brka.com">rememberingwarren@brka.com</a>.


6. Missing "Back to top" button and footer return link

Quoted code:
  <footer>
    <div class="big">He may be gone, but every lesson on this page is a tree he planted — and we are all sitting in its shade.</div>
    <p class="src">Rest in peace, Warren Edward Buffett · August 30, 1930 – December 1, 2026 · Omaha, Nebraska.<br>
    Sources: Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist, Berkshire Hathaway Annual Reports. Portrait: Aaron Friedman via Wikimedia Commons (CC BY 2.0). A non-commercial tribute, built by an admirer.</p>
  </footer>

Why this breaks navigation UX:
- Across 11 sections + footer, there is no back-to-top link in the footer and no floating scroll-to-top button. Relying solely on the small brand link in the sticky bar is neither obvious as a back-to-top affordance nor convenient at the end of the page.

Exact fix:
Add both a footer "Back to top" link (see Issue 7) and a subtle floating button revealed once the hero scrolls out of view:

CSS addition:
  .back-top{position:fixed;right:22px;bottom:22px;z-index:45;width:44px;height:44px;display:grid;place-items:center;border-radius:50%;background:rgba(16,13,9,.9);color:var(--gold-soft);border:1px solid var(--gold);text-decoration:none;font-size:18px;opacity:0;pointer-events:none;transform:translateY(10px);transition:opacity .25s ease,transform .25s ease}
  .back-top.show{opacity:1;pointer-events:auto;transform:none}
  .back-top:hover{background:var(--gold);color:#14100a}

HTML addition (before </body>):
  <a class="back-top" id="backTop" href="#top" aria-label="Back to top">↑</a>

JS addition:
  var backTop=document.getElementById('backTop'),heroEl=document.querySelector('.hero');
  if(backTop&&heroEl&&'IntersectionObserver' in window){
    var bto=new IntersectionObserver(function(es){
      backTop.classList.toggle('show',!es[0].isIntersecting);
    },{threshold:0});
    bto.observe(heroEl);
  }


7. Incomplete footer and unused "footer a" CSS rule

Quoted code:
  footer{background:var(--dark);color:#a99e83;padding:60px 24px 72px;text-align:center;font-size:14.5px}
  footer .big{font-family:"Playfair Display",serif;font-size:22px;color:#efe8d8;font-style:italic;max-width:760px;margin:0 auto}
  footer .src{max-width:780px;margin:16px auto 0;line-height:1.9}
  footer a{color:var(--gold-soft)}

  <footer>
    <div class="big">He may be gone, but every lesson on this page is a tree he planted — and we are all sitting in its shade.</div>
    <p class="src">Rest in peace, Warren Edward Buffett · August 30, 1930 – December 1, 2026 · Omaha, Nebraska.<br>
    Sources: Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist, Berkshire Hathaway Annual Reports. Portrait: Aaron Friedman via Wikimedia Commons (CC BY 2.0). A non-commercial tribute, built by an admirer.</p>
  </footer>

Why this breaks navigation UX:
- footer a{color:var(--gold-soft)} is dead CSS because <footer> contains zero <a> elements.
- Footer lacks: (a) quick section navigation links and a Back-to-top anchor; (b) linked attribution for the portrait's CC BY 2.0 license and Berkshire Hathaway's archive; (c) clickable official condolence contact (rememberingwarren@brka.com); and (d) clarity that guestbook/candle entries stay strictly in browser localStorage plus an explicit non-affiliation disclaimer.

Exact fix:
CSS addition:
  footer .f-nav{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 22px;margin:28px auto 0;max-width:780px}
  footer .f-nav a{text-decoration:none;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
  footer .f-nav a:hover{text-decoration:underline}
  footer .f-top{margin-top:24px;display:inline-block;padding:8px 18px;border:1px solid #3a3425;border-radius:2px;text-decoration:none;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
  footer .f-top:hover{border-color:var(--gold)}

HTML replacement:
  <footer id="colophon">
    <div class="big">He may be gone, but every lesson on this page is a tree he planted — and we are all sitting in its shade.</div>
    <nav class="f-nav" aria-label="Footer navigation">
      <a href="#announcement">Announcement</a>
      <a href="#numbers">Numbers</a>
      <a href="#life">Timeline</a>
      <a href="#compound">Compounding</a>
      <a href="#lessons">Lessons</a>
      <a href="#charlie">Warren &amp; Charlie</a>
      <a href="#quotes">Quotes</a>
      <a href="#letters">Letters</a>
      <a href="#guestbook">Guestbook</a>
    </nav>
    <a class="f-top" href="#top">↑ Back to top</a>
    <p class="src">Rest in peace, Warren Edward Buffett · August 30, 1930 – December 1, 2026 · Omaha, Nebraska.<br>
    Official Berkshire Hathaway memorial messages: <a href="mailto:rememberingwarren@brka.com">rememberingwarren@brka.com</a> · <a href="https://www.berkshirehathaway.com/letters/letters.html" target="_blank" rel="noopener">Shareholder Letters Archive</a>.<br>
    Sources: Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist, Berkshire Hathaway Annual Reports. Portrait: Aaron Friedman via Wikimedia Commons (<a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>).<br>
    An independent, non-commercial tribute — not affiliated with Berkshire Hathaway Inc. Candles and guestbook notes are stored locally in your browser only.</p>
  </footer>


8. Hero-to-page-flow and Guestbook-to-candle disconnect

Quoted code:
  Hero:
  <div class="candle-zone" id="candleZone">
    <div class="flame"></div>
    <div class="candle-stick"></div>
    <button id="candleBtn" type="button">Light a candle in his memory</button>
    <div id="candleMsg"></div>
  </div>

  Guestbook:
  <p>Your words are saved in this browser, so every time you return, your candle and your message to him are still here.</p>

Why this breaks navigation UX:
- Above the fold, the hero offers only #candleBtn and no direct path forward into the life story or down to the guestbook.
- Conversely, a visitor arriving at #guestbook via the sticky nav sees copy referencing "your candle", with no indicator of whether they lit it and no link back to light it.

Exact fix:
Add subtle hero jump links inside .candle-zone, and a candle-status cross-link inside #guestbook:

Hero addition (inside .candle-zone, after #candleMsg):
  <p class="hero-jumps"><a href="#life">Explore his life</a> · <a href="#guestbook">Leave a tribute</a></p>

CSS addition:
  .hero-jumps{margin-top:14px;font-size:13.5px;letter-spacing:.12em;text-transform:uppercase;color:#8d8268}
  .hero-jumps a{color:#cbbd97;text-decoration:none;border-bottom:1px solid #4a3f24;padding-bottom:2px}
  .hero-jumps a:hover{color:var(--gold-soft);border-color:var(--gold-soft)}

Guestbook copy addition (below the existing <p>):
  <p class="empty-note" id="guestCandleNote"></p>

JS inside renderCandle():
  var gcn=document.getElementById('guestCandleNote');
  if(gcn){
    gcn.innerHTML=localStorage.getItem('wb_candle')==='1'
      ?'Your memorial candle is currently lit at the <a href="#top">top of the page</a>.'
      :'Haven’t lit a candle yet? <a href="#top">Light one in his memory</a>.';
  }


====================================================================
SUGGESTIONS (ENHANCEMENTS, MISSING SECTIONS, EFFECTS & SEO)
====================================================================

A. Section Order Refactoring (Smooth Narrative Flow)
Current order interrupts his biography right after his death ("Dec 1, 2026: A Peaceful Goodbye") with an interactive range-slider calculator, and wedges two human-interest sections (#day and #charlie) between "Six Lessons" and "Quotes".
Suggested flow grouping (1) Life & Character, (2) Mind & Legacy, (3) Tribute Participation:
  1. Hero (#top)
  2. Statement / Passing (#announcement)
  3. A Life in Numbers (#numbers)
  4. Timeline of a Life (#life)
  5. A Day in His Life (#daily-life)
  6. Warren & Charlie (#charlie)
  7. Compounding & Interactive Calculator (#compound)
  8. Six Lessons for a Lifetime (#lessons)
  9. Philanthropy & The Giving Pledge (#philanthropy) [new]
  10. In His Own Words (#quotes)
  11. Read His Letters (#letters)
  12. Memorial Guestbook (#guestbook)
  13. Footer (#colophon)


B. Missing Sections Worth Adding
1. Philanthropy & The Giving Pledge (#philanthropy):
   Your stats highlight "$72B+ given to charity" and ">99% pledged", and the 2006/2010 timeline milestones + Nov 2025 farewell letter center on giving away his fortune — yet there is no dedicated section covering the Giving Pledge, the Gates Foundation pledge, and his children's foundations (Susan Thompson Buffett Foundation, Sherwood Foundation, Howard G. Buffett Foundation, NoVo Foundation). Adding a 3-card or 2-column #philanthropy section closes the biggest content gap.
2. Family & Succession / Next Chapter (expand #charlie or add #legacy):
   Beyond Charlie Munger and brief mentions of Greg Abel and Howard Buffett, adding a brief tribute to Susie Thompson Buffett, Astrid Menks, and his three children gives biographical completeness to a memorial page.
3. Full Shareholder Letters & Annual Meeting Archive card in #letters:
   Add a 5th card in .lgrid pointing to https://www.berkshirehathaway.com/letters/letters.html ("1977–2025: Browse the complete shareholder letter archive") and https://www.berkshirehathaway.com/reports.html so readers are not dead-ended after 4 letters.


C. Tasteful Navigation-UX Effects Reviewers Love
1. Sticky Nav Scroll-Spy + Hairline Reading Progress Bar:
   Add a 2px gold reading-progress line along the bottom border of <nav> and highlight whichever section is currently in view (aria-current="location" + color:#efe8d8 + thin gold underline). On a 12-section tribute page, orientation in the sticky bar feels effortless and editorial:

   CSS:
     nav{overflow:visible}
     .nav-progress{position:absolute;left:0;bottom:0;height:2px;width:0;background:var(--gold-soft);transition:width .1s linear}
     nav .nav-links a.active{color:#efe8d8;box-shadow:inset 0 -1px 0 var(--gold-soft)}

   JS:
     var prog=document.getElementById('navProgress');
     if(prog){
       window.addEventListener('scroll',function(){
         var h=document.documentElement.scrollHeight-window.innerHeight;
         prog.style.width=(h>0?Math.min(100,(window.scrollY/h)*100):0)+'%';
       },{passive:true});
     }
     var spyLinks=document.querySelectorAll('nav .nav-links a[href^="#"]');
     var spyTargets=Array.prototype.map.call(spyLinks,function(a){return document.querySelector(a.getAttribute('href'))}).filter(Boolean);
     if(spyTargets.length&&'IntersectionObserver' in window){
       var sio=new IntersectionObserver(function(es){
         es.forEach(function(e){
           if(e.isIntersecting){
             var id='#'+e.target.id;
             spyLinks.forEach(function(a){
               var hit=a.getAttribute('href')===id;
               a.classList.toggle('active',hit);
               if(hit)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');
             });
           }
         });
       },{rootMargin:'-35% 0px -55% 0px'});
       spyTargets.forEach(function(s){sio.observe(s)});
     }

2. Discreet Right-Edge Chapter Rail (desktop >= 1240px):
   Keep the top <nav> clean (6-7 links), while surfacing all sections — including #announcement, #numbers, #daily-life, and #charlie — as tiny gold dots along the right margin with hover labels so long-form readers can jump to any beat of his life without crowding the sticky header.
3. Decade Jump-Pills + Scroll-Lit Timeline Spine on #life:
   With 14 milestones spanning 1930-2026, adding small jump pills (1930s | 1950s | 1965-88 | 2006-2026) at the top of .timeline and animating a vertical gold overlay line down .timeline as the reader scrolls turns the longest section into an interactive chapter.
4. Shareable Quote Anchors (#quote-1 .. #quote-7):
   Add IDs and a quiet "Copy quote" button on hover/focus in #quotes so readers can copy a favorite quote or deep-link directly to it.


D. SEO & Structural Navigation Tie-Ins
1. Fix relative og:image and add canonical + OpenGraph/Twitter tags:
   Currently <meta property="og:image" content="assets/buffett-portrait.jpg"> is relative; many social crawlers require an absolute URL. Replace with:
     <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
     <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
     <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
     <meta property="og:image:width" content="798">
     <meta property="og:image:height" content="1153">
     <meta name="twitter:card" content="summary_large_image">
2. Add JSON-LD (Person + WebPage with hasPart section anchors) once all section IDs are added, plus sitemap.xml and robots.txt at the site root so search engines index the memorial cleanly and can surface section jump links.


====================================================================
SCORE: 6/10 (navigation-ux)
====================================================================

TOP 3 ACTIONS (RANKED)
1. Fix sticky-nav anchor collisions and mobile nav bloat: add scroll-padding-top:68px on html, move id="top" to <body>, remove style="padding-top:20px" on #life, and convert mobile <nav> into a collapsible drawer (or single-row compact bar) so anchored headings are never hidden behind the header.
2. Complete section IDs, document outline, and visual rhythm: add IDs to #announcement, #numbers, #daily-life, and #charlie; add an <h2> .sec-head inside .friend; move #quotes onto --paper-2 to eliminate the 168px blank beige gap; and add <main>, skip-link, and :focus-visible styles.
3. Add Back-to-Top navigation and complete the footer: add a scroll-triggered floating ↑ button and a structured footer containing section links, ↑ Back to top, linked CC BY 2.0 / Berkshire archive attributions, a clickable rememberingwarren@brka.com link, and a clear browser-localStorage + non-affiliation note (activating the currently unused footer a CSS rule).
