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
