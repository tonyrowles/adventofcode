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
    
  def part1(self):
    grid = []
    min_x, min_y, max_x, max_y = (1, 1, len(self.lines[0]), len(self.lines))   
    block_row = "".join('#' for n in range(max_x+2))
    grid.append(block_row)
    for line in self.lines:
      grid.append("#" + line + "#")
    grid.append(block_row)

    for y, row in enumerate(grid):
      if (y < min_y or y > max_y):
        continue
      for x, sym in enumerate(row):
        if (x < min_x or x > max_x):
          continue

        
        pass

    pass
  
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
