# 276 · Prompt for ChatGPT

Paste everything below the line.

---

You are continuing work on ApexOptions, my NIFTY weekly options paper-trading system, in `D:\ApexOptions`. Read `docs/275_HANDOVER_TO_CHATGPT_03JAN.md` first. It holds Claude's audit of your Doc 273, every repair Claude has since made, the test results, what is still open and what is frozen.

**My goal.** The least number of losses first, then decent profit every day. The current step is a clean 20-session test that starts on Monday 4 January 2027. Nothing in Doc 275 is proof of better profit, so do not present it as such.

**Part 1: check Claude's repairs, before Monday 09:15**

Work read-only. Trust the local files over GitHub and over any document.
1. Check `git status`, the current commit and the files named in Doc 275 section 2.
2. For each repair (N1–N5, E1–E7, the Pullback check and the README), say whether it is correct, incomplete or wrong, with file and line. Trace both the JavaScript and the Python reader where both changed.
3. Press hardest on Doc 275 section 5, where Claude lists the weakest points.
4. Check that the changed tests were not weakened, and that no live trading rule changed.

If you find a fault that would make Monday's evidence wrong, tell me in plain words: what happens, how you proved it, the smallest repair and its risk. Do not edit until I say yes. If you find none, say so and leave the code alone. Do not improve anything else before Monday.

If I approve a repair, write a test that fails first, run the tests that cover it, then the whole `tests` folder once on the finished code. Let `graphify update .` finish, rebuild the observer image with `py -3.13 -B -m apex.observer_prepare`, then run `big_files.py pack`, commit and push to both repositories. All of it must be finished before 09:15 on Monday.

**Part 2: answer the audit**

Answer the 18 questions at the end of the appendix in Doc 275, briefly and directly. Where you were wrong, say so. Where Claude is wrong, show the evidence. If a saved test output does not exist, say that it does not exist.

**Part 3: after Monday's close**

After 15:45, go through Doc 275 section 9 and report what happened, losses first. Do not draw any conclusion about profit from one day.

**Part 4: plan the next block, on paper only**

Write a short proposal for after this block closes:
- a different change for each book, in place of the same "protect profit" change for all ten
- a fairer luck correction for the second block
- one new paper comparison aimed at poor entries, since most losses were poor entries and not surrendered winners

For each, give the exact rule, what would prove it wrong, how many sessions it needs and the chance it finds a real improvement. Add no code for these until I agree.

**Limits**
- From Monday 09:15 until the block closes, do not edit any file listed in Doc 275 section 7. If a serious fault appears, tell me what the repair would cost and wait.
- Keep both live books, all-in sizing, entries, exits, hours and capital. My five decisions in Doc 275 section 8 stand.
- No real orders, no credentials, no historical replays, and no starting or stopping the live engine, feed or gateway. Never open the `secrets` folder.
- From 09:15 to 15:45 on trading days, only light read-only checks.
- Leave the failing chance test as it is. Do not loosen its limit.
- Do not rewrite older evidence files or their hashes.

**How to report**

Save Parts 1 and 2 as one document, `docs/277_` followed by a short name. Save Part 3 and Part 4 as the next numbers. Say what you ran, what you only read and what you could not check. Commit the documents and push them to both repositories, as Doc 271 section 6 describes. Then tell me in plain language: what is right, what is wrong, and whether anything needs my decision before Monday.
