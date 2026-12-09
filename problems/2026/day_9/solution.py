import argparse
import re
import networkx as nx

class Solution:
  filename_real_input = 'real_input.txt'
  filename_test_input = 'test_input.txt'
  
  @staticmethod
  def get_nums(string: str) -> list[int]:
    return list(map(int, re.findall(r'[-+]?\d+', string)))
  
  def __init__(self, test=False):
    self.filename = self.filename_test_input if test else self.filename_real_input
    self.file = open(self.filename,'r').read()
    self.lines = self.file.splitlines()
    
  def char(self, pt, grid):
    x, y = pt
    return grid[y][x]

  def print_grid(self, grid):
    for j in grid:
      for i in j:
        print(i, end="")
      print("")

  def infer(self, pt, grid):
    x, y = pt
    U = grid[y-1][x]
    D = grid[y+1][x]
    L = grid[y][x-1]
    R = grid[y][x+1]

    U_pt = (x, y-1)
    D_pt = (x, y+1)
    L_pt = (x-1, y)
    R_pt = (x+1, y)

    openings = set()
    if U in ['.', '|', 'F', '7']:
      openings.add("U")
    if D in ['.', '|', 'L', 'J']:
      openings.add("D")
    if L in ['.', '-', 'L', 'F']:
      openings.add("L")
    if R in ['.', '-', '7', 'J']:
      openings.add("R")
    
    inferred = '.'
    if openings == set(['U', 'D']):
      inferred = '|'
    if openings == set(['L', 'R']):
      inferred = '-'
    if openings == set(['U', 'R']):
      inferred = 'L'
    if openings == set(['U', 'L']):
      inferred = 'J'
    if openings == set(['D', 'R']):
      inferred = 'F'
    if openings == set(['D', 'L']):
      inferred = '7'

    return inferred

  def infer2(self, pt, grid):
    x, y = pt
    U = grid[y-1][x]
    D = grid[y+1][x]
    L = grid[y][x-1]
    R = grid[y][x+1]

    U_pt = (x, y-1)
    D_pt = (x, y+1)
    L_pt = (x-1, y)
    R_pt = (x+1, y)

    openings = set()
    if U in ['|', 'F', '7']:
      openings.add("U")
    if D in ['|', 'L', 'J']:
      openings.add("D")
    if L in ['-', 'L', 'F']:
      openings.add("L")
    if R in ['-', '7', 'J']:
      openings.add("R")
    
    inferred = '.'
    if openings == set(['U', 'D']):
      inferred = '|'
    if openings == set(['L', 'R']):
      inferred = '-'
    if openings == set(['U', 'R']):
      inferred = 'L'
    if openings == set(['U', 'L']):
      inferred = 'J'
    if openings == set(['D', 'R']):
      inferred = 'F'
    if openings == set(['D', 'L']):
      inferred = '7'

    return inferred

  def part1(self):
    grid = []
    min_x, min_y, max_x, max_y = (1, 1, len(self.lines[0]), len(self.lines))   
    block_row = ['#' for n in range(max_x+2)]
    grid.append(block_row)
    for line in self.lines:
      grow = [n for n in line]
      grow.insert(0, '#')
      grow.append('#')
      grid.append(grow)
    grid.append(block_row)

    changed = True
    while changed:
      changed = False
      for y, row in enumerate(grid):
        if (y < min_y or y > max_y):
          continue
        for x, sym in enumerate(row):
          if (x < min_x or x > max_x):
            continue
          current = grid[y][x]
          if current == '.':
            inferred = self.infer((x, y), grid)
            if inferred != current:
              grid[y][x] = inferred
              changed = True
              current = inferred
          if current == '.':
            inferred = self.infer2((x, y), grid)
            if inferred != current:
              grid[y][x] = inferred
              changed = True




    self.print_grid(grid)

    base_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
    total = 0
    
    for y, row in enumerate(grid):
      if (y < min_y or y > max_y):
        continue
      for x, sym in enumerate(row):
        if (x < min_x or x > max_x):
          continue
        if grid[y][x] in base_times.keys():
          pos = 1 + (y-1) + (x-1)*1000
          total += pos * base_times[grid[y][x]]

    return total

  def part2(self):
    
    pass
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
