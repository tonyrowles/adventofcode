import argparse
import re

class Solution:
  filename_real_input = 'real_input.txt'
  filename_test_input = 'test_input.txt'
  
  @staticmethod
  def get_nums(string: str) -> list[int]:
    return list(map(int, re.findall(r'[-+]?\d+', string)))
  
  def __init__(self, test=False):
    self.filename = self.filename_test_input if test else self.filename_real_input
    self.file = open(self.filename,'r').read()
    self.lines = ['obbvb','rrbbyy'] if test else [self.file.splitlines()[0],self.file.splitlines()[0]] # different test inputs for parts 1 and 2
    
  def part1(self):
    # roygbv
    # 012345

    # 14454
    #   x x
    program = self.lines[0]
    key = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    program_nums = [key[p] for p in program]
    
    pos = 0
    laps = 0
    for num in program_nums:
      if num <= pos:
        laps += 1
      pos = num
    
    return laps*6 + pos
  
  def part2(self):
    orig_program = self.lines[1]
    sort = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    sorted_nums = [sort[p] for p in orig_program]
    sorted_nums.sort(reverse=True)
    program_nums = [0 if n == 6 else n for n in sorted_nums] # easier than writing a custom sort comparator

    # get distance for optimal program
    key = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    pos = 0
    laps = 0
    for num in program_nums:
      if num <= pos:
        laps += 1
      pos = num
    
    return laps*6 + pos

    print(self.lines[1])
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
