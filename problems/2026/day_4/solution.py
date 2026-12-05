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
    
  @staticmethod
  def get_chars(line):
    chars = []
    for c in line:
      if c != '?':
        chars.append(c)

    return set(chars)

  @staticmethod
  def is_valid(instrs, line):
    test = True
    length = len(instrs)
    for n in range(len(line)):
      ch = instrs[n % length]
      if line[n] == '?' or line[n] == ch:
        continue
      else:
        test = False

    return test

  def part1(self):
    total = 0
    for line in self.lines:
      chars = self.get_chars(line)
      if chars == set():
        total += 1
        continue
      print("testing: " + line)
      for n in range(1,len(line)):
        found = False
        for test in itertools.product(chars, repeat=n):
          if self.is_valid(test, line):
            found = True
            break
        if found == True:
          total += n
          break
      if found == False:
        total += len(line)
      print(total)
    return total
  
  def find_code(self, code, barcode, n):
    for n, char in enumerate(barcode[n:]):
      if char != '?':
        code += char
        if self.is_valid(code, barcode):
          return len(code)
        else:
          return self.find_code(code, barcode, n)
      else:
        for c in "brygov":
          return self.find_code(code+c, barcode, n)

  def part2(self):
    total = 0
    barcode = "".join(self.lines)
    #chars = self.get_chars(barcode)
    
    return self.find_code("", barcode, 0)


if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
