import heapq
from collections import deque
import matplotlib.animation as animation
import matplotlib.patches as patches
import matplotlib.pyplot as plt

GRIDS = [
    """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################""",
    """#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################""",
    """#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################""",
]


def parse_grid(raw_grid):
    lines = raw_grid.strip().splitlines()
    dots, robots, shelters = set(), set(), set()
    for y, row in enumerate(lines):
        for x, ch in enumerate(row):
            if ch != "#":
                dots.add((x, y))
            if ch == "@":
                robots.add((x, y))
            elif ch == "S":
                shelters.add((x, y))
    return lines, frozenset(robots), frozenset(shelters), dots


def bfs_for_distances(shelters, dots):
    dists = {s: 0 for s in shelters}
    queue = deque(shelters)
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            nxt = (x + dx, y + dy)
            if nxt in dots and nxt not in dists:
                dists[nxt] = dists[(x, y)] + 1
                queue.append(nxt)
    return dists


def get_neighbors_with_dir(state, dots):
    dirs = [
        ("UP", (0, -1)),
        ("DOWN", (0, 1)),
        ("LEFT", (-1, 0)),
        ("RIGHT", (1, 0)),
    ]
    results = []
    for label, (dx, dy) in dirs:
        moved = frozenset(
            (x + dx, y + dy) if (x + dx, y + dy) in dots else (x, y)
            for x, y in state
        )
        results.append((label, moved))
    return results


def astar_with_trace(start, end, dots):
    dists = bfs_for_distances(end, dots)
    heuristic = lambda s: max(dists[pt] for pt in s)

    counter = 0
    pq = [(heuristic(start), 0, counter, start)]
    best_g = {start: 0}
    parent = {start: (None, "START")}

    while pq:
        f, g, _, current = heapq.heappop(pq)
        if current == end:
            trace = []
            curr = end
            while curr is not None:
                prev, move_label = parent[curr]
                trace.append((curr, move_label, best_g[curr], heuristic(curr)))
                curr = prev
            return list(reversed(trace)), len(best_g)

        if g > best_g.get(current, float("inf")):
            continue

        for move_label, neighbor in get_neighbors_with_dir(current, dots):
            new_g = g + 1
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                parent[neighbor] = (current, move_label)
                counter += 1
                heapq.heappush(
                    pq, (new_g + heuristic(neighbor), new_g, counter, neighbor)
                )
    return [], 0


def draw_shelter_icon(ax, x, py):
    """Draws a crisp vector house/shelter icon inside cell (x, py)."""
    base = patches.Rectangle(
        (x + 0.22, py + 0.14),
        0.56,
        0.38,
        facecolor="#1b4332",
        edgecolor="#40c057",
        lw=1.4,
        zorder=3,
    )
    ax.add_patch(base)

    roof = patches.Polygon(
        [[x + 0.12, py + 0.50], [x + 0.50, py + 0.84], [x + 0.88, py + 0.50]],
        closed=True,
        facecolor="#2b8a3e",
        edgecolor="#69db7c",
        lw=1.4,
        zorder=3,
    )
    ax.add_patch(roof)

    door = patches.Rectangle(
        (x + 0.42, py + 0.14),
        0.16,
        0.22,
        facecolor="#b2f2bb",
        lw=0,
        zorder=3.1,
    )
    ax.add_patch(door)


def draw_robot_icon(ax, x, py, on_shelter=False):
    """Draws a crisp vector robot head icon inside cell (x, py)."""
    body_color = "#40c057" if on_shelter else "#ff6b6b"
    edge_color = "#ffffff" if on_shelter else "#ffe3e3"

    ax.plot(
        [x + 0.50, x + 0.50],
        [py + 0.72, py + 0.86],
        color=edge_color,
        lw=1.5,
        zorder=4,
    )
    tip = patches.Circle(
        (x + 0.50, py + 0.88),
        0.055,
        facecolor="#ffd43b",
        edgecolor=edge_color,
        lw=0.8,
        zorder=4.2,
    )
    ax.add_patch(tip)

    left_ear = patches.Rectangle(
        (x + 0.14, py + 0.36),
        0.07,
        0.20,
        facecolor="#adb5bd",
        edgecolor=edge_color,
        lw=0.8,
        zorder=3.9,
    )
    right_ear = patches.Rectangle(
        (x + 0.79, py + 0.36),
        0.07,
        0.20,
        facecolor="#adb5bd",
        edgecolor=edge_color,
        lw=0.8,
        zorder=3.9,
    )
    ax.add_patch(left_ear)
    ax.add_patch(right_ear)

    head = patches.FancyBboxPatch(
        (x + 0.22, py + 0.20),
        0.56,
        0.50,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        facecolor=body_color,
        edgecolor=edge_color,
        lw=1.5,
        zorder=4,
    )
    ax.add_patch(head)

    visor = patches.FancyBboxPatch(
        (x + 0.27, py + 0.36),
        0.46,
        0.20,
        boxstyle="round,pad=0.01,rounding_size=0.06",
        facecolor="#1a1d24",
        lw=0,
        zorder=4.1,
    )
    ax.add_patch(visor)

    left_eye = patches.Circle(
        (x + 0.38, py + 0.46), 0.048, facecolor="#ffffff", zorder=4.2
    )
    right_eye = patches.Circle(
        (x + 0.62, py + 0.46), 0.048, facecolor="#ffffff", zorder=4.2
    )
    ax.add_patch(left_eye)
    ax.add_patch(right_eye)

    ax.plot(
        [x + 0.36, x + 0.64],
        [py + 0.27, py + 0.27],
        color="#1a1d24",
        lw=1.4,
        zorder=4.1,
    )


def draw_dpad(ax, active_dir, is_solved=False):
    """Draws a D-pad controller showing which command is broadcast to the robots."""
    ax.clear()
    ax.set_xlim(0, 3)
    ax.set_ylim(-0.35, 3.55)
    ax.set_aspect("equal")
    ax.axis("off")

    housing = patches.FancyBboxPatch(
        (0.15, 0.25),
        2.7,
        2.7,
        boxstyle="round,pad=0.05,rounding_size=0.35",
        facecolor="#1a1e24",
        edgecolor="#343a40",
        lw=1.8,
    )
    ax.add_patch(housing)

    hub = patches.Rectangle(
        (1.12, 1.22), 0.76, 0.76, facecolor="#2b303a", edgecolor="#495057", lw=1
    )
    ax.add_patch(hub)

    buttons = [
        (
            "UP",
            (1.12, 1.98),
            0.76,
            0.78,
            [[1.50, 2.58], [1.28, 2.22], [1.72, 2.22]],
        ),
        (
            "DOWN",
            (1.12, 0.44),
            0.76,
            0.78,
            [[1.50, 0.62], [1.28, 0.98], [1.72, 0.98]],
        ),
        (
            "LEFT",
            (0.34, 1.22),
            0.78,
            0.76,
            [[0.52, 1.60], [0.88, 1.38], [0.88, 1.82]],
        ),
        (
            "RIGHT",
            (1.88, 1.22),
            0.78,
            0.76,
            [[2.48, 1.60], [2.12, 1.38], [2.12, 1.82]],
        ),
    ]

    for label, (bx, by), bw, bh, tri_pts in buttons:
        is_active = active_dir == label
        if is_solved:
            btn_face = "#2b8a3e"
            btn_edge = "#69db7c"
            arrow_color = "#ffffff"
        elif is_active:
            btn_face = "#f59f00"
            btn_edge = "#fff3bf"
            arrow_color = "#121417"
        else:
            btn_face = "#2b303a"
            btn_edge = "#495057"
            arrow_color = "#6c757d"

        pad = patches.FancyBboxPatch(
            (bx, by),
            bw,
            bh,
            boxstyle="round,pad=0.01,rounding_size=0.12",
            facecolor=btn_face,
            edgecolor=btn_edge,
            lw=2.0 if is_active else 1.0,
            zorder=2,
        )
        ax.add_patch(pad)

        arrow = patches.Polygon(
            tri_pts, closed=True, facecolor=arrow_color, lw=0, zorder=3
        )
        ax.add_patch(arrow)

    ax.text(
        1.5,
        3.32,
        "BROADCAST COMMAND",
        color="#adb5bd",
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
    )
    cmd_text = "ALL SHELTERED" if is_solved else active_dir
    cmd_color = (
        "#69db7c"
        if is_solved
        else ("#ffd43b" if active_dir != "START" else "#868e96")
    )
    ax.text(
        1.5,
        -0.12,
        cmd_text,
        color=cmd_color,
        ha="center",
        va="center",
        fontsize=11.5,
        fontweight="bold",
    )


def render_mp4(raw_grid, out_file="astar_robots.mp4", fps=4):
    lines, start, end, dots = parse_grid(raw_grid)
    trace, states_visited = astar_with_trace(start, end, dots)

    # Hold the final solved state for exactly 3 seconds (fps * 3 frames)
    frames = trace + [trace[-1]] * (fps * 3)

    height = len(lines)
    width = len(lines[0])
    dists = bfs_for_distances(end, dots)
    max_dist = max(dists.values())

    # 5.4 in x 6.75 in at 200 DPI = exact 1080 x 1350 px (4:5 aspect ratio)
    fig = plt.figure(figsize=(5.4, 6.75), dpi=200)
    fig.patch.set_facecolor("#121417")

    gs = fig.add_gridspec(
        2,
        1,
        height_ratios=[3.1, 2.1],
        left=0.04,
        right=0.96,
        top=0.87,
        bottom=0.05,
        hspace=0.08,
    )
    ax_grid = fig.add_subplot(gs[0])
    ax_dpad = fig.add_subplot(gs[1])

    def draw_frame(idx):
        ax_grid.clear()
        state, move_label, g, h = frames[idx]
        is_solved = state == end

        ax_grid.set_xlim(0, width)
        ax_grid.set_ylim(0, height)
        ax_grid.set_aspect("equal")
        ax_grid.axis("off")

        for y, row in enumerate(lines):
            py = height - 1 - y
            for x, ch in enumerate(row):
                if ch == "#":
                    rect = patches.Rectangle((x, py), 1, 1, facecolor="#262b33", lw=0)
                    ax_grid.add_patch(rect)
                else:
                    norm = dists[(x, y)] / max(max_dist, 1)
                    floor_color = plt.cm.Blues(0.15 + 0.35 * norm)
                    rect = patches.Rectangle(
                        (x, py),
                        1,
                        1,
                        facecolor=floor_color,
                        edgecolor="#1c2026",
                        lw=0.6,
                    )
                    ax_grid.add_patch(rect)

        for sx, sy in end:
            draw_shelter_icon(ax_grid, sx, height - 1 - sy)

        for rx, ry in state:
            draw_robot_icon(ax_grid, rx, height - 1 - ry, on_shelter=(rx, ry) in end)

        draw_dpad(ax_dpad, move_label, is_solved=is_solved)

        status = "SOLVED!" if is_solved else f"Step {g} / {len(trace)-1}"
#        fig.suptitle(
#            f"A* Multi-Robot Pathfinding  •  {status}  Heuristic h = {h}   |  "
#            f"States Explored: {states_visited}",
#            color="#f1f3f5",
#            fontsize=12,
#            fontweight="bold",
#            y=0.95,
#        )

    anim = animation.FuncAnimation(
        fig, draw_frame, frames=len(frames), interval=1000 // fps
    )

    writer = animation.FFMpegWriter(
        fps=fps,
        codec="libx264",
        bitrate=2500,
        extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    anim.save(out_file, writer=writer, dpi=200)
    plt.close(fig)
    print(
        f"Saved {out_file} (1080x1350, {len(trace)-1} moves + 3s hold,"
        f" {states_visited} A* states)"
    )


if __name__ == "__main__":
    for i, grid in enumerate(GRIDS, start=1):
        render_mp4(grid, out_file=f"grid_{i}.mp4", fps=4)
