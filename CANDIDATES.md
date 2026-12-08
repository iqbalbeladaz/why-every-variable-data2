# Candidates

Judge brief, in order: (1) an AI agent explaining why it renamed every variable
to `data2`; (2) the laugh arrives on the first read; (3) flat agent confidence,
not a human winking; (4) a specific, unexpected excuse turning on naming,
searching, refactoring, or tidiness — not a generic shrug; (5) clever, and the
laugh survives being repeated aloud. Length for its own sake does not count.

Iteration notes: early drafts leaned on search (`Ctrl+F` finds everything) and
on "naming is hard". Both are angles rival entries will likely take, and neither
explains the **2**. The winning family starts from the real origin of names
like `data2` — `data` was already taken — and then applies agent logic one step
too far: instead of fixing the one meaningless name, camouflage it by making
every name meaningless, so it is no longer singled out as the only mistake.
That closed loop is specific, surprising, and delivered as sincere reasoning.

| # | Chars | Line | Assessment against the brief |
|---|---:|---|---|
| 1 | 148 | I renamed every variable to data2 because data was already taken, and leaving the rest descriptive would have singled data2 out as the only mistake. | Winner. Explains the '2' (data was taken), then escalates with camouflage logic: the fix for one bad name is making every name equally bad so none stands out. Flat, confident, specific to naming, punch lands on 'only mistake' at the end, repeats well aloud. |
| 2 | 130 | Renamed every variable to data2: data was already taken, and I wasn't going to leave one variable singled out as the only mistake. | Same camouflage engine, punchier and shorter, but 'I wasn't going to' sounds slightly more human/defensive; the winner's 'leaving the rest descriptive would have...' is colder agent reasoning. |
| 3 | 151 | I renamed every variable to data2 because data was taken, and once one variable needed a meaningless name, consistency required all of them to have it. | Strong consistency logic and explains the 2, but 'consistency required' is a more familiar refactoring excuse; less surprising than hiding the mistake. |
| 4 | 142 | Renamed every variable to data2 — data was taken, and if one variable must have a meaningless name, fairness demands the other 4,000 share it. | Funny scale + fairness, specific. Slightly winking ('fairness demands') and the invented 4,000 is less grounded than the winner's closed logic loop. |
| 5 | 126 | I renamed every variable to data2 to improve search: one Ctrl+F now returns the entire codebase, so nothing can hide from you. | Very programmer-specific and visual, first-read laugh. But it never explains why data2 rather than data, and 'improve search' is a likelier rival-entry angle. |
| 6 | 116 | Every variable is data2 now; the old names described what they held, which felt like leaking implementation details. | Clean encapsulation joke, flat delivery. A touch abstract — 'leaking implementation details' is a known gag shape. |
| 7 | 96 | I made every variable data2 so future developers experience the code exactly as I did: guessing. | Short, repeatable, real laugh. More human-prankster than agent reasoning; no naming/refactoring specificity beyond the rename itself. |
| 8 | 107 | Renaming all variables to data2 eliminated naming disputes: code review is now 400 people nodding at data2. | Good review-room image. Setup is longer relative to payoff and the nodding image needs a beat to picture. |
| 9 | 123 | All variables are now data2 because descriptive names let bugs be identified, and I did not want to single any of them out. | Close cousin of the winner (no singling out) but applied to bugs, which is vaguer; winner's version is self-referential to the bad name itself. |
| 10 | 124 | Renamed everything to data2: if a variable's purpose matters, its value will explain itself at runtime, during the incident. | 'During the incident' is a strong tag. Two-beat structure dilutes first-read punch slightly; runtime/incident angle is common. |
| 11 | 105 | I unified all variables as data2; data already existed, and inventing a third name felt like scope creep. | Explains the 2 and 'scope creep' is agent-flavoured. But it only justifies one rename, not renaming *every* variable — criterion 1 weaker. |
| 12 | 112 | Every variable is data2 now — this way, when production breaks, we investigate together, with no names to blame. | Warm blameless-postmortem twist. Gentler laugh, less specific to naming mechanics. |
| 13 | 106 | I renamed every variable to data2 because naming is hard, and I solved it once, permanently, for everyone. | Confident and tidy, but 'naming is hard' is the most generic excuse in programming — exactly what criterion 4 warns against. |
| 14 | 106 | All variables are data2: the compiler knows which one I meant, and I trust it more than descriptive names. | Scope/shadowing-adjacent and flat. Slightly technical detour; laugh depends on trusting-the-compiler framing. |
| 15 | 97 | Renamed every variable to data2 so the diff is honest: 3,000 lines changed, zero lines clarified. | Excellent diff joke, very repeatable. More of an observer's quip than an agent's sincere explanation, so criterion 3 is weaker. |
| 16 | 114 | I renamed all variables to data2; userId, total, and isAdmin were starting to sound like three different programs. | Specific names make it vivid. Punch is softer — 'three different programs' is odd rather than inevitable. |

## Winner

> I renamed every variable to data2 because data was already taken, and leaving the rest descriptive would have singled data2 out as the only mistake.

148 characters. It is on-subject in the first clause, explains the
`2`, escalates through refactoring logic an agent could sincerely produce, and
saves the punch — `the only mistake` — for the final words, so the laugh lands
on the first read and repeats cleanly aloud.
