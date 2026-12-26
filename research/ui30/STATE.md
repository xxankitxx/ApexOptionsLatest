# Where the 25 December work stands (kept by the coordinator; newest first)

**18:15, 25 Dec. Coordinator's edits of 17:25 to 18:10, before any mender started** (menders keep these):
- Whole rupees in the last three places (`insights.js`, `panels.js` agreement line, `engine/voice.py` `_sold_line`), tests follow.
- **The recorder now receives "Next 2 minutes".** It asked for `date`, the forecaster's live message says `day`; and it refused a disk copy older than 10 s although the copy is
  renewed every 15 s. `session_evidence.cjs` (LAB_DISK_S 22, `labOld`), `insight-model.js` (`x.labOld||CALL.old.lab`), `app.js` refillFut (`p.day`: the futures chart after F5), the test
  server's own file. Tests: `observer_24dec.cjs`, new `lab_day_25dec.cjs`. The page's own total was never affected.
- **Seven corrections of document 195, all cleared by sceptic 26**, display only: a trade's and the day's giveback (`best +8,387 ▼ 2,613`), what the lock keeps, break-even price and mark,
  green only when a sale would leave money, "too few to count", `peak_pts` with each closed trade (`engine_main.py`). New tests `giveback_195.cjs`, `even_price_195.cjs` (+ .json).
  NOT merged on purpose: `03 pair_count_from_30s` (sceptic: not shown to help).
- The card after the close: one box over the whole row instead of a box and an empty one (`live-card.css`); shorter break-even mark.
- Checked: 26 page tests, 67 engine-side tests; pictures `build/coord/n_*.png`. The safe copy `before_mend_1720` is the state BEFORE these edits.
- Way back to the old page: tester K6 ran the old page 8 minutes on today's Python files, flat and held, and it works. So only `static_before/*` and `before_py/run_apex.py` need to go back.

**17:25, 25 Dec.** All six builders finished (B6: header on one line at nine widths, whole rupees). The testers of `break/round1.js` are at work: K1, K3, K6 running, then K2, K5, K4, then the menders.
**Safe copy of this tested state, before any mending:** `research/ui30/build/before_mend_1720/` (apex/static, all changed Python and test files, MANIFEST.json with checksums). To go back: copy its `apex/static` files (not the `live` folder) and its Python files over the present ones.
Weekly usage 41 % at 17:20, about 9 points an hour. If it passes 85 %: stop document 195's remaining agents first, never the menders in the middle of a file.
Left for me after the menders: dead rules in `insights.css` 138 to 181.
Document 195: 16 of 24 checkers have reported; sceptics 25 and 27 at work.

**14:00, 25 Dec.** Builders B1 to B5 finished, B6 mending the header at 1536 px. Next: `break/round1.js` (six fresh testers, four menders, three who check again; brief BREAK.md).

**13:00, 25 Dec.** The account's weekly usage limit stopped the agents at 12:45. It was available again at 12:48 and everything was restarted.
Nothing is committed. The live engine was not started. Trading rules, score weights and fills are unchanged; every new behaviour that would
change a shown number stands behind a switch at the old setting (top of apex/static/insight-model.js).

## If the work is cut off again and Monday's session has to run
- Old page: copy every file of `research/ui30/build/static_before/` over `apex/static/`. **Do NOT delete the new files** (live-card.js/.css,
  score-trail.js/.css, folds.js, book-names.js, panel-state.js/.css): the start's file check asks for them and says DASHBOARD DEGRADED, 8 files
  missing, without them; the old page does not load them. Today's Python works with the old page (tester K6: 8 minutes, flat and held, 0 errors).
  Only if the old Python is wanted as well: `research/ui30/build/before_py/` (then its run_apex.py too; that one has the slow, silent start scan of 11 to 13 minutes).
- Before the owner starts the engine: `node --check` on apex/static/*.js, tests/*.cjs of 25 Dec, `py -3.13 -m pytest tests/test_page_25dec.py
  tests/test_ui_layout.py tests/test_live_card_25dec.py`, `research/summit16dec/parity.py` must say ALL MATCH.
- The owner presses "Sync now" for the Windows clock before 09:15, and renews the broker session.

## Builders (plan: BUILD.md, reports: build/B1.md to B6.md)
| | Part | State at 13:00 |
|-|-|-|
| B1 | score modules, recorder | resumed: stock line in figures; early recorder replies kept, not refused; report |
| B2 | Python, book names | resumed: timing, parity, tests, plain words in the exits list; report |
| B3 | app.js | finished |
| B4 | live card | finished |
| B5 | all other panels | finished |
| B6 | page order, css, preview server | resumed: last checks; report |
Coordinator's own edits after B3 and B4: "(was +35)", "FUTURES LEVELS · NOW 25,410", "PROFIT LOCK" for FLOOR.

## Checking material (check/): test page true in nine readings, independent calculator, 194 tick list, list of every panel: part2.js running
## Document 195: 01, 03, 04 have reports; doc195/part2.js runs the other agents, 5 sceptics and the final one (FIXES.md, claims_final.csv)
## After that
1. Merge document 195's display and record fixes (04 givebacks, 03 "too few", 07 opening range, 10/11/13 level history and reset log).
2. Six fresh agents try to break the page on whole recorded trades, gaps, reloads, widths 1280 to 2560, all book names.
3. All page tests, engine tests, parity, step time; `graphify update .`; pictures; owner's decision list.

## 19:15, 25 Dec (coordinator)
- The owner asked at 19:10: how long will it take, and to use Fable 5.2 for the work that is left. Told at 19:30: Saturday about 5 to 6 am (testers 4-5 h each, end about midnight to 1 am; then mending 2 h, second check 2 h, final proof 1.5 h); weekly allowance 57 % at 19:11, about 8 points an hour, the rest of the plan lands near 100 %: no margin. Order if short: screen, document 194 list, document 195. This session is on Fable 5.2 since 19:15 (owner's wish); agents already running stay on Opus 5.6.
- `tests/test_page_scripts.py` (new) runs every tests/*.cjs no other Python test names. Reworded: the option-money boxes in panels.js, the note of "Nifty futures levels" in insight-levels.js. Helper scratchpad/lowpri.ps1 (task brjg3856u) lowers the priority of document 195's scripts.
- **Mends of K1, K3 and the list sceptic, on a COPY only, not installed:** copy = scratchpad/mend2 (apex/static, apex/*.cjs, tests); script `research/ui30/break/mend_coord/mend_a.py ROOT` (exact replacements through sub.py; live-card.js, score-trail.js, insights.js); 23 new cases `research/ui30/break/mend_coord/mend_25dec.cjs` (belongs in tests/). At 19:11 19 of 23 pass. Still failing: K3-4 (3 s wording), K1-2 (other side), K1-12/K3-2 (after five seconds), K3-14.
  Old tests that pin the old behaviour and must follow: live_card_25dec ("since bought", sold receipt), live_view_25dec ("at the +20 line", "back from a gap", "x of 9 answered"), live187_panel ("under three answers"). lab_day_25dec fails only because the copy has no rig folder.
- Still to mend, not begun (group page): per cent after a sale and divided by the price paid as the engine does (K3-3, K3-9), best never negative and not raised in a pause (K1-10), "−₹0" (K3-13), NEAR STOP a quarter of the way on the card but 4 % in voice.py (K3-12), header and card profit one price apart (K3-10), money frozen in a data pause (K3-5), forecast fold's own HOLD/WAIT while a trade is on (row 40, app.js 3347, 3404), strip "Conductor books" vanishes when flat (35, app.js 2428), unreadable trades not counted (60, 96, app.js 2308), header light ignores RECORDER STOPPED and FROZEN (10, 246), #labif never filled (175), swSig (222, app.js 2181), "full-size prices" in every row (59), day's high and low back into the header, the owner asked for it on 19 Oct (235), won/lost order the same everywhere, a page left behind the stream must not say Live (K6-7: compare arrival time with gateway_time_s), a tab left open must fetch the new page (K6-6), clock warning blinks at exactly 2 s (K2, app.js 405).
  Group python: NOT_TAKEN + release, unaffordable (K1-7, conductor.py 408, then parity); observer: one slow `node --version` over 3 s = no observer all day (K6-1); sentence "Only the clock can sell this trade" wrong when Nifty's price is old, from Monday (K6-3, decision_commentary `_pair_holding`); test_faults_25dec import (K6-4).
  Group score: dashboard-health.js counts to localStorage by day, shortest time a word stood, compare book name and version (16, 45/160, 179); own record with average and worst loss (78); reason why the peer list is missing (62). Flat card: replace "No money in a trade" by what buying and selling now would cost (137, doc194/13_work/hurdle.cjs).
- The first document-195 workflow (w1j6nayen) has only its early "agent 30" left; it would settle the list before the checks are in: stop it. Part 2 (w7tasvv2u) has its own agent 30.

## 20:10, 25 Dec (coordinator) — DECISIONS, read after any break
- **Document 195 is PAUSED (workflow w7tasvv2u stopped 20:08) to save the weekly allowance for the screen.** Allowance 64 % at 20:05, 7 points an hour, resets Sun 27 Dec 9:30 pm; with everything running it would have ended about 1 am, screen unfinished. Done on disk: checkers 01-11, 13-18, 20, 23 and sceptic 26 (journals of wf_09de70a8-b01 and wf_2a1d42e8-5a3; reports doc195/NN.md). Cut off with notes on disk: 12, 19, 21, 22, 24, sceptics 25 and 27. Never started: sceptics 28, 29, final agent 30 (FIXES.md, claims_final.csv do not exist). Resume like part2.js did (finished hand in, cut-off go on from their files), on Fable 5.2, after the screen is proven or after the reset. Tell the owner (told at 20:08).
- **Model:** this session is Fable 5.2 since 19:15 (owner's wish for the work that is left). Agents started INSIDE the running rounds still get Opus 5.6 (seen 20:03: a round fixes its model at its start). So stages not yet begun are taken out of round 1 and started fresh from this session: the last tester K4 ("every panel"), the menders, the re-checkers R1-R3.
- **Installed 19:43:** mend_a.py (card, line, score: 21 faults of K1 and K3) + tests/mend_25dec.cjs (23 cases) + three older checks corrected. Equal to the tested copy. 17 of 20 affected page tests pass on the real files; ideas184_levels/_flows/_stocks timed out at 280 s under load (not my files): run again when quiet.
- **Engine, 19:58:** apex/engine_main.py, the published held price: usable also in a data pause when the guard's exits_ok is true (screen only, copy of the position; K3-5). tests/test172_held.py has the new case, 2 passed. PARITY MUST RUN at the end.
- **On the copy (scratchpad/mend2), NOT installed yet:** mend_b.py (app.js + live-card.js: K1-9, K1-10, K3-3, K3-6, K3-9, K3-10, K3-12, K3-13, K3-20) with tests/mend_page_25dec.cjs, 10 of 10 pass; older checks that must follow: trade_view_25dec (per cent base, near stop at a quarter), maybe giveback_195, even_price_195. Copies of both scripts go to research/ui30/break/mend_coord/.
- For menders and testers: research/ui30/break/MENDED.md (done, with times), EXTRA.md (open, by group), faults_all.json (collect.py). BREAK.md points to them.

## 20:25, 25 Dec (coordinator)
- **Installed 20:16:** mend_b.py (app.js, live-card.js) + tests/mend_page_25dec.cjs (10 cases) + two older cases of trade_view_25dec corrected; 9 of 9 affected page tests pass on the real files. MENDED.md and EXTRA.md are up to date.
- **Running on Fable 5.2 (confirmed in the agent's own record):** tester K4 "every panel" = workflow wwk1l3j9m (run wf_c3a2759b-76d, ports 8874/9874, report break/K4.md). Four menders (card, score, page, python) = workflow wp4rgqai3 (run wf_914a0446-6de), each alone on its files, each adds its installs to MENDED.md and writes break/mend_<group>.md; the python mender runs parity. **While they run I do not edit apex/static, apex/*.py or their tests.**
- **Old round 1 (wgpa0hjgq, Opus):** only K2, K5, K6 still wanted. Its own K4 is told by BREAK.md to stand down. **When K2, K5 and K6 have handed in, STOP wgpa0hjgq at once** (before its Opus menders change files; watcher bav9e3agn tells me at each hand-in), run collect.py, and give the new faults to a second, small mending pass on Fable, then R1-R3 on Fable (briefs in round1.js lines 86-100).
- The copy scratchpad/mend2 is stale now: do not use it again. My test page server on 8847 has ended or ends by itself.
- Still mine at the end: finish_194.py + tests_run.json; copy check/doc194_missing_cases_25dec.cjs into tests/; ideas184_levels/_flows/_stocks and the engine tests that timed out, when the laptop is quiet; tests/test_page_scripts.py; parity (python mender); graphify update; pictures; report; decision list (add: order of won/lost on the screen; row 101/103/156; "Use original view"; 166; 188/146).

## 20:55, 25 Dec (coordinator)
- Workflow wuo26oon2 (calculator, lists, two sceptics) is FINISHED. The figures sceptic: page and calculator agree on 12,120 taped publications, 8 account trades to the paisa; it corrected the test server (forecast away after a real gap; WON BEFORE and chance from the live account's rule, rig/chance.mjs; no 20 s of "starting"; held price in a data pause follows the engine line of 19:57: if that line is taken back, the matching line in rig/minute.mjs must go too) and the calculator (equal remainders). The calculator does NOT know the page's rules of 19:43, 20:16 and later (signal-to-purchase total, "if sold now" cap, no "best" below the charge, old total kept after a silence, strike followed after 10 s): differences there are not faults. Private server copies of K2/K3 lack these server changes.
- For the owner's list of facts: after every data gap the forecaster is silent for at least 5 min 15 s (four times on 24 Dec, about 44 minutes together), so the total rests on one reading fewer and can jump. First real expiry day with this page: Tue 29 Dec.
- 20:53: all eight agents at work (K2, K5, K6 Opus; K4 and four menders Fable). Menders have begun to install (MENDED.md).

## 21:50, 25 Dec (coordinator)
- **K6 (Monday morning) handed in 21:09.** Old round's own K4 stood down (BREAK.md rule). BREAK.md now also tells the old round's Opus menders ("Faults found by fresh testers ...") and re-checkers (letters R1-R3) to stand down; **still stop workflow wgpa0hjgq as soon as K2 and K5 have handed in** (watcher bu7f7kcwd wakes me at the next hand-in). A single workflow agent can be stopped with TaskStop and its agent id; workflow agents take no messages.
- **Mine, 21:25: run_apex.py** `credential_hits` made quick (K6-9: the start read 1 GB of text in 11 to 13 silent minutes; 272 MB of it is today's research/ui30) + a line printed before the look (SCAN_NOTICE). tests/test_scan_speed_25dec.py (4 cases; speed case RED before: 2.5 s against 2.4 s for 2.4 MB). Tests running in the background (bboim47e2: new file, test_wp6 whole, test_install). The way-back note above is corrected (K6-5).
- **Owner's decision, not a mend:** K5-1 wants the words on the total renamed (HOLD/TAKE/STAY AWAY read as orders the program does not follow: the "best candidate" was never the option bought in 3 of 3 recorded purchases, twice the other side; HOLD stood all 236 s of the trade that lost Rs 13,464). The owner asked for these words, so they stay; note at the top of MENDED.md; check the menders' diffs for "MOSTLY FOR" at the end and take it back if it is there.
- Stopped: priority helper brjg3856u (only served document 195).
- Allowance 70 % at 21:16 (Fable 7 %), about 5 points an hour. If it runs short: finish the mending in hand, then my own final proof (tests, parity: cheap), and leave the fresh second check for after the reset (Sunday 27 Dec 21:30 IST, still before Monday's session).
- Second check, when the mending is finished: three fresh agents on Fable, letters S1-S3, ports 8877-8879 / 9877-9879, briefs as round1.js lines 86-100 but reading faults_all.json, MENDED.md and mend_*.md from disk. The full test run stays mine, after the last change.

## 22:50, 25 Dec (coordinator)
- **Handed in:** K5 (21:49, 18 faults), K4 on Fable (22:44, 12 faults, 250 rows judged in break/K4/panels_result.csv; nothing the owner asked for is lost: 86 of 99 on screen, 3 when their case comes, 9 wait for data, 1 hidden on purpose). First menders of card, score, python are finished (results in break/mend_results_1.json; python: 276 tests passed, parity ALL MATCH at 22:04 on engine_main.py of 19:57 + conductor.py of 21:57). The page mender (wp4rgqai3) and K2 (old round, Opus, writing its final report) are still at work.
- **Second mending pass, card + score, on Fable:** workflow wtqukl1e5 (run wf_cfb81e6f-6d9), folders break/mend_card2, mend_score2, notes mend_card2.md, mend_score2.md. I DECIDED the owner's-eye items the first card mender left: K5-2 (no total before the open, wait together after it), K2-13 (age beside "If sold now" only from 6 s: my 19:43 mend made it blink), K5-3 (pill says SELLS AT price), K5-12 (one arrow), K5-9 (complete names in the two boxes), K5-18 (best score now), K5-6 (pale tile for 1-3 points), K5-10 ("RESULT NOW"), K2-15/16, new: rupees at the stop and at the lock beside the rail's labels (K4: most useful missing figure), a dash for tiles without an answer. Score: K4-5 (developer words in title and status lines), K4-3 (Panels list = the page's headings), K4-6, K4-8, row 151 basis, dead css.
- **Waits for the owner (decision list):** K5-1 the words on the total; K5-5 two sentences at the foot; K4-2 first screen still 144 words / 81 numbers held (old page 222 / 92; plan 60 / 40): what else could go: FOR−AGAINST line with scale ends, small cards FUTURES LEVELS and TODAY; 58; 101/103/156; P-1 (python mender reworded "9000000000 seconds old", say so).
- **Page group, second pass (launch when the page mender has handed in):** K2-14 (B, NEW since 22:17: red "Frozen quotes" 15:32-15:45 on an expiry day, next Tue 29 Dec; app.js 463, K2/fix9.py), K2-11, K4-1 = K5-17 (style.css 1528 nowrap), K4-4, K4-7 (content-visibility rule), K4-9, K4-10, K4-11, K4-12, K6-14 (font link, mk.py), K5-4, K5-7, K5-11, K5-15, K5-16, strip words of K4-5 (app.js 2427-2455), aria-labels of K4-3 (for_page.py of the score mender), for_page.py of the card mender (rupees at the stop), and what the page mender's own report leaves.
- Allowance 80 % at 22:47 (Fable 24 %): about 6.6 points an hour with 7 agents; now 4 agents.

## 00:40, 26 Dec (coordinator) — allowance 96 % (Fable 53 %), reset Sun 27 Dec 21:30 IST
- A Fable agent costs about 2.5 to 3 points of the weekly allowance an hour (80 % at 22:47 -> 96 % at 00:33 with three Fable agents and one Opus). So: NO new agents before the reset.
- **Stopped by me 00:34:** the old round (workflow wgpa0hjgq) with its last tester K2 (Opus). No Opus menders and no R1-R3 ever started. K2's last report: break/K2.md (00:20), replacements for the page of 00:06 in break/K2/fix17.py. Still open from K2: **K2-23 B** (F5 without a trade in a data pause empties the card 13-30 s; insights.js 193-203 two places, live-card.js 345 one place), **K2-20 C** (PAUSED + old total for 5 s on live data, once in 35 min flat; insights.js 249), **K2-19 C** (VIX change of the day: one publication line, engine_main.py 4121 `vix_prev`; needs parity again; NOT done), K2-21 (tests/ideas182_panels.cjs lines 35, 63 expect "CE", page says "CALL").
- **Page mender handed in 00:20** (37 items; break/mend_results_page.json, notes break/mend_page.md, new tests/mend_page2_25dec.cjs 39 cases). Its own fault K2-17 (A, header links came and went 22:46-00:06) is mended. Left by it: K4-4 (engine's words "account paid / rule price / top quote" inside folds), K5-16 (owner), K4-7 (lag with many inner folds open), row 3 VIX change (= K2-19), K5-15 word RAW + file names in the health table, order of won/lost (owner).
- **Second-pass menders (workflow wtqukl1e5, Fable):** score installed K4-5, K4-3, K4-6, K4-8, row 151 basis, dead css (tests/mend_score2_25dec.cjs 16 cases), handing in. Card installed K5-2, K2-13, K5-3, K5-12, K5-9 (complete book names in the two boxes), K5-18, K5-6, K5-10 ("RESULT NOW"), K2-15, K2-16; at 00:34 on its last three (rupees at the stop, dash for unanswered tiles, K5-13).
- **No engine file changed since the parity of 22:04 (ALL MATCH)**: checked 00:35 with find -newermt; only apex/session_evidence.cjs (the observer, node) is newer.
- **Final proof, mine:** research/ui30/final/run_all.py. `py I 3` three shards started 00:37 (160 Python test files, ports 9471-9473, results final/py_0..2.txt, failures' output in final/fails/). After the card mender's hand-in: `late` (the four Python files that read the page's files), `node` (64 node files, final/node.txt), `again F..` alone for anything that timed out. Then two pictures at 1536x830 (held, flat), graphify update, report.
- **Waits for the reset (Sunday 21:30 IST) and the owner's word:** the second check by three fresh agents (S1-S3, ports 8877-8879); K2-23, K2-20, K2-19; K4-4, K4-7; finish_194.py --write; document 195 (parts 12, 19, 21, 22, 24, sceptics 25, 27-29, final agent 30), then its accepted corrections.

## PAUSED 26 Dec 01:00 on the owner's word — READ THIS FIRST ON SUNDAY
Owner, 26 Dec about 00:50: "pause when possible so that we continue on Sunday. Do it neatly and gracefully" (just before: "it is almost 1 AM and the job is not done. I cannot trust you").
**Nothing is running:** no agent, no workflow, no test server, no Chrome of mine. Nothing is committed. Allowance 96 % at 00:33 (weekly, all models); it resets Sunday 27 Dec 21:30 IST.

### What is proven on the tree as it stands (last file change 00:52)
- Page tests: 62 of 62 node test files pass (final/node.txt; tests/ideas182_panels.cjs passed after my change of 00:52). tests/js/forecast_headline_test.js and voice_card_test.js are helpers that need a path argument: they stop the same way on yesterday's tree.
- Python: 161 test files pass, 1,727 single checks, 0 failed, 0 timed out (final/py_0.txt, py_1.txt, py_2.txt, py_late.txt; 3 more files hold no tests). Run 00:37 to 00:57 with research/ui30/final/run_all.py.
- Trading unchanged: parity ALL MATCH at 22:04, and no Python file under apex/ nor run_apex.py has changed since (checked 00:35 and at the pause).
- **Not proven:** nothing has been seen live. No fresh eyes have checked the page after the second mending pass: tester K2 last saw the page of 00:06 to 00:20. Unseen by any tester: the card's changes of 00:08 to 00:47 (one arrow, complete book names in the two boxes, "best score now", pale small tiles, "RESULT NOW", rupees at the stop, dash on unanswered tiles, narrow window), the score's line of 00:29, the page's of 00:12 to 00:20. The card mender itself looked at the installed page in 29 states (cut 0, under 12 px 0, overlap 0 in the card).

### On Sunday, in this order
1. `py -3.13 research/ui30/final/run_all.py node` only if a file changed since (it should not have).
2. Second check: three fresh agents on Fable, letters S1 to S3, ports 8877-8879 / 9877-9879, **with an end time (90 minutes)**. Briefs as break/round1.js lines 86-100, but they read break/faults_all.json, MENDED.md, mend_*.md, mend_results_1.json, mend_results_page.json, mend_results_2.json and K2.md from disk; they change nothing under apex/ or tests/. S3 must be told that check/oracle.mjs does not follow the page's rules of after 19:43.
3. Mend what they prove and the open list below. One mender per group of files, each alone on its files, or by hand.
4. Final proof again: `run_all.py py 0 3`, `py 1 3`, `py 2 3` together, then `late` and `node`; parity (research/summit16dec/parity.py, about 3 minutes, background) if any Python changed; two pictures at 1536x830 (held, flat); check/finish_194.py with tests_run.json and --write; findings.csv outcomes; `graphify update .`.
5. Report to the owner with pictures and ONE decision list. Then document 195 (resume like doc195/part2.js: parts 12, 19, 21, 22, 24, sceptics 25, 27, 28, 29 and the final agent 30), then its accepted corrections.
Cost to tell the owner BEFORE starting: a Fable agent takes about 2.5 to 3 points an hour. Second check (3 agents, 90 min) about 12 points; mending about 6; document 195 (10 agents, about 2 hours) about 50 on Fable, so ask whether Opus (about 1 point an hour each) is good enough for it.

### Open, not mended (the ready replacement is named)
- **K2-23 B**: F5 without a trade in a data pause empties the card for 13 to 30 s. break/K2/fix17.py (insights.js two places, live-card.js one), written for the page of 00:06; the files changed after it.
- K2-20 C: PAUSED and an old total for 5 s on live data, once in 35 flat minutes. K2/fix17.py (insights.js 249).
- K2-19 C = row 3: the VIX change of the day. One publication line in engine_main.py 4121 (K2.md gives it); parity again after it.
- break/mend_card2/for_page.py: one line in app.js (v.buysFrom), then the card says "Buys from 09:25" before buying starts.
- break/mend_score2/for_page.py: the strip still says PE; 13 aria-labels (through build/B6_work/mk.py); a plain form for "Conductor books · 1/1 verified". break/mend_score2/for_card.py: the pointer on PAID names the basis.
- Boxes that still printed CE or PE at 23:12 with every fold open: agreebody, swatchbody, fcgrid, qpo, qflow, qgreeks, swlegs, shbody, t-ce, t-pe, explflow.
- K4-4 (the engine's words "account paid / rule price / top quote" inside folds), K4-7 (lag with many inner folds open), K5-15 (the word RAW, file names in the health table), the status line "waiting for score display" with a warning mark while the card waits on purpose (dashboard-health.js 249-300), "waiting for a candidate", "whole page: overlap 1" outside the card (never examined).
- Document 194: 14 points without a proof that can be found (check/finish_194.py), rows 97, 58, 101/103/156, 166, 188/146.

### The owner's decisions that wait (all OFF or unchanged until a yes)
New tonight: (17) the words on the total: TAKE / HOLD read as orders the program does not follow (24 Dec: TAKE for a CALL seconds before the program bought a PUT that earned ₹20,810; HOLD all 236 s of the trade that lost ₹13,464); proposal MOSTLY FOR / SPLIT / MOSTLY AGAINST. (18) a leaner first screen: 144 words and 81 numbers with a trade on (old page 222 and 92; plan 60 and 40); five parts could go. (19) K5-5 two sentences at the foot of the card. (20) K5-16 two lights off the first screen. (21) order of won and lost. (22) "Use original view", rows 58, 101/103/156.
Older: (1) price paper fills at the next order book from a fixed date; (2) sold books stop counting; (3) cancelled-orders rule; (4) AVWAP setup no longer holds back the grade; (5) engine publishes the held option's five bids; (6) save four more numbers at each signal; (7) ideas/i15_continuation.py x100 twice, idea i08 never fires; (8) the call's track record restarts with CALL.version 4; (9) LEVEL_HISTORY_REPAIR; (10) REPEATED_OI_POLL_REPAIR; (11) KEEP_SOLD; (12) dashboard_evidence.py:46 refuses prices stamped ahead; (13) show the chance that target or stop is reached; (14) the big profit figure = what a full sale would leave; (15) the held option takes a place in the score; (16) protect gains earlier.
Wording already changed, to tell the owner: TAKE CHEAPER -> NO CLEAR LEAD; STAY AWAY while holding -> AGAINST; weak -> SPLIT; PROFIT NOW -> RESULT NOW; PULLBACK / OPENING RANGE -> the complete book names; best candidate -> best score now; NEAR STOP -> NEAR STOP · SELLS AT price; per cent over the price paid; NEAR STOP/TARGET within 4 % of the entry price; CE/PE -> CALL/PUT in the score's folds; in a data pause in which stops may act the held price keeps moving; a stuck observer is noticed after 45 s at its start.

### Monday 28 Dec, for the owner
Sync now on the clock before 09:15 and after any restart of the laptop (K2: 2.0 s slow from the restart of 24 Dec to the close); renew the broker session; open the page fresh; keep the laptop plugged in. The start now says that it is looking through the files and takes about 4 minutes for that look, not 13. Way back to yesterday's page: the section "way back" above (copy build/static_before over apex/static, delete nothing).

### Two things I saw myself in the last pictures (01:00; for Sunday's checkers, not examined)
Pictures of the installed page, taken 00:46 to 00:50 by the card mender: break/mend_card2/pics/RA_nearstop_1366x768.jpg (held) and RA_flat_1366x768.jpg (no trade), also RA_sold, RB_lock, RP_pre, RO_first, RO_early, RE_closed.
- Held: the header says "+₹25,269 today" (the day with the open trade in it) and the small card says "TODAY +₹34,149" (finished trades only). Two different figures under the same word since K5-4 changed "with this trade" to "today". One of them needs another word.
- Flat, 11:06: the box of "Break of the first 45 minutes' range" says "the high and low of the first minutes were not recorded today, so it cannot trade" while the list below shows that book's trade of 10:00 to 10:26, and the Pullback box says "still collecting enough Nifty prices to start" at 11:06. Most likely the test page mixing two moments; to be told apart from a fault on the real page.

## 26 Dec 10:30 — handover documents for ChatGPT (the owner's request)
The owner asked for a document of the work left "so that I can hand it over to chatgpt". Written: docs/196_NEW_SCREEN_WORK_LEFT_26DEC.md (what is done, proven, left, the rules, the way back) and docs/197_CHATGPT_HANDOVER_PROMPT_26DEC.md (the prompt to paste). **Before any further work here, look at what ChatGPT changed** (git status against HEAD c988723 and the file times in apex/static, tests, research/ui30).

## 26 Dec 10:40 — three leftover shells and three woken agents
The owner asked what three background commands were. They were hung shell commands of three agents of 25 Dec (loss study agents 07 and 09, document 194 agent 07), stopped by task id (b8w0665ho, bvu3qo1j7, bmbvkx8mm). Stopping them woke the three agents. The two loss-study agents were stopped at once (a0ab6b2c861a20df6, aba510bb32d106d42) before they changed anything. The document 194 agent handed in a correction: its failed command of 25 Dec 09:36 had written an empty `07.patch` into the project root (gone now, in no commit), and one small wording fault is open: `apex/static/panels.js` 879/889, the first of the four lights says "15m call below" for a CALL before the first reading; fix in research/ui30/doc194/07_work/07b_label.patch (two lines). Added to docs/196 as fault 17. Not applied: ChatGPT has been working in the project since 10:21.
