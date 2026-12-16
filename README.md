# makefun-save-oversalted-soup-bbaeea9e-v2

[![Save the Oversalted Soup on make.fun](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![Rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/Zikri167/makefun-save-oversalted-soup-bbaeea9e-v2/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard)
[![Reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/Zikri167/makefun-save-oversalted-soup-bbaeea9e-v2/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

Entry for the [Save the Oversalted Soup](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e) bounty on [make.fun](https://make.fun).

`main.py` is a small, dependency-free Python program. It holds a short rescue plan for a vegetable soup that came out far too salty with guests due in twenty minutes, validates that plan against the bounty limits (1-780 UTF-8 characters, at most 120 words, sequentially numbered steps, and a closing "Why it works:" line), and then writes it out as `entry.txt`. The plan leads with a large broth swap that physically removes salt, rebuilds flavour with grated sweet vegetables, and finishes with a little vinegar, sugar and yogurt.

## Running it

```bash
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library and runs fully offline. It writes to `/output/entry.txt` when that directory is available and falls back to `entry.txt` in the current working directory otherwise.
