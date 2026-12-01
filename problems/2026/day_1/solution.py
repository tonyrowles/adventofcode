import argparse
import re, math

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
    ids = {}
    for ln in self.lines:
      cur = ids.get(ln, 0)
      ids[ln] = cur + 1

    sort = list(sorted(ids.items(), key=lambda item: item[1], reverse=True))
    counts = [int(x[0]) for x in sort[:3]]
    return math.prod(counts)
    
    pass
  
  def part2(self):
    ids = {}
    for ln in self.lines:
      cur = ids.get(ln, 0)
      ids[ln] = cur + 1

    sort = list(sorted(ids.items(), key=lambda item: item[1], reverse=False))
    counts = [int(x[0]) for x in sort[:3]]
    return math.prod(counts)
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
