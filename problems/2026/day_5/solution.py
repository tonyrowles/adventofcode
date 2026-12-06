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
    self.lines = self.file.splitlines()
    
  def append(self, a, code):
    return code * 10 + a

  def multiply(self, a, code):
    return code * a

  def divide(self, a, code):
    return code // a

  def replace(self, a, b, code):
    code_str = str(code)
    code_str.replace(str(a), str(b))
    return int(code_str)

  def octal(self, code):
    return int(f"{code:o}")

  def delete(self, code):
    return code // 10

  def part1(self):
    # [9] [*9] [/2] [1->9] [oct] [bksp]
    nums = set()
    button_str = self.lines[0]
    buttons = ["append", "multiply", "divide", "replace", "octal", "delete"]

    for n in range(1,4):
      num = 0
      for press in itertools.product(buttons, repeat=n):
        match press:
          case "append":
            num = self.append(9, num)
          case "multiply":
            num = self.multiply(9, num)
          case "divide":
            num = self.divide(2, num)
          case "replace":
            num = self.replace(1, 9, num)
          case "octal":
            num = self.octal(num)
          case "delete":
            num = self.delete(num)

      nums.add(num)

    return sum(nums)

  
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
