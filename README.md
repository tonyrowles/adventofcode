# Advent of Code

My [Advent of Code](https://adventofcode.com/) solutions in Python, written by hand without AI assistance. AI-written summaries of how I solved each day are at [tonyrowles.com/aoc](https://tonyrowles.com/aoc/).

Solutions live at `problems/<year>/day_<N>/solution.py`.

## Toolkit

Based on [henriupton99/AdventOfCode](https://github.com/henriupton99/AdventOfCode). Uses [uv](https://docs.astral.sh/uv/).

### Collect a day

```shell
uv run main.py collect -d 1 -y 2026
```

Creates `problems/2026/day_1/` with:

- `README.md`: the puzzle text
- `test_input.txt`: the example from the puzzle
- `real_input.txt`: your puzzle input
- `solution.py`: a template to fill in
- `notes.md`: for rough thoughts while you solve. It's committed with your solution.

The first run asks for your session token: log in at adventofcode.com, open the browser's dev tools, and copy the `session` cookie. It's saved to `.aoc_session`.

After solving part 1, run `collect` again to add part 2 to the README. Existing inputs and your solution are left alone. It won't fetch a puzzle before it unlocks at midnight ET.

The puzzle text and inputs are gitignored: the puzzle's author asks that they not be shared.

### Run a solution

```shell
uv run main.py run -d 1 -y 2026 -p 1 -t true
# -p: part 1 or 2
# -t: true for the test input, false for the real one
```

Prints the answer and copies it to the clipboard.

### Star times

```shell
uv run main.py stars -y 2026          # every day
uv run main.py stars -y 2026 -d 3 --json
```

Reads when you earned each star from your own private leaderboard, in US Eastern time. The first run asks for the leaderboard's ID: open [adventofcode.com/leaderboard/private](https://adventofcode.com/leaderboard/private), create one if you haven't, and take the number at the end of its [View] link. Results are cached for 15 minutes, as the site asks.

## Shortcuts

`./aoc` wraps the commands above and works from any directory once it's on your PATH (`ln -s "$PWD/aoc" ~/.local/bin/aoc`). The day defaults to today's puzzle during December; the year to `AOC_YEAR` or 2026.

```shell
aoc get            # collect today's puzzle
aoc t              # part 1, test input
aoc r              # part 1, real input
aoc t 2            # part 2, test input
aoc save "part 1"  # commit and push today's solution.py and notes.md, then refresh README.md
aoc stars          # when each star was earned
cd "$(aoc cd)"     # go to today's folder
```

Add a day number to target another day: `aoc get 3`, `aoc r 2 3`, `aoc save "part 2" -d 3`.

## Each day

1. `aoc get` once the puzzle unlocks.
2. Solve it, testing with `aoc t` / `aoc r`. Jot what you try in `notes.md`, and `aoc save "part 1"`, `aoc save "part 2"` as you go, so the history shows how the solution changed.
3. Run `/aoc-day N` in Claude Code from the website repo to draft the day's write-up from your code, commits and notes.
