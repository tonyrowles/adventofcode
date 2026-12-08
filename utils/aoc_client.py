import json
import os 
import time
import requests
import importlib.util
import pyperclip
import shutil

from datetime import datetime, timezone

from pathlib import Path
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel
from bs4 import BeautifulSoup
from contextlib import contextmanager

console = Console()

@contextmanager
def pushd(path: Path):
    """Equivalent Python to temporarly `cd`"""
    old = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)

class AocClient:
    BASE_URL = "https://adventofcode.com"
    SESSION_FILE = Path(".aoc_session")
    LEADERBOARD_FILE = Path(".aoc_leaderboard")
    CACHE_DIR = Path(".aoc_cache")
    # The site asks that private leaderboard JSON be fetched at most once every 15 minutes.
    LEADERBOARD_MAX_AGE = 15 * 60
    USER_AGENT = "AocClient/1.0 (+https://github.com/tonyrowles/adventofcode)"

    def __init__(self, session_token: str):
        self.session = requests.Session()
        self.session.cookies.set("session", session_token)
        self.session.headers.update({
            "User-Agent": self.USER_AGENT,
            "X-AocClient": "AocClient-Python"
        })
        self.session_token = session_token

    # ===========================================================
    #                   LOGIN + TOKEN CACHE
    # ===========================================================
    @classmethod
    def load(cls):
        if cls.SESSION_FILE.exists():
            token = cls.SESSION_FILE.read_text().strip()
            return cls(token)

        console.print(Panel(
            "[bold cyan]AdventOfCode – first login[/bold cyan]\n"
            "Please input your session token (will be store/modifiable at file '.aoc_session' at any time).\n"
            "To get your session token : \n"
            "1. Go to AOC official website ([yellow]https://adventofcode.com/[/yellow]) and login to your personnal account \n"
            "2. Inspect the webpage using your browser (e.g Firefox, Google)\n"
            "3. Go to section 'Network', then refresh the page\n"
            "4. Check the first 'GET' item and the argument 'Cookie' (must be the pattern :[yellow]session=<your_session_token>[/yellow])",
            title="🔑 Session token"
        ))
        token = Prompt.ask("Session token", password=True)
        cls.SESSION_FILE.write_text(token)
        return cls(token)
    
    def collect_day(self, year: int, day: int,
                    template_solution="utils/solution.py"):
        """
        Collect day puzzle data :
        - README.md (puzzle)
        - test_input.txt (exemples)
        - real_input.txt
        - template solution
        """
        console.rule(f"[bold green]Collect Day {day} – {year}")

        # Puzzles unlock at midnight US Eastern (05:00 UTC); don't hit the site before then.
        unlock = datetime(year, 12, day, 5, tzinfo=timezone.utc)
        if datetime.now(timezone.utc) < unlock:
            raise RuntimeError(f"Day {day} of {year} unlocks at {unlock.astimezone():%Y-%m-%d %H:%M %Z}")

        dest_day = Path(f"problems/{year}/day_{day}")
        dest_day.mkdir(parents=True, exist_ok=True)

        # Collecting again (e.g. after part 1, to get part 2's text) refreshes the
        # README and leaves the inputs and your solution alone.
        soup = self._fetch_puzzle_html(year, day)
        article = soup.find("article", class_="day-desc")

        # ---------------- README.md ----------------
        readme_path = dest_day / "README.md"
        self._write_readme(soup, readme_path)

        # ---------------- Test Input ----------------
        test_input_path = dest_day / "test_input.txt"
        if not test_input_path.exists():
            self._extract_test_input(article, test_input_path)

        # ---------------- Real Input ----------------
        real_input_path = dest_day / "real_input.txt"
        if not real_input_path.exists():
            self._fetch_real_input(year, day, real_input_path)

        # ---------------- Solution template ----------------
        solution_path = dest_day / "solution.py"
        if not solution_path.exists():
            shutil.copy(template_solution, solution_path)

        # ---------------- Notes ----------------
        notes_path = dest_day / "notes.md"
        if not notes_path.exists():
            notes_path.write_text(
                f"# Day {day} notes\n\n"
                "<!-- Rough thoughts while solving: what you tried, what broke, what clicked.\n"
                "     Committed with your solution; the summary on the site is drafted from it. -->\n\n"
            )

        console.print("[bold green]✔ Collect done !\n")

    # ===========================================================
    #                     FETCH HTML & INPUTS
    # ===========================================================
    def _fetch_puzzle_html(self, year, day):
        url = f"{self.BASE_URL}/{year}/day/{day}"
        r = self.session.get(url)
        r.raise_for_status()
        return BeautifulSoup(r.text, "html.parser")

    def _fetch_real_input(self, year, day, dest):
        url = f"{self.BASE_URL}/{year}/day/{day}/input"
        r = self.session.get(url)
        if r.status_code == 400:
            raise RuntimeError("The session token is invalid. Please check the validity of your session token in the file '.aoc_session'")
        r.raise_for_status()
        dest.write_text(r.text.strip())
        console.print(f"[green]Real input →[/green] {dest}")

    # ===========================================================
    #                     README GENERATION
    # ===========================================================
    def _write_readme(self, soup, dest):
        title = soup.select_one(".day-desc h2")
        title = title.get_text(strip=True) if title else ""

        with dest.open("w", encoding="utf-8") as f:
            f.write(f"# {title}\n\n")

            # One article per part; part 2 appears once part 1 is solved.
            for i, article in enumerate(soup.find_all("article", class_="day-desc")):
                if i > 0:
                    f.write("## Part Two\n\n")
                for sec in article:
                    if sec.name == "p":
                        f.write(sec.get_text() + "\n\n")
                    elif sec.name == "pre":
                        f.write("```text\n")
                        f.write(sec.get_text().rstrip() + "\n")
                        f.write("```\n\n")
                    elif sec.name in ("ul", "ol"):
                        # Lists often hold the rules (button types, instruction forms).
                        for n, li in enumerate(sec.find_all("li", recursive=False), 1):
                            bullet = f"{n}." if sec.name == "ol" else "-"
                            f.write(f"{bullet} {' '.join(li.get_text().split())}\n")
                        f.write("\n")

        console.print(f"[green]README →[/green] {dest}")

    # ===========================================================
    #                     TEST INPUT EXTRACTION
    # ===========================================================
    def _extract_test_input(self, article, dest):
        for p in article.find_all("p"):
            if "example" in p.get_text().lower():
                pre = p.find_next_sibling("pre")
                if pre:
                    dest.write_text(pre.get_text().strip())
                    console.print(f"[green]Test input →[/green] {dest}")
                    return

        console.print("[red] [WARNING] No test input found[/red]")

    # ===========================================================
    #                   STAR TIMESTAMPS
    # ===========================================================
    def fetch_stars(self, year: int) -> dict[int, dict[int, int]]:
        """
        When each star was earned, from your private leaderboard's JSON:
        {day: {part: unix_seconds}}. Cached for 15 minutes.
        """
        board = self._leaderboard_id()
        cache = self.CACHE_DIR / f"leaderboard_{year}.json"
        if cache.exists() and time.time() - cache.stat().st_mtime < self.LEADERBOARD_MAX_AGE:
            data = json.loads(cache.read_text())
        else:
            r = self.session.get(f"{self.BASE_URL}/{year}/leaderboard/private/view/{board}.json")
            if r.status_code in (302, 400, 401, 403) or not r.headers.get("content-type", "").startswith("application/json"):
                raise RuntimeError(
                    "Couldn't read the leaderboard. Check the session token in '.aoc_session' "
                    f"and the leaderboard ID in '{self.LEADERBOARD_FILE}'."
                )
            r.raise_for_status()
            data = r.json()
            self.CACHE_DIR.mkdir(exist_ok=True)
            cache.write_text(json.dumps(data))

        me = data["members"].get(str(data["owner_id"]))
        if me is None:
            raise RuntimeError("Leaderboard has no entry for its owner")
        return {
            int(day): {int(part): info["get_star_ts"] for part, info in parts.items()}
            for day, parts in me["completion_day_level"].items()
        }

    def _leaderboard_id(self) -> str:
        if self.LEADERBOARD_FILE.exists():
            return self.LEADERBOARD_FILE.read_text().strip()
        console.print(Panel(
            "Your own private leaderboard records when you earned each star.\n"
            "Open [yellow]https://adventofcode.com/leaderboard/private[/yellow], create your leaderboard if you\n"
            "haven't, and click [yellow][View][/yellow]. The number at the end of that URL is the ID.",
            title="🏆 Leaderboard ID"
        ))
        board = Prompt.ask("Leaderboard ID").strip()
        self.LEADERBOARD_FILE.write_text(board)
        return board

    @staticmethod
    def run_solution(year: int, day: int, part: int, test: bool,
                     copy_to_clipboard: bool = True):

        sol_dir = Path(f"problems/{year}/day_{day}")
        sol_file = "solution.py"

        full_path = sol_dir / sol_file
        if not full_path.exists():
            raise FileNotFoundError(f"{full_path} not found")

        # Move online to solution directory
        with pushd(sol_dir):
          
            spec = importlib.util.spec_from_file_location("solution", sol_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            Solution = module.Solution
            instance = Solution(test=test)

            result = instance.part1() if part == 1 else instance.part2()
        
        console.print(f"[bold yellow] Year :{year}\n Day :{day} \n Part :{part}[/bold yellow]")
        console.print(f"[bold yellow] Output : {result} [/bold yellow]")

        if copy_to_clipboard:
            try:
                pyperclip.copy(str(result))
                console.print("[green]Result copied in clipboard ✔[/green]")
            except Exception:
                console.print("[yellow]Clipboard not available[/yellow]")

        return result
