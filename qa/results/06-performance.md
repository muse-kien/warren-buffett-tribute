# Agent 6/40 — lens: performance — model: gemini-4-hydrogen-xhigh

PERFORMANCE AUDIT — WARREN BUFFETT MEMORIAL TRIBUTE (AGENT 6 OF 40)
Lens: Performance (render-blocking resources, font loading, image weight, CSS size, no-JS fallback)

BASELINE OBSERVATIONS (FROM SOURCE & LIVE CHECKS)
- Zero third-party JS libraries, frameworks, or analytics scripts; total markup + inline CSS + inline JS is 32,209 bytes in a single index.html (~6.8 KB inline CSS, ~2.5 KB inline JS).
- Total self-hosted transfer weight is 375,821 bytes (index.html 32,209 bytes + assets/buffett-portrait.jpg 343,612 bytes), served over Fastly CDN with HSTS enabled and max-age=600.
- Inline CSS avoids a same-origin render-blocking stylesheet request, and preconnect hints for Google Fonts are already present.

======================================================================
CONFIRMED ISSUES
======================================================================

1. Oversized, Un-sized Hero Portrait JPEG (91.4% of Self-Hosted Weight; LCP & CLS Risk)
- Observed in live checks & source:
  assets/buffett-portrait.jpg is 343,612 bytes (798x1153 JPEG), accounting for 91.4% of total self-hosted bytes.
  Exact HTML:
    <figure class="portrait">
      <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
      <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
    </figure>
  Exact CSS:
    .portrait{width:300px;max-width:78vw}
    .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
- Problems:
  a) The 798x1153 source is much larger than its 300px rendered width (298px content box after 1px border; max 600px needed even at 2x Retina) and ships as a heavy 343,612-byte JPEG instead of responsive AVIF/WebP + optimized JPEG.
  b) Missing width and height attributes on <img> mean the browser allocates 0px height until the JPEG header arrives and decodes, risking Cumulative Layout Shift (CLS) on the hero grid and mobile stacked layout.
  c) No fetchpriority="high" or <link rel="preload"> in <head>, so the LCP image is not discovered until HTML parsing passes the blocking font CSS and reaches <header class="hero">.
- Exact replacement:
  In <head> (above the font links):
    <link rel="preload" as="image" href="assets/buffett-portrait-600.webp" imagesrcset="assets/buffett-portrait-300.webp 300w, assets/buffett-portrait-600.webp 600w" imagesizes="(max-width: 820px) 78vw, 300px" fetchpriority="high">
  In <figure class="portrait"> (keep an optimized assets/buffett-portrait.jpg as fallback and for og:image):
    <picture>
      <source type="image/avif" srcset="assets/buffett-portrait-300.avif 300w, assets/buffett-portrait-600.avif 600w" sizes="(max-width: 820px) 78vw, 300px">
      <source type="image/webp" srcset="assets/buffett-portrait-300.webp 300w, assets/buffett-portrait-600.webp 600w" sizes="(max-width: 820px) 78vw, 300px">
      <img src="assets/buffett-portrait.jpg" srcset="assets/buffett-portrait-300.jpg 300w, assets/buffett-portrait-600.jpg 600w" sizes="(max-width: 820px) 78vw, 300px" width="798" height="1153" alt="Warren Buffett in Omaha, 2010" decoding="async" fetchpriority="high">
    </picture>
  And in CSS add:
    .portrait img{width:100%;height:auto;...}
- Expected gain:
  Resizing to 300w/600w and encoding as AVIF/WebP (with progressive MozJPEG fallback at ~q78) typically reduces a 344 KB portrait to ~25-55 KB (saving ~285-315 KB, an ~83-92% image reduction and ~76-84% total page-weight reduction), eliminates hero image CLS, and starts the LCP download immediately.

2. Render-Blocking External Google Fonts Stylesheet + Unused Font Weights
- Exact source:
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500;1,600&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">
- Problems:
  a) Putting a standard rel="stylesheet" link in <head> before <style> blocks First Paint / FCP until the external network request to fonts.googleapis.com completes (and stalls rendering on networks where Google Fonts is slow or filtered).
  b) Unused weights/styles are requested:
     - Playfair Display requests 1,600 (italic 600), which is never matched by any CSS rule (italic Playfair elements inherit body's font-weight:300, matching 1,500; font-weight:600 is only used on .sec-head .kicker and .guest button, both sans-serif).
     - Be Vietnam Pro requests 4 weights (300;400;500;600), yet weight 400 is never used anywhere (body is font-weight:300; inputs/buttons use font:inherit; .hero .kicker is 500; .sec-head .kicker and .guest button are 600).
- Exact replacement:
  Drop 1,600 from Playfair Display, drop unused 400 (or better, standardize body to 400 and kickers/buttons to 600 so Be Vietnam Pro only needs 400;600), and load the Google Fonts stylesheet non-blocking with a <noscript> fallback:
    <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500&family=Be+Vietnam+Pro:wght@400;600&display=swap" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500&family=Be+Vietnam+Pro:wght@400;600&display=swap" rel="stylesheet"></noscript>
  And update body / .hero .kicker in <style>:
    body{background:var(--paper);color:var(--ink);font-family:"Be Vietnam Pro",system-ui,sans-serif;font-weight:400;line-height:1.75;font-size:17px}
    .hero .kicker{letter-spacing:.42em;text-transform:uppercase;font-size:12px;color:var(--gold-soft);font-weight:600}
- Expected gain:
  Removes the external CSS round-trip from the critical rendering path (improving FCP and LCP immediately using inline CSS + Georgia/system-ui fallback, then swapping cleanly via display=swap), and cuts font weight variants from 9 down to 6 (removing 3 font variant declarations/WOFF2 downloads).

3. Broken No-JS Fallback: 44 Content Blocks Permanently Invisible (opacity: 0) & Compound Bars Stuck at 0%
- Exact source:
  CSS:
    .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
    .reveal.in{opacity:1;transform:none}
    ...
    .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
  JS (at bottom of <body>):
    var rev=document.querySelectorAll('.reveal');
    if('IntersectionObserver' in window){ ... } else { rev.forEach(function(el){el.classList.add('in')}); }
    ...
    var fills=document.querySelectorAll('.fill');
    if('IntersectionObserver' in window){ ... } else { fills.forEach(function(f){f.style.width=f.dataset.w+'%'}); }
- Problem:
  When JavaScript is disabled, blocked, or fails to execute, the inline script never runs and there is no <noscript> fallback. All 44 .reveal elements across the page (the farewell statement, all 6 stats, all 14 timeline entries, the compound calculator, all 6 investing lessons, all 4 "Day in His Life" items, both Charlie Munger columns, all 7 quotes, and the section headers for Letters and Guestbook) remain permanently invisible at opacity:0. Both .fill bars inside #compound remain at width:0, and #entries is completely empty.
- Exact replacement:
  a) Add a 52-byte progressive-enhancement hook in <head> before <style> (paired with <noscript> safety):
     <script>document.documentElement.classList.add('js');</script>
  b) Scope hiding ONLY to .js in <style>, and default .fill to its target width (using CSS custom property --w or inline width):
     .js .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
     .js .reveal.in{opacity:1;transform:none}
     .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:var(--w,100%);transform-origin:left center;transition:transform 1.6s cubic-bezier(.2,.8,.2,1)}
     .js .fill:not(.in){transform:scaleX(0)}
     .js-only{display:none}
     .js .js-only{display:block}
  c) On the two bars in HTML:
     <div class="track"><div class="fill" style="--w:100%"></div></div>
     <div class="track"><div class="fill sp" style="--w:4%"></div></div>
  d) Add a small <noscript> message in #guestbook / #candleZone (and hide #candleBtn / .calc / #guestForm when .js is absent, or show a clear static note via <noscript>). For #entries default HTML:
     <div class="entries" id="entries"><p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p></div>
  e) In JS for .fill IntersectionObserver, add class 'in' instead of mutating style.width:
     if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}
- Expected gain:
  100% of core editorial content (all 44 sections/items and the 100% vs 4% compound comparison bars) becomes immediately readable without JS, and eliminates a pointless DOM write into #entries for first-time visitors when localStorage is empty.

4. Non-Composited Bar Width Animation & Scroll-Blocking Compositor Effects
- Exact source:
    .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
    nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.92);backdrop-filter:blur(8px);border-bottom:1px solid #2c2618}
    .flame{...transition:all .8s ease}
    #candleBtn{...transition:all .25s}
    html{scroll-behavior:smooth}
- Problems:
  a) Transitioning width on .fill forces browser layout (reflow) on every animation frame for 1.6 seconds.
  b) backdrop-filter:blur(8px) on a sticky nav whose background is already 92% opaque rgba(16,13,9,.92) adds per-frame GPU backdrop compositing over the whole page scroll for virtually imperceptible visual benefit.
  c) transition:all watches every CSS property instead of just the animated properties; there is also no @media (prefers-reduced-motion: reduce) guard for .reveal, .fill, smooth scroll, or the infinite @keyframes flick animation.
- Exact replacement:
  - Use transform:scaleX(...) on .fill (as shown in Issue #3).
  - Replace nav background/backdrop-filter with:
    nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.97);border-bottom:1px solid #2c2618}
  - Narrow transition:all:
    .flame{...transition:opacity .8s ease,transform .8s ease}
    #candleBtn{...transition:background-color .25s,color .25s}
  - Add reduced-motion override in <style>:
    @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.js .reveal,.js .fill,.flame,#candleBtn{transition:none;transform:none;opacity:1}.candle-zone.lit .flame{animation:none}}
- Expected gain:
  Zero main-thread layout frames during compound bar animation, smoother 60/120fps scrolling on mobile GPUs without sticky backdrop-blur compositing, and reduced CPU/GPU wakeups for reduced-motion users.

5. Uncached Intl.NumberFormat Allocation on Slider Input & Initial DOM Rewrite
- Exact source:
  HTML:
    <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
  JS:
    function fmt(n){return '$'+Math.round(n).toLocaleString('en-US')}
    function calc(){
      var a=+rAmt.value,r=+rRate.value/100,y=+rYrs.value;
      oAmt.textContent=fmt(a); oRate.textContent=(+rRate.value)+'%'; oYrs.textContent=y+(y===1?' year':' years');
      cOut.textContent=fmt(a*Math.pow(1+r,y));
      cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";
    }
    [rAmt,rRate,rYrs].forEach(function(el){el.addEventListener('input',calc)});
    calc();
- Problems:
  a) Calling Math.round(n).toLocaleString('en-US') three times per input event allocates/resolves locale formatting repeatedly during rapid slider drags.
  b) Running calc() unconditionally on initial page load overwrites #calcNote (changing both the formatted value from $2,375,704 to Math.round(10000 * 1.199^30) and appending " — the gap is not the rate. It's the decades."), causing an unnecessary synchronous text mutation right at startup.
- Exact replacement:
  Make the initial HTML #calcNote match the exact default output of calc() (using 10000 * 1.199^30 = $2,315,738, or matching 1.1995 if intended), avoid calling calc() on startup, and hoist a single Intl.NumberFormat instance:
    var nf=new Intl.NumberFormat('en-US');
    function fmt(n){return '$'+nf.format(Math.round(n));}
  (And skip calling calc() at startup once initial HTML matches default input values.)
- Expected gain:
  Faster input-event handling (lower INP during slider dragging) and zero unnecessary startup DOM mutation in #calcNote.

6. Minor CSS Bloat / Unused Tokens & IntersectionObserver Threshold Edge Case
- Exact source:
    :root{
      --ink:#17130c; --ink-soft:#3d362a; --paper:#f6f1e6; --paper-2:#efe7d6;
      --gold:#a8852f; --gold-soft:#c9a959; --line:#d8cdb4; --dark:#100d09; --dark-2:#1a1610;
      --muted:#6f6450;
    }
    .portrait img{...outline-offset:0;...}
    var rio=new IntersectionObserver(...,{threshold:.12});
- Problems:
  --dark-2 is defined in :root and never used; outline-offset:0 is already the default. More importantly, threshold:.12 on tall .reveal blocks (such as the 6-card .stats grid on narrow mobile viewports) risks never firing on short screens if height exceeds ~8x viewport height.
- Exact replacement:
  Remove unused --dark-2 and default outline-offset:0; change {threshold:.12} to {threshold:0.01,rootMargin:'0px 0px -32px 0px'} and merge both IntersectionObservers or keep threshold minimal so tall blocks always reveal.
- Expected gain:
  Slightly leaner CSS (~30 bytes) and eliminates any stuck-invisible .reveal blocks on short landscape viewports.

======================================================================
SUGGESTIONS (ENHANCEMENTS & PERFORMANCE-AWARE POLISH)
======================================================================

1. Self-Host Subsetted WOFF2 Fonts to Eliminate External Origins Entirely
- Suggestion:
  Download Latin-only WOFF2 subsets of Playfair Display (500, 700, 900, 500-italic) and Be Vietnam Pro (400, 600) into assets/fonts/, inline the @font-face rules with font-display: swap (or optional), and remove all three <link> tags to fonts.googleapis.com / fonts.gstatic.com.
- Expected gain:
  Removes 2 external DNS/TCP/TLS connections and eliminates Google Fonts' stylesheet hop completely, making the entire site first-party and self-contained on Fastly CDN.

2. Add content-visibility: auto to Below-the-Fold Sections
- Suggestion:
  Add to <style>:
    #life,#compound,#lessons,.day,.friend,#quotes,#letters,#guestbook,footer{content-visibility:auto;contain-intrinsic-size:auto 650px}
- Expected gain:
  Allows browsers to defer layout and paint for off-screen sections during initial page load while keeping anchor links functional (a small win on low-end mobile CPUs, given the modest ~200-node DOM).

3. Wrap localStorage Writes in try/catch (Storage Resilience)
- Exact source:
    btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
    ...
    localStorage.setItem(KEY,JSON.stringify(list.slice(0,100)));
- Suggestion:
  load() already uses try/catch, whereas localStorage.setItem in the candle and guestbook handlers does not. Wrap both setItem calls in try/catch so restricted storage modes do not throw uncaught exceptions on click/submit.

4. Mitigate GitHub Pages max-age=600 Cache Limit for Static Assets
- Observed in live checks:
  Fastly CDN returns cache max-age=600 (10 minutes), which is GitHub Pages' platform ceiling and causes repeat visitors after 10 minutes to revalidate the portrait image.
- Suggestion:
  If you keep hosting directly on GitHub Pages, shrinking the portrait from 344 KB to ~30-50 KB via Issue #1 makes 10-minute revalidation trivial. If you later put Cloudflare in front of the domain, add a Cache Rule for /assets/* with a 1-year immutable TTL and content-hashed filenames (e.g., buffett-portrait.v1.webp).

5. Performance-Friendly Tasteful Effect & Print Optimization (Owner Request)
- Suggestion A (0-JS CSS ambient glow & scroll progress hairline):
  Add a 2px top reading progress bar driven by pure CSS Scroll-Driven Animations (animation-timeline: scroll()) with compositor-only transform: scaleX(0->1) (zero JS listeners, zero layout work, gracefully ignored where unsupported), plus a subtle static radial-gradient warm candlelight halo on .hero when .candle-zone.lit is active (using :has(.candle-zone.lit) where supported, at zero extra runtime cost).
- Suggestion B (@media print stylesheet):
  Add a ~250-byte @media print rule switching .hero, .compound, .letters, and footer to high-contrast ink-on-white and hiding nav, #candleZone, .calc, and #guestForm so visitors printing his lessons or quotes get clean paper output without rendering dark ink blocks.

6. SEO & Core Web Vitals Alignment (Owner Request)
- Suggestion:
  - Keep assets/buffett-portrait.jpg (recompressed to ~45-60 KB) as an absolute URL in <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg"> so social crawlers that do not support WebP/AVIF still fetch a lightweight JPEG.
  - Adding static sitemap.xml, robots.txt, and inline <script type="application/ld+json"> Person/Memorial metadata introduces zero render-blocking cost and pairs with the LCP/CLS fixes above to improve Core Web Vitals signals.

======================================================================
SCORE: 6/10
======================================================================
Rationale: Strong zero-framework single-file baseline (32,209-byte index.html, tiny inline CSS/JS, no trackers), penalized mainly by a 343,612-byte un-sized hero LCP image (91.4% of self-hosted bytes), render-blocking Google Fonts CSS with unused weights, and 44 .reveal elements + 2 compound bars becoming invisible when JavaScript is unavailable.

TOP 3 ACTIONS (RANKED)
1. Optimize and properly size assets/buffett-portrait.jpg: generate 300w/600w AVIF + WebP + optimized JPEG inside <picture>, add width="798" height="1153", and preload/prioritize with fetchpriority="high" (cuts image payload by ~83-92% / ~285-315 KB, cuts total page weight by ~76-84%, speeds up LCP, and prevents CLS).
2. Unblock rendering and trim Google Fonts: load the Google Fonts stylesheet asynchronously (or self-host Latin WOFF2 subsets), drop unused Playfair Display italic 600, and consolidate Be Vietnam Pro from 4 weights to 2 (removes external CSS from the critical path for faster FCP/LCP and eliminates 3 unnecessary font variant declarations).
3. Fix the no-JS fallback and compositor animations: gate .reveal{opacity:0} and .fill{transform:scaleX(0)} behind a <head> .js class with <noscript> + prefers-reduced-motion support, and animate .fill via transform:scaleX() instead of width (restores 100% content visibility without JS and eliminates layout thrashing during bar animations).
