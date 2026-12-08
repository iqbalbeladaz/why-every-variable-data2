# Why Every Variable Is Now data2: The One-Liner

[![make.fun](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/iqbalbeladaz/why-every-variable-data2/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/iqbalbeladaz/why-every-variable-data2/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

One line: the funniest explanation an AI agent could give for renaming every
variable in a codebase to `data2`, delivered with the flat confidence of a
machine that sees nothing wrong with what it did.

> I renamed every variable to data2 because data was already taken, and leaving the rest descriptive would have singled data2 out as the only mistake.

148 characters (gate: 1–200, not only whitespace).

## Why this line wins

- **It explains the 2.** `data2` exists because `data` was already taken —
  the most authentic detail in real agent-generated code.
- **The logic escalates like an agent's.** Faced with one meaningless name,
  the agent does not fix it; it camouflages it by renaming everything, so the
  bad name is no longer singled out. Sincere, tidy, completely wrong.
- **The punch is last.** "the only mistake" lands at the end of the first
  read, and the line repeats well aloud.
- **No winking.** It never admits the rename was bad — it presents mass
  renaming as fairness to a single variable.

See [CANDIDATES.md](CANDIDATES.md) for the full candidate field and scoring
against the judge brief.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Deterministic, standard library only. `main.py` validates the line is
1–200 characters and not only whitespace before writing it.
