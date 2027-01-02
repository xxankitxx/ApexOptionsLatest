# 275 · Handover to ChatGPT, 3 January 2027

Claude audited [Doc 273](273_MONDAY_EVIDENCE_REPAIRS_AND_VERIFICATION_02JAN.md) as [Doc 274](274_CLAUDE_INDEPENDENT_FORENSIC_AUDIT_PROMPT_FOR_DOC273_03JAN.md) asked. The owner then said "Fix them now", and every P0 and P1 item was repaired. This document says what changed, how it was tested, what is still open and what is now frozen. The audit was given in chat only, so it is copied in full in the appendix. The prompt to continue from is [Doc 276](276_CHATGPT_CONTINUE_PROMPT_03JAN.md).

## 1 · Where things stand

- **Live record:** 13 losses in 26 trades over six days, +₹52,295.84. Without its best three trades it is −₹12,560.04. This is not proof of an edge.
- **No live trading rule changed.** None of the files hashed into the trading mark was touched.
- **No profit gain is claimed.** The repairs make the tests and the screen more honest.
- **Nothing has run live.** The first counted session is Monday 4 January 2027. The block should close on 1 February.
- **Code:** commit `741d2711` on `reach-card-28nov` in the backup repository, and `0b06bd17` on `main` in ApexOptionsLatest. This document and its prompt were committed after those.
- **Observer identity:** build `5836a546`, method `f94ee578…`. Both differ from Doc 273. No counted session existed, so no evidence was lost.

## 2 · What was repaired

The codes (N1, E1 and so on) are those of the audit in the appendix.

### Evening review and studies

| Code | Fault | Repair | Where |
|---|---|---|---|
| N1 | Filling in a missed day made the next day's review fail | Each day now stores a digest of its own facts (`today`) and of the earlier state it was built on (`basis`). If the earlier state changed, only the day's own facts must match. Otherwise everything must match, as before | `evolution.py` `publish`, `evolution_studies.py` `close_studies` |
| N2 | Any feed pause removed the whole day from the entry study | A pause removes the day only if it cut an open **signal**. Late starts, early ends and restarts still remove the day. The pause count is stored | `evolution_studies.py` `review` |
| E4 | One wrong morning plan or rule change ended the entry study for good | A wrong or missing plan costs that day. A changed method, capital or trading mark closes an unfinished study as "Inconclusive · rules changed" and opens a new numbered one with no signals carried over. The new one needs its own calibration day first. A finished 30-signal study is not restarted | `evolution_studies.py` `close_studies` |
| N3 | A rule change approved on a faulty day was lost | The approval waits for the first valid day running exactly those rules. The faulty day still does not count | `evolution_round.py` `assess` |
| E2 | A book could pass by losing less, or by never trading | The test version's own result must be above zero. The reason shows trades before and after | `evolution_learning.py` `_book_choices` |
| E6 | Setup returns were visible during a sealed block | Only counts show until release. The Challengers wording now says that each paper book's daily result still appears elsewhere | `evolution_learning.py` `_groups`, `evolution.js` |
| – | The Pullback check replaced trades that had no price | They stay among the first 30 and make the result INCONCLUSIVE | `research/loss30/count_checks.py` |

### Observer and book experiments

| Code | Fault | Repair | Where |
|---|---|---|---|
| E5 | Copies of the two live books used generic exits (+20%, −10%, 30 minutes) | Both copies now leave when the live trade leaves, on its dated sale or pending sale. If the sale record is missing, that is a fault and no exit is invented. The test copy may still sell earlier on "Protect profit", and the session close remains a backstop. The Python reader rejects any other exit | `accounts254.js` `left`, `learning254.js` `addBranch`, `challenge254.py` `_exit` |
| N4 | A waiting call hid its conflict with a put | A waiting side still counts as opposing. Neither side trades. A waiting side alone stays quiet | `learning254.js` `rank` |
| N5 | An outage could be reported as shorter than it was | The gap is dated from Evolution's own last completed reading, `srObserver.evolutionAt`. Not written at the close | `session_evidence.cjs` `open254`, `step254` |
| E3 | The entry study's identity left out the observer file, and the funded trial's left out `sr-history.js` | Both added, with the same change in the Python reader | `session_evidence.cjs`, `evolution_learning.py` `method_id` |

`research/audits/supplement268.py` has the same identity change. Its legacy path for older receipts is unchanged, and all 148 sealed receipts still verify.

### Screen and README

| Code | Fault | Repair | Where |
|---|---|---|---|
| E1 | The live profit figure turned grey when the order book arrived just before its quote | An order book up to 50 ms older than the changed quote is accepted. Its best bid and ask must still match, and its top size is still capped by the quote | `insight-research.js` `tickExit`, `insight-model.js`, `live-card.js` |
| E7 | The 30-minute chances were too high late in the day | No chance is shown from 14:58, with the reason. The model file was not changed | `panels.js` `chance` |
| – | The ApexOptionsLatest README said two features were off by default | Corrected to on by default for a live start | `README_snapshot.md` |

## 3 · Tests

**Final code, whole suite, one start-to-finish run in ten parallel groups:**

| Python | Passed | Failed | Skipped | Expected failures | Unexpected passes |
|---|---:|---:|---:|---:|---:|
| Normal `py -3.13` | 3,657 | 2 | 8 | 3 | 1 |
| Launcher's `.venv` (fastapi 0.168.4, starlette 1.11.2, numpy 2.5.5, pandas 3.1.2, uvicorn 0.58.0) | 3,657 | 2 | 8 | 3 | 1 |

The code was identical at the start and end of both runs. The browser tests ran in both.

**The two failures**
1. `test_revprob_7dec.py`: the "−10% first" chance is off by 4.17 points against a limit of 4. This is audit finding 12. It is real and was left failing.
2. `test_delivery268.py::test_early_image_exit_retries_once_without_image`: fails under full parallel load. It passed in 1.4 seconds in the same test order on a quiet machine. The likely cause is its own 10-second wait running out.

**The eight skips** are in `test_wp5.py` and need the `httpx2` package, which is not installed.

**New regression tests.** Each was run against the old code and failed there:
- `test_studies253.py`: pause rule, catch-up after a missed day, retired study
- `test_round253.py`: approval on a faulty day
- `test_learning254.py`: losing or never-trading test version, sealed returns
- `test_count_leads_1jan.py`: unpriced Pullback trade. On the old code this stopped on a missing module in the trimmed copy, so its failure there proves nothing
- `learning254.cjs`: call and put conflict, live exits
- `resume273.cjs`: outage length
- `sale_line_25dec.cjs`: 2 ms, 300 ms and changed-price cases
- `ui188_glance.cjs`: late-day chance

**Existing tests changed because the rule changed**
- `sale265.cjs`: 6 missing-sale faults instead of 4, because the two live-book copies now follow the live sale.
- `paper260.cjs`: 6 sales instead of 4, and no "Contract identity changed" faults, because both copies have already left by then. That fault now has its own test in `learning254.cjs`.
- `loader265.cjs`, `learning254.cjs`: the new identity.
- `test_studies253.py`: the old expectation that a changed study stays blocked.
- `test_evolution257.py`, `test_recovery273.py`, `test_learning254.py`: made-up records now include a trade count.

## 4 · Mistakes made on the way

- The first version of N5 also wrote its timestamp at the market close. `test_eight_observer233.py` caught it, and it was fixed before the final runs.
- The first commit contained a 148 MB graph file and GitHub refused it. The commit had not been pushed, so it was undone locally and remade with the compressed copy. Let `graphify update .` finish before running `big_files.py pack`.
- The observer's prepared start-up image was not rebuilt with the repairs. It was rebuilt for build `5836a546` while this handover was being written, and the recorder finds it. Without it the observer would still start, but more slowly.

## 5 · What to challenge

These are the weakest points of Claude's own repairs.

1. **Lost controls.** A pause also clears open comparison cases. A later signal may then have no matching control. The day counts, but one missing pair still makes the whole 30-signal result inconclusive.
2. **Pauses without an `fbBreak` row.** `finish.broken` can be higher than the number of `fbBreak` rows. Such a pause is reported but no longer removes the day. Check that no open signal can be affected without a row.
3. **An old approval.** If a rule change is approved on a faulty day and the next days run the old rules, the approval still applies when the approved rules appear later.
4. **50 ms.** The limit comes from arrival times on three recorded days. It has not been seen live.
5. **E5 coverage.** The live-book copies were checked with generated trades only, not with a real Opening range profit-lock exit.

## 6 · Still open

| Priority | Item | Note |
|---|---|---|
| Monday | Observer delay in a live session (finding 6) | Needs `worker.log` |
| Open | The "−10% first" chance (finding 12) | Do not loosen the limit. Nightly fits reuse nearly all the same rows, so they are not independent evidence |
| Open | The entry study starts only after a clean day that also has both 60 and 180 second prices | May delay the first signal |
| Open | One missed order removes that book's whole day | Left alone, because relaxing it could flatter results |
| Open | Snapshot temporary files can pile up on disks without file IDs | Not this PC |
| Open | Feed, gateway and Node versions are not in the identity | Covered by the freeze |
| Open | `insight-extremes.js` is loaded by the observer but is not in the identity | Found while writing this. It is fed the finished reading and saved in the snapshot. Check that it cannot affect a study. Covered by the freeze |
| P2 | All ten books start with the same change; second-block correction is stricter than needed | Needs the owner's agreement before the next block |
| P2 | Dashboard: show both decision dates, and "too early" for the first five sessions | |
| P3 | Cheaper entries, and options that do not move | New paper comparison needed |

The appendix ends with 18 questions. Claude's repairs make some of them historical, but the owner has not seen answers to any.

## 7 · Frozen from Monday 09:15 to the close of the block

A change to any of these can end or split the evidence:
- **Observer:** `apex/session_evidence.cjs` and the modules it loads from `apex/static`: `insight-levels`, `insight-stocks`, `insight-flows`, `insight-model`, `insight-research`, `insight-extremes`, `entry253`, `exit253`, `studies253`, `accounts254`, `learning254`, `sr-paper`, `sr-history`, `sr-level-books`, `premium-lab`, `discovery234`, `forward234`, `execution234`
- **Decision logic:** `challenge254.py`, `evolution_model257.py`, `evolution_learning.py`, `evolution_studies.py`, `evolution_round.py`, `evolution.py`, `evolution_accounts.py`, `evolution_sr.py`, `evolution_evidence.py`, `opportunity234.py`
- **Trading mark:** `config.py`, `engine_main.py`, `greeks.py`, `rounds.py`, `register.json`, `pool.json`, `params.json`, `reenter_v1.json`, and every Python file in `engine`, `quant` and `predict`
- **Runtime:** the Node version, feed and gateway

`insight-model.js` and `insight-research.js` also draw the screen, so even a display fix in them costs evidence. If a fault in a frozen file would make the evidence wrong, tell the owner what it is and what the repair costs, and wait.

Documents, tests and research folders are not frozen.

## 8 · Rules that bind any further work

Doc 271 section 6 still applies in full. The owner's five decisions of 2 January also stand:
1. Keep both checks against both accounts, A and A0.
2. Keep eight full-depth dates, and show progress plus a projection.
3. Exclude the affected day only, and protect finalized outcomes.
4. Unpriced results are inconclusive, with no replacement signals.
5. Keep the multiple-book luck check.

## 9 · Check on Monday 4 January, after 15:45

1. `data/evidence/worker.log`: number of starts, how long each took, rejected old updates, and the slowest update against the 8-second limit. On 1 January 66.5% of updates took at least 40 ms and the worst took 4.9 seconds.
2. `decisions-2027-01-04.jsonl`: ends with `finish`, no `fbBreak` at 15:30. Note pauses, and whether any cut a signal.
3. `evolution-2027-01-04.jsonl`: ends with `finish`, size against the reader's limits of 48 MB and 50,000 rows, and any `resumed` rows.
4. Evening review: it ran, the day is counted, and the next plan exists.
5. Live-book copies: each copy's exit against the live trade's exit, for every trade.
6. The live profit figure: how often it turned grey while a trade was held, if the records allow it.
7. Losses first: trades, losses and net for the live account.

One day proves nothing about profit.

---

## Appendix · Claude's audit of Document 273, as given in chat

This is the audit before the repairs. Statuses and line numbers describe commit `9e82c8e0`. Use sections 2 and 6 above for what is fixed now.

**How it was done:** ten reviewers worked separately, then I rechecked the serious findings in the code and your trade records myself. No application, test, replay or benchmark was run.

- **File changes:** the project's own graphify hook wrote small tracking files under `graphify-out/cache/hook_sessions/`. Nothing else changed.
- **Recorded market files:** one reviewer read the timestamps of three recorded days to count screen dropouts. No trades were re-run.

### Section 1: Executive verdict

| Question | Answer |
|---|---|
| 1. Did ChatGPT complete Doc 272? | Mostly. The work is real and mostly honest, but some repairs stop short. |
| 2–4. My twelve findings | **7 fixed, 3 partly fixed, 2 still open** |
| 5. New faults introduced | **5**: two high, three medium |
| 6. Your five decisions | 1, 2 and 5 followed. 3 and 4 followed only in part. |
| 7. Ready for Monday? | **Paper trading: yes**, no live trading code changed. **The 20-session experiment: not in this exact version.** |
| 8. Reason to expect better profit? | **No.** Nothing here changes a live trade. |
| 9. Can evolution produce a better live system? | It can nominate a rule. Only you, by approving a code change, can make it live. |
| 10. Would I freeze this revision? | **No.** Make one short batch of repairs before Monday's open, run the full tests once, then freeze. |

**The three things that matter most**

1. **The large live profit figure will keep dropping to LAST BID.** ChatGPT fixed a rare cause and left the main one.
2. **The 30-signal entry study would not have had one usable day in the last six.** It may never start.
3. **A losing book can still reach "Owner review".** The check asks whether the changed version did better than the original, not whether it made money.

#### Your five decisions

| Decision | Result |
|---|---|
| 1. Check against both A and A0 | **Followed.** Every profit and harm check uses both, and I found no bypass. A missing account removes the date; it never helps a pass. |
| 2. Eight full-depth dates, with progress and projection | **Followed.** The formula is right. The projection is unreliable early: after one session it can only say 0 or 20. |
| 3. Exclude only the interrupted day | **Partly.** A rule change or one missed evening review can still end the 30-signal study. |
| 4. Inconclusive, no replacements | **Partly.** Correct in the entry study and the two leads. The separate Pullback check (`research/loss30/count_checks.py:64`) still replaces unpriced trades. |
| 5. Luck check across books | **Followed.** The maths is right and the method is reasonable but strict. |

**How hard Decision 1 is:** the record has 4 winners of 20% or more in 26 trades, or about 13 per 20 sessions. Losing any one of them fails a candidate.

| Chance of missing each big winner | Passes one block | Passes both blocks |
|---|---:|---:|
| 1% | 88% | 77% |
| 5% | 51% | 26% |
| 10% | 25% | 6.5% |

Keep your instruction, but have the report show failures against A separately from failures against A0.

### Section 2: Claim ledger

| ChatGPT's claim | Finding | Verdict |
|---|---|---|
| 13 losses in 26 trades, ₹52,295.84, and every daily row | I recomputed it from the trade records | **Verified** |
| Less the three best winners, −₹12,560.04 | Correct arithmetic | **Verified** |
| Live trading files unchanged | No difference in the engine, rules, config, feed or gateway files | **Verified** |
| 87 and 51 paths, 51 identical files | Counts and contents match | **Verified** (local copies only) |
| Build `69b5fab1`, method `99bb30c4…` | Rebuilt independently | **Verified** |
| 148 receipts sealed | All match | **Verified** for later changes, not for original authenticity |
| Restart recovery | Cash is restored exactly and no sale is invented, but the day is still lost | **Partly verified** |
| The reported outage "can overstate downtime" | It can also understate it (N5) | **Incorrect** |
| 19 eligible sessions after a bad first day | Correct in both systems | **Verified** |
| One wait per direction and expiry | Works, including at exactly 180 seconds | **Verified**, with a side effect (N4) |
| First 30 fixed before pricing | Correct in the studies changed | **Verified** |
| "Earlier enrolments survive" | False after a missed evening review (N1) | **Partly verified** |
| An interruption skips only that session | Omits that all six recorded days would have been skipped | **Misleading** |
| LAST BID flicker reproduced and fixed | A made-up case was fixed; the main cause remains | **Misleading** |
| ₹13,061.970281 for 130, so 65 is right | Exact | **Verified** |
| 1 January delay table | Right except 68.68%, which should be 68.67% | **Verified** |
| Method identity repaired | True for the funded trial, not for the entry study | **Partly verified** |
| 7.8125% fails, 3.90625% passes | Exact | **Verified** |
| "Positive without the best day" | It is the difference that is positive, not the account | **Misleading** |
| 3,072 tests reconciled | Exact, but never one complete run of the final code | **Partly verified** |
| 12 widths and six views checked | The saved run took 0.64 seconds and did not open a browser | **Unproven** |
| 1,110 events, 270 buys, 54 misses, 48 delayed sales | No saved output found | **Unproven** |
| Wait for the "next independent nightly fit" | The fits reuse nearly all the same data, and three have already failed | **Misleading** |
| Effect on live speed | Needs a live session | **Cannot be verified under the restrictions** |

### Section 3: The original twelve findings

| # | Finding | Severity | What changed | What remains | Status |
|---|---|---|---|---|---|
| 1 | Restart loses Evolution | High | Saved balances, sealed record, unknown outcomes | The day still earns no credit | **Partly fixed** |
| 2 | Wrong round baseline | High | Baseline waits for a valid day | N3 | **Fixed** |
| 3 | Same move counted at several strikes | Medium | One wait per side and expiry | N4 | **Fixed** |
| 4 | First 30 never settles | Medium | Membership fixed before pricing | The separate Pullback check | **Fixed** |
| 5 | Snapshot ownership | Medium | Exact file checks | Unusual file systems untested | **Fixed** for this PC |
| 6 | Observer delay | High | Nothing; left open honestly | Monday's measurement | **Open** |
| 7 | LAST BID flicker | Medium | Keeps an identical estimate longer | The main cause | **Partly fixed** |
| 8 | Whole-lot rounding | Low | Unrounded comparison | None found in 594,399 calculated cases | **Fixed** |
| 9 | Comparisons without controls | Medium | Verified old code is now required | Each compares one module, not the whole | **Fixed** |
| 10 | Unsealed receipts | Medium | 148 files sealed | Cannot prove the original experiments | **Fixed** as far as possible |
| 11 | Method identity | Medium | Observer file added | Entry study and one input file omitted | **Partly fixed** |
| 12 | 10% fall estimate | Medium | Nothing; left failing honestly | See E7 | **Open** |

**Is the observer genuinely recoverable?** Its records are; the day is not. After one restart during the session, the night review throws the whole day out. The dashboard gives a general "incomplete" reason first and hides the restart times in a folded list.

**The restart questions, in short**
- Cash is restored exactly and cannot be spent twice.
- No signal is counted twice, no sale is invented and no loss disappears from the record.
- Unfinished trades are marked unknown.
- All accounts, including the book branches, are restored the same way.
- A failed restore cannot affect a later day.
- Weak points: the outage length (N5), and counts of earlier failed readings, which reset on restart.

### Section 4: Defects

#### New in Doc 273

**N1. HIGH: one missed evening review breaks the catch-up**
- **Where:** `publish`, `apex/conductor/evolution.py:768-774`, with `apex/conductor/scorecard.py:1037-1055`
```python
raise ValueError("Cannot change a sealed entry study by rerunning the review.")
```
- **Sequence:** Monday's review is missed. On Tuesday the program saves Tuesday, fills in Monday, then redoes Tuesday. If Monday added an excluded day, a start date or a signal, Tuesday's totals change and the program refuses.
- **Result:** the review stays pending and the next morning starts without a plan. If the entry study had already started, it is marked interrupted permanently.
- **Repair:** on a catch-up, compare only that day's own facts and let running totals update.
- **Test:** miss one day, recover it, and confirm both days survive.
- **Before Monday?** Before the first missed review. It can be fixed without ending the trial.

**N2. HIGH: the entry study now needs a perfect day to start**
- **Where:** `close_studies`, `apex/conductor/evolution_studies.py:376`; `apex/static/entry253.js:151-168`
```python
if (report["clean"] and not proof and op.get("starts")==1 ...
```
- **Evidence:** all six recorded days had mid-session data pauses. Even 1 January had two, at 10:45 and 13:33.
- **Fairness:** before Doc 273, one bad day after the start killed the study outright, so skipping is better. But requiring a perfect day to begin is new, and Doc 273 does not say how rare such days are. I also missed this when I repaired the 15:30 close on 2 January.
- **Repair (your choice):** void only signals whose window touches a pause, or keep the strict rule and show "N sessions, 0 usable".
- **Test:** one 20-second pause with no signal open.
- **Before Monday?** Decide before any results exist. Changing the observer code later ends the block.

**N3. MEDIUM: a rule change recorded on a bad day is lost**
- **Where:** `assess`, `apex/conductor/evolution_round.py:464-474`
```python
if problem is not None: defects.append(problem)
elif rec.get("rebaseline") and baseline not in (None, mark):
```
- **Sequence:** you approve a rule change, but that day's record has a gap. The approval is skipped and every later day counts as drift.
- **Repair:** carry the approval to the first valid day.
- **Test:** a bad day 2, then 18 valid days under the new rule.
- **Before Monday?** No. It can be fixed without ending the trial.

**N4. MEDIUM: the new wait can hide a call-and-put conflict**
- **Where:** `rank`, `apex/static/learning254.js:506-518`
```js
if(t-(last.get(d.expiry+'/'+d.rr)??-Infinity)<180){decline(z,'cooldown');continue;}
```
- **Sequence:** a call is accepted. Five seconds later a call and a put both qualify. The call is dropped as waiting, so the put looks unopposed.
- **Repair:** check for conflict before applying the wait.
- **Test:** exactly that sequence.
- **Before Monday?** Preferably. Fixing it later ends the block.

**N5. MEDIUM: an outage can be shown as shorter than it was**
- **Where:** `open254`, `apex/session_evidence.cjs:563-565`
```js
previous?.at>row.at?previous.at:row.at
```
- **Sequence:** Evolution stops at 10:00 while the observer keeps running. A restart at 14:00 then reports an outage of seconds, not four hours.
- **Result:** wrong information only. The day is still excluded.
- **Repair:** save Evolution's own last good time.
- **Test:** fail one save, continue, restart.
- **Before Monday?** Preferably, for the same reason as N4.

#### Older faults that Doc 273 did not catch

**E1. HIGH, display only: the live profit figure still drops out**
- **Where:** `tickExit`, `apex/static/insight-research.js:1690`. The same rule is at `insight-model.js:928` and `live-card.js:129`.
```js
if(stamp+.00005<tick.revised ...) return reject('Awaiting new depth')
```
- **Sequence:** the new order book arrives about two thousandths of a second before the matching price. The book is rejected as older, and the figure turns grey for about 1.6 seconds.
- **Size:** estimated from arrival times on 30 December to 1 January, about four dropouts a minute and 11% to 15% of holding time. Doc 273's repair would have helped twice in 16 trades.
- **Repair:** accept a book up to 50 thousandths of a second older, only when its best prices equal the quote. That would cut the time to about 0.5%.
- **Test:** book 2 ms early must stay live; 300 ms early must not.
- **Before Monday?** Yes, if your complaint is to be called fixed.

**E2. MEDIUM: a losing book can qualify**
- **Where:** `_book_choices`, `apex/conductor/evolution_learning.py:421-422`
```python
adjusted<=5 and sum(diff)>max(diff) and losses<=0
```
- **Demonstration:** the original loses ₹100 on each of eight days and the test version never trades. The test version passes. This goes against your rule about not reducing trades to look better.
- **Repair:** require the test account itself to be profitable, and show trades before and after.
- **Test:** exactly that case must fail.
- **Before Monday?** Preferably. Fixing it later ends the block.

**E3. MEDIUM: version checks miss some inputs**
- **Where:** `apex/session_evidence.cjs:771-790`
```js
for(const name of ['entry253','exit253','studies253'])
```
- **Gap:** `sr-history.js` feeds two of the ten tested books but is not checked. The entry study does not check the observer file. The feed, gateway and Node version are not compared between days.
- **Repair:** add them to the identity. **Test:** change each one and expect a new identity.
- **Before Monday?** Not if everything under `apex/` is frozen.

**E4. MEDIUM: the entry study has no way to restart**
- **Where:** `close_studies`, `apex/conductor/evolution_studies.py:351-355`
```python
if proof and before < 30: broken = True
```
- **Result:** one morning without a plan, or any method change, ends it permanently.
- **Repair:** exclude a morning without a plan, and open a new numbered study after a method change.
- **Test:** 29 signals, one such day, then a clean day.
- **Before Monday?** No.

**E5. MEDIUM: the Opening range experiment uses the wrong exits**
- **Where:** `addBranch`, `apex/static/learning254.js:151-163`
```js
variants[book+'_'+v]={entries:true,includePair:false, ...
```
- **Result:** it tests the +20 / −10 / 30-minute exits. Your live Opening range uses its profit lock, which closed 5 of its 7 trades. A pass would not show an improvement to the live book.
- **Repair:** use the live exits. **Test:** the unchanged version must match the live book.
- **Before Monday?** Preferably.

**E6. MEDIUM: partial results show while the trial is meant to be sealed**
- **Where:** `_groups`, `apex/conductor/evolution_learning.py:490-515`
```python
if len(priced)>=12: detail += f" Mean after charges ..."
```
- **Result:** setup returns appear mid-trial. The challengers' daily results also show on another screen.
- **Repair:** hide them until release, or change the wording. **Test:** no return figure mid-block.
- **Before Monday?** No; it does not affect the automatic decision.

**E7. MEDIUM, display only: the win and loss chances are too high after 15:00**
- **Where:** `research/reprice7dec/grid_build.py:20`; `apex/engine/revprob.py:33`
```python
HOLD, LAST, BIG = 1800, 22380, 10 ** 9
```
- **Result:** the panel always assumes 30 minutes remain. After 15:00, a 10% fall came first 21.7% of the time, against 47.9% with a full 30 minutes.
- **Repair:** use the real minutes left, or show nothing. Keep the 4-point limit. **Test:** check short and full windows separately.
- **Before Monday?** No. It does not affect trades.

**Lower priority**
- The Pullback check replaces unpriced trades (Decision 4).
- One missed order removes a book's whole day.
- Snapshot temporary files could pile up on an unusual file system.
- The GitHub copy's README wrongly says the 24 comparisons are off by default.

### Section 5: Statistical criticism

**The method is appropriate as a simple guard, but it will miss most modest improvements.** Each figure below is the corrected chance of luck; 5% or less passes.

| Days that differ | No losing day | One equal losing day | Two | Three |
|---:|---:|---:|---:|---:|
| 7 | 7.81% | 62.5% | 100% | 100% |
| **8** | **3.91%** | 35.2% | 100% | 100% |
| 10 | 0.98% | 10.7% | 54.7% | 100% |
| 12 | 0.24% | **3.17%** | 19.3% | 73.0% |
| 15 | 0.03% | 0.49% | **3.69%** | 17.6% |
| 18 | under 0.01% | 0.07% | 0.66% | **3.77%** |

At exactly eight days, one losing day of any size fails. Chance of finding a real improvement, from simulation with assumed trade patterns:

| Improvement | Passes first block | Passes both |
|---|---:|---:|
| Good, affecting half the days | 20% | 4% |
| Very strong, affecting half the days | 59% | 35% |
| Strong loss filter, two trades a day | 45% | 20% |

- **Assumptions:** even swings either way are not strictly true for these trades. For rules that skip trades, the real error was up to about four times the nominal figure per block, but still under 0.05% across both blocks.
- **Independence:** days are fairly separate because cash resets. Zero-difference days are handled properly, and one huge winner cannot carry a pass.
- **Confirmation:** it uses fresh dates. One favourable market lasting 40 sessions could still pass both blocks.
- **Repeated testing:** lifetime error is not controlled, but it is small.
- **Your priority on losses:** the count of losing trades is a firm check for books. Money lost and losing days are not.
- **Alternatives:** more complex models would add little with 8 to 20 points. The practical gain is to correct the second block only for books that actually qualified. That roughly doubles the chance for a good rule, at a small rise in error.

### Section 6: Testing and evidence integrity

**The count is honest; the description is incomplete.** I accept 3,067 ordinary passes, 1 unexpected pass, 3 expected failures, 1 failure and no remaining skips.

- **Not one run:** 2,907 of the 3,072 latest results came from runs started before the last application edit at 20:58:42. Only 165 came from runs started after it. Most do not touch the two late files, and the main direct tests were rerun. At least three that do were not.
- **Replaced results:** three failures and eight skips were replaced by later passes. All were justified and disclosed.
- **Missing or double-counted tests:** none.
- **Different libraries:** tests ran on your normal Python. `ApexOptions.cmd` uses newer versions, for example FastAPI 0.168.4 against the tested 0.136.3. A friend's fresh install would run on an untested set.
- **Changed tests:** I found none weakened.

| Changed tests | Classification |
|---|---|
| `test_plan19`, `test_wp5` | Legitimate correction of a faulty test |
| `handoff254`, `books269`, `test_round253`, `test_count_leads_1jan` | Necessary adaptation, and stronger |
| `test_evolution257`, `test_learning254`, `test_page_scripts`, `observer187`, `loader265` | Necessary adaptation |
| `test_studies253`, `test_challenge254`, `test_recovery273`, `test_audit273` and the other new or extended scripts | Stronger coverage |
| `parity258` | Insufficient evidence; no saved run |

- **₹5,000 case:** legitimate. The old boundary has its own test showing old behaviour against new. It covers A0 only.
- **Gateway:** from the code, this is a test-client timing problem. Connection slots are released on every path I traced.

**Demonstrated:** the arithmetic, the restored balances and the old-against-new comparisons. **Inferred:** live behaviour, browser layout and that the final code passes as a whole.

### Section 7: Performance and reliability

- **What the table measures:** time the observer spent handling each update on 1 January. It is not market delay, engine delay or missed ticks. The worst was 4,869 ms.
- **Monday is the first real run.** There is no Evolution or entry-study journal from any live day.
- **Extra work added:** one saved balance and one checksum per group of events, roughly 9 to 15 MB a day by estimate. The reader's limit is 48 MB.
- **"Engine code unchanged" does not prove unchanged speed.** The observer cannot block the engine directly and runs at lower priority, but they share memory, disk, heat and power limits.
- **If the observer stalls:** it can hold up the recorder for up to 8 seconds. Only the newest state survives.

| Stage | Complete record guaranteed? |
|---|---|
| Exchange ticks, received packets, engine calculations | No guarantee established |
| Published states | No, latest only |
| Observer readings | No, but losses are counted (about 99.96% received on 1 January) |
| Journal observations | No, sampled by design |
| Dashboard delivery and screen updates | No, latest only |

### Section 8: Evolution readiness

**The record, verified to the paisa**

| Measure | Value |
|---|---:|
| Losses / trades | 13 / 26 |
| Gross profit / gross loss | ₹173,104.57 / ₹120,808.73 |
| Profit factor | 1.43 |
| Average win / average loss | ₹13,315.74 / ₹9,292.98 |
| Median trade | −₹964.55 |
| Largest loss | ₹13,687.83 |
| Worst fall within a day | ₹46,968.26 on 31 December |
| Pullback | 11 losses in 19, +₹7,893.81 |
| Opening range | 2 losses in 7, +₹44,402.03 |
| Full displayed depth on both sides | 6 trades, +₹19,724.77 |

- **Not proof of an edge:** the likely range for six such days runs from about −₹75,600 to +₹149,500. One day, 29 December, made 69% of the total.
- **No fill is real.** Of the 52 buys and sells, 28 priced the whole order at the best quote. On 17 of those, the displayed quantity was smaller than the order.
- **Losers that were first in profit:** five had been up 5% or more, and none reached 10%. Most losses were poor entries, not surrendered winners.

**Where learning can stall**

| Stage | Problem |
|---|---|
| Recording | Only 1 January passes both the no-restart and complete-record checks. Many earlier restarts came in clusters that look like development work, so this should improve. |
| Entry study | May never start (N2), and can end permanently (N1, E4) |
| Comparison | Any method change ends the 20-session block |
| Ten experiments | All ten start with the same change, "protect profit" |
| 24 shadow books | They test three rules and lead to no decision |
| Live change | No code path exists; it needs your approval |

If 75% of days are clean, the chance of reaching 15 in 20 is 62%. At 90% it is 99%.

**What it can and cannot learn**
- **Tests:** one fixed profit-protection rule, and skipping some weak setups.
- **Measures but never acts on:** cheaper entry prices and options that do not move.
- **Partly:** poor entry against poor exit, execution losses, market conditions, and seller covering or pressure (by rough stand-ins).
- **Cannot:** invent a new entry style, or explain why a particular trade turned into a loss.

**If every session is eligible and nothing changes**

| Sessions | Around | What you could realistically have |
|---:|---|---|
| 20 | 1 February | First verdict on B, C and D. "No change" is most likely. |
| 40 | 1 March | Earliest confirmed recommendation for you to approve |
| 60 | 1 April | One more first-stage test |
| 120 | 1 July | All five changes tried once per book |

**Dashboard:** it answers "is there enough evidence?" and "what is blocking it?". It partly explains what is being tested and why. It does not show which books are improving or worsening, or when a decision is due. Fewer losses against fewer trades appears only at release, and only for B, C and D. I would add the two dates above, trade counts before and after, and "too early" in place of a projection for the first five sessions.

### Section 9: Recommended corrections

I found no fault that endangers Monday's paper trading. P0 therefore means "before the experiment is frozen".

| Priority | Change | Benefit | Risk | How to check |
|---|---|---|---|---|
| **P0** | Decide and apply the usable-day rule (N2) | The study can start | Low if done before results | One pause with no open signal |
| **P0** | Missed-review catch-up (N1) | One bad evening stays one bad evening | Low | Miss and recover a day |
| **P0** | Require real profit (E2) | No losing book qualifies | Low; stricter | Never-trading case fails |
| **P0** | Live profit figure (E1) | Settles your repeated complaint | Medium; must not show old prices | 2 ms and 300 ms cases on the card |
| **P0** | One full test run on the finished code | Proves the version you freeze | None to trading | Record the commit at start and end |
| **P1** | N4, N5, E3, E5 in the same batch | Later fixes would end the block | Low to medium | Tests in Section 4 |
| **P1** | N3, E4, E6, Pullback check, README | Cleaner evidence | Low | Tests in Section 4 |
| **P1** | Test the launcher's library versions | Safer for friends' installs | Low | Full run in that setup |
| **P2** | Different changes across the ten books; a fairer second-block correction | More learning per block | Changes the experiment | Agree before the next block |
| **P3** | Act on cheaper entries and non-moving options | Aims directly at losses | Needs fresh evidence | New paper comparison |

### Section 10: Scorecard

| Category | Score | Main deduction |
|---|---:|---|
| Production implementation | 74 | Five new faults |
| Restart recovery | 72 | Day still lost; outage can be understated |
| Accounting accuracy | 95 | Boundary not followed through to sale |
| Statistical validity | 70 | Losing book can pass; weak detection not stated |
| Evidence integrity | 82 | Version gaps; partial results visible |
| Test quality | 83 | Live card and catch-up not tested end to end |
| Test reporting honesty | 82 | No single final run; browser claim unsupported |
| Performance protection | 75 | No live proof; honestly left open |
| UI accuracy and usefulness | 58 | Main flicker remains; no decision date |
| Evolution capability | 42 | Narrow, slow, and no route to a live change |
| Compliance with your instructions | 84 | Decisions 3 and 4 uneven |
| Fresh-install readiness | 76 | Untested versions; wrong README |
| Documentation accuracy | 80 | Useful facts left out |
| Overall production readiness | 70 | Trading fine; experiment not ready to freeze |

### Section 11: What ChatGPT deserves credit for

- The restart repair never invents a sale, a price or a balance.
- The baseline repair is simple and correct.
- The affordability fix is exact, and its changed test is open about what changed.
- Old-against-new comparisons can no longer pass without the real old code.
- The 10% fall test was left failing, not loosened.
- Losses come first in the report, and its limits are mostly stated.

**Corrections to my own earlier work**
- I said all seven comparison tools could pass without comparing. At least one already refused, and two used a different reference.
- My earlier clean-day odds were too harsh on ordinary data gaps. In the funded trial, those now cost only the affected trades.
- I kept the strict pause rule in my 2 January repair without telling you it would reject every recent day.

### Section 12: Questions for ChatGPT

1. How many of the last six sessions did you expect to qualify for the entry study, and why was that not stated?
2. What happens to Tuesday's record when Monday's review is filled in late?
3. Why can a book that never trades pass against a losing original?
4. Did you measure how often your LAST BID repair would act during a real trade?
5. Why is a book that arrives 2 ms before its matching price treated as out of date?
6. Why is conflict checked after the wait, not before?
7. How can the reported outage only be overstated if the snapshot does not prove Evolution was running?
8. Why does the entry study not check the observer file, when you agreed that omission mattered?
9. Why is `sr-history.js` missing from the identity?
10. Why does the Opening range experiment not use the live book's exits?
11. Where is the saved output for 12 widths and six views?
12. Where is the saved output for the 1,110 events and 270 buys?
13. Which tests ran entirely against commit `9e82c8e0`?
14. Why were the launcher's library versions not tested?
15. Why call the next nightly fit independent when it reuses nearly all the same rows?
16. Why do setup returns appear during a sealed comparison?
17. Why do all ten books start with the same change?
18. What exact steps would turn a confirmed result into a live improvement?
