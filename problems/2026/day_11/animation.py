"""Animates day 11 part 2: walking a small program backwards from 2026 as ranges.

uv run animation.py [OUT.mp4] [FONT_DIR]

FONT_DIR is a folder with the IBM Plex Mono .woff files (node_modules/@fontsource/ibm-plex-mono/files
in the site repo). Without it, the text uses matplotlib's DejaVu Sans Mono. Needs ffmpeg.
"""
import subprocess, sys
from itertools import combinations
import matplotlib
from PIL import Image, ImageDraw, ImageFont

PROGRAM = """acc = 4064 - acc if acc > 2034
acc = 4040 - acc
acc = 4044 - acc if acc < 2026
acc = acc + 2
acc = acc + -5 if acc > 2032
acc = acc + 2 if acc < 2030
acc = acc + -1 if acc > 2030
acc = acc + -4 if acc > 2029""".splitlines()
TARGET, FPS, SS = 2026, 30, 2
W, H, TOP, GAP, BAR = 1080, 1350, 222, 127, 42
OUT = sys.argv[1] if len(sys.argv) > 1 else 'ranges.mp4'
FONTS = sys.argv[2] if len(sys.argv) > 2 else None
BG, TRACK, INK, MUTED = (18, 20, 23), (36, 41, 49), (241, 243, 245), (134, 142, 150)
RAN, SKIP, DONE, CUT, MISS = (245, 159, 0), (77, 171, 247), (105, 219, 124), (255, 212, 59), (255, 107, 107)

def font(size, weight=500):
  if FONTS: path = f'{FONTS}/ibm-plex-mono-latin-{weight}-normal.woff'
  else: path = f"{matplotlib.get_data_path()}/fonts/ttf/DejaVuSansMono{'-Bold' if weight >= 600 else ''}.ttf"
  return ImageFont.truetype(path, size * SS)
F_TITLE, F_CODE, F_CODE_B, F_SMALL = font(40, 600), font(33), font(33, 600), font(30)

def parse(line):
  w = line.split()
  kind, x = ('+', int(w[4])) if w[2] == 'acc' else ('-', int(w[2]))
  return (kind, x, w[7], int(w[8])) if len(w) > 5 else (kind, x, None, None)
OPS = [parse(l) for l in PROGRAM]
N = len(OPS)

def runs(op, v): return op[2] is None or (v < op[3] if op[2] == '<' else v > op[3])
def apply(op, v): return v if not runs(op, v) else v + op[1] if op[0] == '+' else op[1] - v
def undo(op, v): return v - op[1] if op[0] == '+' else op[1] - v
def merge(rs):
  out = []
  for l, h in sorted(rs):
    if out and l <= out[-1][1] + 1: out[-1] = (out[-1][0], max(h, out[-1][1]))
    else: out.append((l, h))
  return out
def trim(rs, op, ran):
  if op[2] is None: return rs if ran else []
  keep_low = (op[2] == '<') == ran
  y = op[3] + (0 if op[2] == '<' else 1)          # first value on the high side
  cut = [(l, min(h, y - 1)) if keep_low else (max(l, y), h) for l, h in rs]
  return [(l, h) for l, h in cut if l <= h]

STATES = [None] * N + [[(TARGET, TARGET)]]
for i in range(N - 1, -1, -1):
  rs, op = STATES[i + 1], OPS[i]
  undone = [tuple(sorted((undo(op, l), undo(op, h)))) for l, h in rs]
  STATES[i] = merge(trim(undone, op, True) + (trim(rs, op, False) if op[2] else []))

def final(v):
  for op in OPS: v = apply(op, v)
  return v
size = lambda rs: sum(h - l + 1 for l, h in rs)
brute = [v for v in range(-10000, 14000) if final(v) == TARGET]
assert brute == [v for l, h in STATES[0] for v in range(l, h + 1)]

# The axis has to hold the untrimmed copies too.
ends = [v for s in STATES for r in s for v in r]
for i in range(N): ends += [undo(OPS[i], v) for r in STATES[i + 1] for v in r]
LO, HI = min(ends) - 1, max(ends) + 1
PX = (W - 80) / (HI - LO + 1)
X = lambda v: 40 + (v - LO + .5) * PX            # center of a value's cell
Y = lambda row: TOP + row * GAP

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))
def mix(a, b, t): return tuple(round(p + (q - p) * t) for p, q in zip(a, b))

class Frame:
  def __init__(self):
    self.im = Image.new('RGB', (W * SS, H * SS), BG); self.d = ImageDraw.Draw(self.im)
  def rect(self, x0, y0, x1, y1, c, r=5):
    if x1 - x0 >= 1: self.d.rounded_rectangle([v * SS for v in (x0, y0, x1, y1)], min(r, (x1 - x0) / 2) * SS, fill=c)
  def bar(self, a, b, y0, y1, c):
    a, b = min(a, b), max(a, b)
    self.rect(a - PX / 2 + 1, y0, b + PX / 2 - 1, y1, c)
  def text(self, x, y, s, f, c, anchor='lm', halo=0):
    self.d.text((x * SS, y * SS), s, font=f, fill=c, anchor=anchor, stroke_width=halo * SS, stroke_fill=BG)
  def line(self, pts, c, w): self.d.line([(x * SS, y * SS) for x, y in pts], fill=c, width=round(w * SS), joint='curve')
  def dot(self, x, y, r, c): self.d.ellipse([v * SS for v in (x - r, y - r, x + r, y + r)], fill=c, outline=BG, width=2 * SS)

def code(f, i, lit):
  """Program line i, sitting between rows i and i+1. The condition's number matches the cut line."""
  y = Y(i) + GAP / 2
  s = PROGRAM[i]; c = mix(MUTED, INK, lit)
  if lit < .5 or OPS[i][2] is None: f.text(40, y, s, F_CODE, c); return
  head, num = s.rsplit(' ', 1)
  f.text(40, y, head + ' ', F_CODE, c)
  f.text(40 + F_CODE.getlength(head + ' ') / SS, y, num, F_CODE_B, mix(c, CUT, lit))

def base(title, done, lit=None, amt=0, dim=0):
  f = Frame()
  f.text(40, 52, title, F_TITLE, INK)
  for row in range(N + 1): f.rect(40, Y(row) - BAR / 2, W - 40, Y(row) + BAR / 2, TRACK)
  for row in range(done, N + 1):
    for l, h in STATES[row]: f.bar(X(l), X(h), Y(row) - BAR / 2, Y(row) + BAR / 2, mix(DONE, TRACK, dim))
  for i in range(N): code(f, i, amt if i == lit else 0)
  return f

def count(f, rs):
  n, r = size(rs), len(rs)
  f.text(40, 110, f'{n} value{"s" * (n > 1)} in {r} range{"s" * (r > 1)}', F_SMALL, DONE)
def legend(f, t=1):
  f.rect(40, 1301, 64, 1325, RAN); f.text(76, 1313, 'line ran', F_SMALL, INK)
  f.rect(270, 1301, 294, 1325, SKIP); f.text(306, 1313, 'line skipped', F_SMALL, INK)

def step(i, t):
  """One backwards step. t runs 0..1; rise, undo, cut, settle."""
  op, rs = OPS[i], STATES[i + 1]; cond = op[2] is not None
  a, b, c, d, e = (.12, .30, .56, .68, .86) if cond else (.15, .45, .85, .86, .87)
  f = base('Walking back from 2026', i + 1, i, seg(t, 0, .08)); count(f, STATES[i] if t > .95 else rs); legend(f)
  rise, move, cut, gone, settle = seg(t, a, b), seg(t, b, c), seg(t, c, c + .06), seg(t, d, e), seg(t, e, .97)
  if t < a: return f
  cy = Y(i + 1) + (Y(i) - Y(i + 1)) * rise
  top, bot = cy - BAR / 2, cy + BAR / 2; mid = (top + bot) / 2
  def copies(ran, y0, y1, col):
    col = mix(mix(DONE, col, rise), DONE, settle)
    if ran: pos = [(X(l) + (X(undo(op, l)) - X(l)) * move, X(h) + (X(undo(op, h)) - X(h)) * move) for l, h in rs]
    else: pos = [(X(l), X(h)) for l, h in rs]
    if gone < 1:
      for p, q in pos: f.bar(p, q, y0, y1, mix(col, TRACK, gone))
    if gone > 0:
      src = [tuple(sorted((undo(op, l), undo(op, h)))) for l, h in rs] if ran else rs
      for l, h in trim(src, op, ran): f.bar(X(l), X(h), y0, y1, col)
  if cond:
    if settle > 0: # survivors grow to full height and join up
      copies(True, top, mid - 1 + (bot - mid + 1) * settle, RAN)
      copies(False, mid + 1 - (mid + 1 - top) * settle, bot, SKIP)
    else:
      copies(True, top, mid - 1, RAN); copies(False, mid + 1, bot, SKIP)
    if settle > .5:
      for l, h in STATES[i]: f.bar(X(l), X(h), bot - BAR * settle, bot, mix(RAN, DONE, settle) if settle < 1 else DONE)
    if cut > 0 and settle < .5:
      x = X(op[3]) + (-PX / 2 if op[2] == '<' else PX / 2)
      y = Y(i) - 33
      while y < Y(i) + 33 * (2 * cut - 1):
        f.line([(x, y), (x, min(y + 8, Y(i) + 33))], mix(CUT, TRACK, settle * 2), 4); y += 13
  else: copies(True, top, bot, RAN)
  return f

def pick():
  """Three starting values from different ranges, plus one from a gap that misses visibly."""
  r = STATES[0]
  def path(v):
    out = [v]
    for op in OPS: out.append(apply(op, out[-1]))
    return out
  # The three whose paths stay furthest apart for longest.
  starts = [(l + h) // 2 for l, h in r]
  apart = lambda vs: sum(min(abs(a - b), 6) for p, q in combinations(map(path, vs), 2) for a, b in zip(p, q))
  good = max((c for c in combinations(starts, 3) if min(b - a for a, b in zip(c, c[1:])) > 5), key=apart)
  gaps = [v for v in range(r[0][0], r[-1][1]) if final(v) != TARGET and min(abs(v - g) for g in good) > 4]
  def inside(v):
    for op in OPS:
      v = apply(op, v)
      if not LO <= v <= HI: return False
    return True
  bad = max(filter(inside, gaps), key=lambda v: abs(final(v) - TARGET))
  return [(v, INK) for v in good] + [(bad, MISS)]

PICKS = pick()
def drop(t):
  f = base('Running it forwards', 0, dim=.45); count(f, STATES[0])
  prog = t * N
  for v, col in sorted(PICKS, key=lambda p: p[1] == INK):
    f.text(X(v), Y(0) - 43, str(v), F_SMALL, col, 'mm')
    pts, cur = [(X(v), Y(0))], v
    for i, op in enumerate(OPS):
      if prog <= i: break
      nxt = apply(op, cur); k = ease(min(1, prog - i))
      pts.append((X(cur) + (X(nxt) - X(cur)) * k, Y(i) + GAP * k)); cur = nxt
    if len(pts) > 1: f.line(pts, col, 4)
    f.dot(*pts[-1], 12, col)
    if t >= 1:
      miss = final(PICKS[-1][0]); left = cur < TARGET or (cur == TARGET and miss > TARGET)
      f.text(X(cur) + (PX if left else -PX) * .6, Y(N) + 47, str(cur), F_SMALL, DONE if cur == TARGET else MISS, 'rm' if left else 'lm')
  for i in range(N): f.text(40, Y(i) + GAP / 2, PROGRAM[i], F_CODE, MUTED, halo=5)
  return f

def timeline():
  for k in range(int(.9 * FPS)):
    f = base('Walking back from 2026', N); count(f, STATES[N]); legend(f); yield f
  for i in range(N - 1, -1, -1):
    n = int(FPS * (1.3 if OPS[i][2] is None else 3.0 if i == N - 1 else 2.0))
    for k in range(n): yield step(i, (k + 1) / n)
  for k in range(int(.7 * FPS)):
    f = base('Walking back from 2026', 0); count(f, STATES[0]); legend(f); yield f
  for k in range(int(.5 * FPS)): yield drop(0)
  n = int(3.2 * FPS)
  for k in range(n): yield drop((k + 1) / n)
  for k in range(int(2.5 * FPS)): yield drop(1)

if __name__ == '__main__':
  print('states', [(len(s), size(s)) for s in STATES], 'axis', LO, HI, 'picks', [(v, final(v)) for v, _ in PICKS])
  ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-an', '-c:v', 'libx264', '-crf', '20', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
  n = 0
  for f in timeline():
    ff.stdin.write(f.im.resize((W, H), Image.LANCZOS).tobytes()); n += 1
  ff.stdin.close(); assert ff.wait() == 0
  print(n / FPS, 'seconds')
