import argparse
import re
import itertools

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

  def is_square(self, points: list) -> bool:
    if len(set(points)) < 4: return False
    coords = []
    for p in points:
      coords.append(p[0])
      coords.append(p[1])
    
    return len(set(coords)) == 2

  def part1(self):
    # #...#   (0,0)    (5,0)
    # .....
    # .....
    # .....
    # #...#   (0,5)    (5,5)

    x = 0
    y = 0
    pts = []
    for ln in self.lines:
      for ch in ln:
        if ch == '#':
          pts.append((x,y))
        x += 1
      x = 0
      y += 1
    
    count = 0
    for candidate in itertools.combinations_with_replacement(pts, 4):
      if self.is_square(candidate):
        count += 1
        print(candidate)      
    
    return count
  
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
