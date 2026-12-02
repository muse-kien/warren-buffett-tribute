# Agent 29/40 — lens: security-privacy — model: gemini-4-neon-high

SECURITY & PRIVACY REVIEW (Agent 29 of 40 — Lens: security-privacy)

SUMMARY OF WHAT IS ALREADY DONE WELL
- Zero analytics, zero cookies, zero third-party JavaScript, self-hosted portrait image, and HTTPS with HSTS via GitHub Pages.
- Guestbook form input is escaped via esc() (&, <, >, ", ') before insertion into element text bodies, so normal string submissions cannot execute XSS payloads like <img src=x onerror=alert(1)>.
- All four external target="_blank" links to berkshirehathaway.com already include rel="noopener", preventing reverse tabnabbing (window.opener hijacking), and use HTTPS.
- The guestbook openly discloses that entries are stored locally in the visitor's browser.

================================================================
CONFIRMED ISSUES (visible in index.html)
================================================================

1. Uncaught localStorage exceptions break the entire page script in strict privacy browsers
Location: Inline <script>, Candle and Guestbook handlers.

Quoted code:
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
  renderCandle();

And in the guestbook submit handler:
  localStorage.setItem(KEY,JSON.stringify(list.slice(0,100)));

Problem:
- Accessing window.localStorage throws a synchronous SecurityError in browsers with strict cookie/storage blocking (e.g., Firefox "Block all cookies", strict Safari/Brave settings, or sandboxed embeds).
- Because renderCandle() runs near the top of the single IIFE without try/catch, that uncaught exception aborts the rest of the script — breaking the compound bar animations, the compound interest calculator, and the guestbook form.
- setItem() can also throw QuotaExceededError or SecurityError, leaving the UI unresponsive without fallback state.

Exact fix:
Wrap storage access in safe helpers and maintain an in-memory fallback for the candle state:
  function storageGet(k){ try{ return localStorage.getItem(k); } catch(e){ return null; } }
  function storageSet(k,v){ try{ localStorage.setItem(k,v); return true; } catch(e){ return false; } }

  var candleLit = storageGet('wb_candle') === '1';
  function renderCandle(){
    if(candleLit){
      zone.classList.add('lit');
      btn.textContent = 'Your candle is lit';
      msg.textContent = 'You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click', function(){
    candleLit = true;
    storageSet('wb_candle', '1');
    renderCandle();
  });
  renderCandle();

----------------------------------------------------------------

2. Guestbook trusts unvalidated localStorage JSON, uses innerHTML, and crashes on malformed/poisoned data (shared GitHub Pages origin risk)
Location: Inline <script>, Guestbook section.

Quoted code:
  function load(){try{return JSON.parse(localStorage.getItem(KEY))||[]}catch(e){return[]}}
  function esc(s){return s.replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function render(){
    var list=load();
    if(!list.length){entriesEl.innerHTML='<p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p>';return;}
    entriesEl.innerHTML=list.map(function(t){
      return '<div class="entry"><div class="nm">'+esc(t.name)+'</div><div class="tx">'+esc(t.text)+'</div><div class="dt">'+esc(t.date)+'</div></div>';
    }).join('');
  }

Problem:
- All GitHub Pages project sites under https://muse-kien.github.io/* share the exact same browser origin and therefore the same localStorage namespace. Any other repo on muse-kien.github.io can read or overwrite wb_tributes and wb_candle.
- load() does not verify Array.isArray(parsed) or validate each item's fields. If wb_tributes contains "{}" (valid JSON, non-array), list.unshift(...) throws a TypeError on submit. If an entry is null or has a non-string field (e.g., {name: 123} or {}), esc(t.name) throws TypeError: s.replace is not a function and breaks render().
- maxlength="60" / maxlength="600" are only enforced on the HTML inputs, not in JS when loading or saving, allowing oversized entries from storage tampering.
- Using innerHTML with string concatenation is an unnecessary XSS sink if future edits add attributes or links; DOM APIs with textContent eliminate HTML injection by construction.

Exact fix:
Replace load(), esc(), render(), and the submit handler with schema-validated DOM construction (no innerHTML):
  function load(){
    try{
      var raw = JSON.parse(storageGet(KEY));
      if(!Array.isArray(raw)) return [];
      return raw.filter(function(t){
        return t && typeof t === 'object' && typeof t.name === 'string' && typeof t.text === 'string';
      }).slice(0, 100).map(function(t){
        return {
          name: t.name.slice(0, 60),
          text: t.text.slice(0, 600),
          date: typeof t.date === 'string' ? t.date.slice(0, 60) : ''
        };
      });
    } catch(e){ return []; }
  }

  function render(){
    var list = load();
    entriesEl.replaceChildren();
    if(!list.length){
      var p = document.createElement('p');
      p.className = 'empty-note';
      p.textContent = 'The guestbook is still empty — be the first to write a line for him.';
      entriesEl.appendChild(p);
      return;
    }
    var frag = document.createDocumentFragment();
    list.forEach(function(t){
      var entry = document.createElement('div');
      entry.className = 'entry';
      var nm = document.createElement('div');
      nm.className = 'nm';
      nm.textContent = t.name;
      var tx = document.createElement('div');
      tx.className = 'tx';
      tx.textContent = t.text;
      var dt = document.createElement('div');
      dt.className = 'dt';
      dt.textContent = t.date;
      entry.append(nm, tx, dt);
      frag.appendChild(entry);
    });
    entriesEl.appendChild(frag);
  }

  form.addEventListener('submit', function(ev){
    ev.preventDefault();
    var name = document.getElementById('gName').value.trim().slice(0, 60);
    var text = document.getElementById('gText').value.trim().slice(0, 600);
    if(!name || !text) return;
    var list = load();
    list.unshift({ name: name, text: text, date: new Date().toLocaleString('en-US') });
    storageSet(KEY, JSON.stringify(list.slice(0, 100)));
    form.reset();
    render();
  });

----------------------------------------------------------------

3. Third-party Google Fonts requests leak visitor IP, User-Agent, and Referer on every visit (GDPR & supply-chain concern)
Location: <head> lines 12-14.

Quoted code:
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500;1,600&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">

Problem:
- Every page load initiates connections to Google servers (fonts.googleapis.com and fonts.gstatic.com), exposing visitor IP addresses, browser metadata, and page referrer without consent. Under EU GDPR precedent (LG Muenchen I, 2022), dynamic third-party Google Fonts loading without consent is a privacy compliance risk.
- Google Fonts serves UA-dependent dynamic CSS, so Subresource Integrity (SRI) cannot be applied to verify the third-party stylesheet.

Exact fix:
Self-host WOFF2 font files locally under assets/fonts/ (e.g., downloaded via Fontsource or google-webfonts-helper for Playfair Display and Be Vietnam Pro), remove the three <link> tags above, and declare local @font-face rules in <style>:
  @font-face {
    font-family: "Playfair Display";
    src: url("assets/fonts/playfair-display-latin.woff2") format("woff2");
    font-weight: 500 900;
    font-style: normal;
    font-display: swap;
  }
  @font-face {
    font-family: "Playfair Display";
    src: url("assets/fonts/playfair-display-latin-italic.woff2") format("woff2");
    font-weight: 500 600;
    font-style: italic;
    font-display: swap;
  }
  @font-face {
    font-family: "Be Vietnam Pro";
    src: url("assets/fonts/be-vietnam-pro-latin.woff2") format("woff2");
    font-weight: 300 600;
    font-style: normal;
    font-display: swap;
  }
This brings the site to zero third-party network requests.

----------------------------------------------------------------

4. Outbound links lack noreferrer and the page sets no Referrer-Policy
Location: <head> and #letters section.

Quoted code:
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/1977.html" target="_blank" rel="noopener">
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener">
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2024ltr.pdf" target="_blank" rel="noopener">
  <a class="lcard" href="https://www.berkshirehathaway.com/news/nov1025.pdf" target="_blank" rel="noopener">

Problem:
- rel="noopener" protects against reverse tabnabbing, but without noreferrer (or a page-level referrer policy), clicking these links still leaks the Referer header to berkshirehathaway.com (and all subresource requests follow browser defaults).

Exact fix:
1) Add to <head>:
  <meta name="referrer" content="no-referrer">
2) Update all four external <a> tags from rel="noopener" to rel="noopener noreferrer":
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/1977.html" target="_blank" rel="noopener noreferrer">
  (apply identically to the 2023, 2024, and Nov 2025 links).

================================================================
SUGGESTIONS (defense-in-depth & privacy UX improvements)
================================================================

1. Add a strict Content-Security-Policy <meta> tag (after self-hosting fonts)
GitHub Pages does not support custom HTTP security headers, so a <meta> CSP is the strongest browser-enforced defense available here.
- First, remove the one inline style attribute (<section id="life" style="padding-top:20px">) by moving #life{padding-top:20px} into <style>.
- Optionally move the inline <script> into assets/app.js (or keep it inline and pin its SHA-256 hash in script-src).
- With self-hosted fonts and assets/app.js, add to <head>:
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none';">
  (Note: frame-ancestors is ignored inside <meta> CSP, so omit it to avoid console warnings.) This guarantees zero unintended third-party network exfiltration even if a bug is introduced later.

2. Add a "Clear my guestbook / delete entry" control for visitor privacy
Visitors on shared or public devices who write a personal tribute currently have no UI way to remove their stored entries or candle state without opening browser DevTools. Adding a subtle "Delete" button per entry (using localStorage.removeItem(KEY) when empty) gives visitors full control over their local data.

3. Document or isolate GitHub Pages origin sharing if other projects exist on muse-kien.github.io
Because localStorage is shared across all paths on muse-kien.github.io, ensure other repositories published under the same GitHub Pages user domain do not have XSS vulnerabilities and do not reuse the wb_candle or wb_tributes keys (or move the tribute to its own custom domain/subdomain if stronger isolation is desired).

================================================================
SCORE: 7/10

TOP 3 ACTIONS (RANKED)
1. Wrap all localStorage reads/writes in try/catch with in-memory fallback so strict privacy browsers do not crash the entire inline script on startup.
2. Replace guestbook innerHTML + unvalidated JSON.parse() with schema validation and document.createElement / textContent to eliminate DOM-XSS risk and handle corrupted or cross-repo localStorage data safely.
3. Self-host Playfair Display and Be Vietnam Pro WOFF2 fonts (removing Google Fonts requests) and add <meta name="referrer" content="no-referrer">, rel="noopener noreferrer", and a strict <meta> CSP for zero third-party data leakage.
