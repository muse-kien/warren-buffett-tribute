#!/usr/bin/env python3
"""40-agent QA/QC + effects + SEO fleet for the Warren Buffett tribute page.
Each agent = one agy call with a distinct lens. Plain-text only (headless agy
auto-denies tool calls and returns nothing otherwise)."""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.expanduser("~/workspace/warren-buffett-tribute/qa")
AGY = os.path.expanduser("~/.local/bin/agy")
SRC = open(os.path.join(BASE, "evidence/index-source.html"), encoding="utf-8").read()
LIVE = ("Live checks (2026-12-02): page HTTP 200 via GitHub Pages (Fastly CDN, "
        "cache max-age=600, HSTS on). Portrait image HTTP 200, 343,612 bytes (798x1153 JPEG). "
        "Page is a single static index.html (32,209 bytes) + assets/buffett-portrait.jpg. "
        "Fonts: Google Fonts (Playfair Display + Be Vietnam Pro). Guestbook + candle persist "
        "in visitor localStorage. No analytics, no sitemap.xml, no robots.txt, no JSON-LD yet.")

MODELS = (["gemini-4-hydrogen-xhigh"] * 20 + ["gemini-4-carbon-medium"] * 2 +
          ["gemini-4-neon-high"] * 8 + ["gemini-4-neon-xhigh"] * 5 +
          ["claude-opus-5-5-high"] * 3 + ["claude-sonnet-5-5-high"] * 2)

LENSES = [
 ("seo-meta", "Audit title tag, meta description, Open Graph and Twitter cards. Propose exact replacement tags, character counts included."),
 ("seo-structured-data", "Design JSON-LD structured data for this memorial page (Person, WebPage, FAQ or Article?). Output the exact JSON-LD block ready to paste."),
 ("seo-headings-semantics", "Audit heading hierarchy (h1/h2/h3), semantic landmarks (header/nav/main/section/footer), and keyword coverage for 'Warren Buffett tribute / memorial / quotes / letters'."),
 ("seo-technical", "Technical SEO for a GitHub Pages single-file site: canonical URL, robots.txt content, sitemap.xml content, hreflang need, indexation, crawlability. Output exact file contents."),
 ("seo-content", "Content SEO: search intent for people looking up Buffett after his death (obituary, quotes, net worth, letters, successor). Which sections/keywords are missing?"),
 ("performance", "Performance audit: render-blocking resources, font loading, image weight (344KB portrait), CSS size, no-JS fallback. Concrete fixes with expected gains."),
 ("accessibility", "WCAG AA audit: contrast of gold on ivory/dark, focus states, alt text, aria on the candle button and calculator sliders, keyboard navigation, reduced-motion."),
 ("mobile-ux", "Mobile experience: hero grid collapse, nav wrapping, timeline on small screens, tap targets, table/chart legibility at 360px wide."),
 ("visual-hierarchy", "Visual hierarchy and editorial design quality vs. the Astryx standard (token-first, 4/8px grid, no AI slop). What looks cheap or off?"),
 ("typography", "Typography review: Playfair Display + Be Vietnam Pro pairing, line lengths, letter-spacing on kickers, numeric styling (tabular-nums), quote styling."),
 ("color-contrast", "Color palette review: ink/ivory/gold memorial palette. Check every text/background pair for AA contrast; propose token-level fixes."),
 ("hero-impact", "Hero section critique: portrait treatment, epitaph choice, candle placement, first-fold emotional impact. How to make it unforgettable in 5 seconds?"),
 ("candle-ux", "The candle-lighting interaction: emotional design, feedback, persistence, shareability. How could this become the page's signature moment?"),
 ("guestbook-ux", "Guestbook UX and trust: localStorage-only limitation, empty state, moderation/spam risks if it were shared, entry presentation, character limits."),
 ("calculator-ux", "Compound calculator: slider ranges, defaults, the Berkshire comparison line, number formatting, mobile usability, educational punch."),
 ("timeline-design", "Timeline design and readability: 14 entries, vertical line, year typography, density, scan-ability. Better patterns?"),
 ("content-accuracy", "Fact-check the page content against your knowledge: dates, figures ($31,500 house, $72B giving, 5,502,284%, $6,088,896, Abel/Howard succession, Dec 1 2026 death). Flag anything wrong or imprecise."),
 ("content-tone", "Memorial tone and etiquette: is anything too commercial, flippant, or salesy for a tribute? Is the farewell section handled with dignity?"),
 ("copy-editing", "English copy edit: grammar, idiom, parallelism, headline punch. List exact line-level rewrites for the weakest sentences."),
 ("navigation-ux", "Sticky nav and page flow: anchor coverage, section order, missing sections, back-to-top, footer completeness."),
 ("credibility", "Credibility and sourcing: are claims sourced well enough? Photo credit correctness, link quality, what a skeptical reader would doubt."),
 ("image-treatment", "Image strategy: one portrait only — is that enough? Sepia treatment, responsive sizes/srcset, WebP conversion, lazy loading, og:image dimensions."),
 ("effects-motion", "Motion design: propose tasteful memorial-appropriate animations (candle flicker, fade-ups, chart grow). What to add, what to NEVER add on a memorial page."),
 ("effects-wow", "You are the 'wow' agent: propose 3 signature effects that would make visitors remember and share this page, while staying dignified. Be specific about implementation in vanilla JS/CSS."),
 ("effects-candle", "Focus only on elevating the candle: particle embers, glow, a wall of candles, sound-free ceremony, anniversary relighting. Detailed spec for the best one."),
 ("effects-chart", "Focus on the compounding chart + calculator: animated counters, draw-on line chart vs bars, year-by-year snowball visualization. Spec the best upgrade."),
 ("dark-sections", "The dark sections (hero, compound, letters): contrast, rhythm against light sections, gold usage, any muddiness or banding risks."),
 ("print-share", "Print stylesheet and sharing: how the page prints (obituary-style keepsake?), share buttons, copy-link, social preview rendering."),
 ("security-privacy", "Security/privacy review of the inline JS: XSS via guestbook (escaping), localStorage handling, external links rel=noopener, third-party fonts privacy."),
 ("js-robustness", "JS robustness: IntersectionObserver fallbacks, localStorage exceptions (private mode), slider edge cases, corrupted JSON in storage, no-JS experience."),
 ("html-quality", "HTML code quality: validity, redundant wrappers, inline styles, meta completeness, favicon, lang attributes."),
 ("css-quality", "CSS quality: token usage, duplication, media-query strategy, specificity, dead rules, maintainability of a single-file stylesheet."),
 ("engagement", "Engagement and shareability: what makes a visitor stay, scroll to the end, light the candle, sign the book, and send the link to a friend?"),
 ("ia-flow", "Information architecture: is the section order the best emotional arc (death -> life -> lessons -> words -> letters -> guestbook)? Propose reordering if not."),
 ("quotes-craft", "The quotes section: selection quality (are these the 7 best?), presentation (carousel vs. stacked?), attribution, any quote misattributed?"),
 ("letters-section", "The letters section: link selection (1977/2023/2024/Nov 2025), descriptions, are the official berkshirehathaway.com URLs the right targets?"),
 ("day-in-life", "The 'A Day in His Life' section: fact quality (500 pages, $3.17 breakfast, bridge 12h/week, ukulele), charm, icon usage (emoji as icons — acceptable?)."),
 ("verdict-design", "Overall design verdict: score the page /10 as a memorial, name its 3 strongest and 3 weakest design decisions, and the single highest-impact visual fix."),
 ("verdict-overall", "Final overall verdict: score /10, the top 5 fixes ranked by impact/effort, and whether this page honors Buffett well enough to be shared publicly."),
 ("future-maintenance", "Long-term stewardship of a memorial: anniversary moments (Aug 30 birthday, Dec 1 passing, Berkshire meeting season), keeping letter links and figures current, link-rot risks, and how the repo should be maintained year after year."),
]

HEADER = """Answer with plain text only. Do NOT call any tools and do NOT run any commands.

You are an independent QA/QC reviewer (agent {n} of 40) reviewing a memorial tribute web page for Warren Buffett (1930-2026), live at https://muse-kien.github.io/warren-buffett-tribute/ — a single static HTML file on GitHub Pages. The owner asked for: thorough QA/QC, tasteful new effects the reviewers themselves like, and SEO optimization.

YOUR LENS: {lens}
FOCUS: {focus}

{live}

Rules: be specific and concrete — quote the exact code/text you criticize and give the exact replacement or fix. Separate CONFIRMED issues (visible in the source) from SUGGESTIONS. End with: SCORE: x/10 for your lens, and your TOP 3 actions ranked.

===== PAGE SOURCE (index.html) =====
{src}
===== END SOURCE =====
"""

def run(i):
    lens, focus = LENSES[i]
    model = MODELS[i]
    out = os.path.join(BASE, "results", f"{i+1:02d}-{lens}.md")
    if os.path.exists(out) and os.path.getsize(out) > 200:
        return (i, lens, model, "cached")
    prompt = HEADER.format(n=i+1, lens=lens, focus=focus, live=LIVE, src=SRC)
    try:
        r = subprocess.run([AGY, "-p", prompt, "--model", model],
                           capture_output=True, text=True, timeout=1200)
        text = (r.stdout or "").strip()
        if len(text) < 100:
            text = f"[EMPTY OUTPUT rc={r.returncode}] stderr: {(r.stderr or '')[:500]}"
    except subprocess.TimeoutExpired:
        text = "[TIMEOUT after 1200s]"
    except Exception as e:
        text = f"[ERROR {e}]"
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# Agent {i+1}/40 — lens: {lens} — model: {model}\n\n{text}\n")
    return (i, lens, model, f"{len(text)} chars")

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(run, range(40)):
            print(res, flush=True)
    print("FLEET DONE", flush=True)
