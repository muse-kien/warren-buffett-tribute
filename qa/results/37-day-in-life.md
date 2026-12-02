# Agent 37/40 — lens: day-in-life — model: claude-opus-5-5-high

# QA/QC review: "A Day in His Life" (agent 37/40, day-in-life lens)

All four topics in this section are real and well chosen, and the section is the warmest part of the page. But it carries several fact slips that are typical of internet lore, an inconsistent heading, an icon that doesn't match its story, and emoji that clash with the page's restrained sepia-and-gold design. On a memorial page, getting small facts wrong costs more trust than it would elsewhere.

I couldn't open any sources for this review (no tools were allowed). Facts marked "verify" come from memory and need checking before you publish.

---

## CONFIRMED issues (visible in the source)

**C1. The 500-pages quote is misworded.**
- Current: `“Read 500 pages like this every day. That's how knowledge builds up, like compound interest.”`
- The widely cited wording, from his talk to Columbia students, holding up a stack of papers: `“Read 500 pages like this every day. That's how knowledge works. It builds up, like compound interest.”`
- Fix: use the second wording exactly.

**C2. The heading presents advice as a daily habit, and Lesson VI overstates it.**
- "500 Pages a Day" was advice he gave students. His own account of his routine was roughly 5–6 hours of reading a day.
- Lesson VI then claims: `He read some 500 pages a day to the end of his life`. Nothing documents that.
- Fix for the heading: `<h3>500 Pages a Day</h3>` → `<h3>Five or Six Hours of Reading</h3>`
- Fix for Lesson VI: `He read some 500 pages a day to the end of his life` → `He spent most of his working day reading, well into his nineties`

**C3. "80% of his working day" is stated as plain fact.**
- The figure is widely repeated but rarely sourced.
- Current: `He spent roughly 80% of his working day reading`
- Fix: `By his own estimate, he spent about 80% of his working day reading and thinking`

**C4. The "over 50 years … Cherry Coke" claim is impossible.**
- Current: `a ritual he kept for over 50 years, washed down with Cherry Coke.`
- Cherry Coke launched in 1985, and Buffett switched to it around then. Fifty years of Cherry Coke can't fit into a life ending in 2026.
- Nothing documents a 50-year McDonald's habit. The detail comes from HBO's *Becoming Warren Buffett* (2017).
- Fix: delete "for over 50 years" and the Cherry Coke clause (see the rewrite under C5).

**C5. The breakfast card is vague and drops its best detail.**
- The charm of this story is the three prices: per the 2017 HBO documentary, $2.61 (two sausage patties) on a down-market day, $2.95 (sausage, egg & cheese McMuffin), and $3.17 (bacon, egg & cheese biscuit) when he felt prosperous. His wife Astrid left exact change in a cup in the car.
- Current: `Most mornings: a McDonald's breakfast bought with exact change, priced by how prosperous he felt that day…`
- Replacement: `On his five-minute drive to the office he stopped at McDonald's, paying with exact change his wife Astrid left in a cup in the car. The market set the menu: $2.61 for two sausage patties on a down day, $3.17 for a bacon, egg and cheese biscuit when he felt prosperous. (As he told HBO's “Becoming Warren Buffett,” 2017.)`

**C6. The breakfast icon is a burger.**
- `<div class="ic">🍔</div>` — he didn't eat burgers at breakfast.
- If you keep emoji, use 🥓 or ☕. Better, see C9.

**C7. The bridge heading contradicts its own text.**
- `<h3>Bridge on Sundays</h3>` sits above `about 12 hours a week, often online`, so not just Sundays.
- Fix: `<h3>Bridge, 12 Hours a Week</h3>`
- The 12-hours figure itself is his own often-quoted number, so keep it.

**C8. Two attributions are unverified.**
- **Bridge quote:** "the best exercise there is for the brain" doesn't match any wording I can recall him using.
  - Replacement with a documented quote: `“Bridge is such a sensational game that I wouldn't mind being in jail if I had three cellmates who were decent players.”`
  - Optional charming detail: he played online as "tbone" (verify).
- **Ukulele duets:** "duetting with everyone from Bill Gates to Bon Jovi" has no source I know of. Gates isn't known as a musician.
  - The known clip is "Red River Valley" with pianist Lang Lang at a charity gala (verify the event).
  - Replacement: `He took up the ukulele as a young man to win a girl's attention, lost the girl but kept the uke (per Alice Schroeder's “The Snowball” — verify), and for decades brought it out at charity galas, shareholder weekends and on television — including a “Red River Valley” with pianist Lang Lang.`

**C9. Emoji used as icons.**
- **Tone:** full-color emoji clash with the sepia, gold and Playfair styling. They look different on every system (Apple, Windows, Android), and ♠️ sometimes shows as a plain black text glyph.
- **Screen readers:** they announce "hamburger", "spade suit" and so on before each heading. Add `aria-hidden="true"` either way.
- **No ukulele emoji exists.** 🎵 is generic, and 🪕 is a banjo, which would be wrong.
- Recommended: replace them with small monochrome line icons in gold (`stroke="currentColor"`), all one weight. For example:
  `<div class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z"/></svg></div>`
  plus CSS: `.day .item .ic{color:var(--gold);height:34px}`
- Use the same style for a coffee cup, a playing-card spade, and a simple ukulele outline.

**C10. Nothing links to the section.**
- `<section class="day">` has no id, and the nav skips it.
- Fix: `<section class="day" id="day" aria-labelledby="day-h">` and `<h2 id="day-h">`.
- Optionally add `<a href="#day">Daily Life</a>` to the nav.

---

## SUGGESTIONS

**S1. SEO.** Change the kicker `The Man Behind the Money` to `Warren Buffett's Daily Routine`, and keep the H2 as is. "Warren Buffett daily routine" and "Warren Buffett McDonald's breakfast" are high-volume searches, and this section is the page's best match for them.

**S2. Frame it as a real day.** Swap the icons for small-caps time-of-day labels: `MORNING`, `AT THE OFFICE`, `EVENINGS`, `OFF DUTY`. Avoid exact times, since none are documented. This makes the "A Day" title literal and fits the timeline section's style.

**S3. One tasteful effect: a receipt for the breakfast card.** Add a small monospace receipt, e.g. `BACON EGG & CHEESE BISCUIT …… $3.17`, with a dashed top and bottom border on #fbf8f1 paper. It is charming, on-theme, and needs no JavaScript.

**S4. Stagger the reveal.**
- Add `.day .item:nth-child(2){transition-delay:.12s}`, then `.24s` for the third and `.36s` for the fourth.
- Optional: for the SVG icons, a one-time stroke-draw animation (`stroke-dasharray`/`stroke-dashoffset`).
- Wrap all of it in `@media (prefers-reduced-motion: no-preference)`.
- Also add a page-wide `@media (prefers-reduced-motion: reduce){.reveal{opacity:1;transform:none;transition:none}}`.

**S5. Optional fifth card: "Five Cokes a Day."** He said he was "one-quarter Coca-Cola" (2015, verify). It ties to the Coca-Cola entry in the 1988 timeline and is a better home for the Coke detail than the breakfast card.

**S6. Mobile.** `minmax(230px,1fr)` stacks the cards in a single column on phones, which is fine. Add `max-width:300px;margin:0 auto` to `.day .item p` so text lines stay short on wide screens.

---

**SCORE: 5/10** for this lens. The ideas and charm are right, but there's one misquote, one impossible claim, two unverified attributions, an inconsistent heading and an icon that doesn't match.

## TOP 3 actions, ranked

1. **Fix the facts (C1, C4, C5, C7, C8):** correct the 500-pages quote, delete "over 50 years … Cherry Coke", rewrite the breakfast card with the HBO price trio, rename the bridge heading, and replace the bridge quote and the Bon Jovi/Gates claim with documented versions.
2. **Replace the emoji with gold line icons (C6, C9):** at minimum add `aria-hidden="true"` and drop 🍔.
3. **Add `id="day"` and the "Warren Buffett's Daily Routine" kicker (C10, S1),** then tone down Lesson VI's "500 pages a day to the end of his life" (C2).
