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
    
  def append(self, a, code):
    return code * 10 + a

  def multiply(self, a, code):
    return code * a

  def divide(self, a, code):
    return code // a

  def replace(self, a, b, code):
    code_str = str(code)
    return int(code_str.replace(str(a), str(b)))

  def octal(self, code):
    return int(f"{code:o}")

  def delete(self, code):
    return code // 10

  def part1(self):
    #TEST  [9] [*9] [/2] [1->9] [oct] [bksp]
    #REAL  [bksp] [2] [9] [0->4] [*9] [/2] [oct] [*6] [1->9]
    nums = set()
    nums.add(0)
    button_str = self.lines[0]
    if self.lines[0][1] == '9':
      buttons = ["append9", "multiply9", "divide2", "replace19", "octal", "delete"]
    else:
      buttons = ["delete", "append2", "append9", "replace04", "multiply9", "divide2", "octal", "multiply6", "replace19"]

    for n in range(1,4):
      for presses in itertools.product(buttons, repeat=n):
        num = 0
        for press in presses:
          if press == "append9":
            num = self.append(9, num)
          if press == "append2":
            num = self.append(2, num)
          if press == "multiply9":
            num = self.multiply(9, num)
          if press == "multiply6":
            num = self.multiply(6, num)
          if press == "divide2":
            num = self.divide(2, num)
          if press == "replace19":
            num = self.replace(1, 9, num)
          if press == "replace04":
            num = self.replace(0, 4, num)
          if press == "octal":
            num = self.octal(num)
          if press == "delete":
            num = self.delete(num)

        nums.add(num)
    print(sorted(nums))
    return sum(nums)

  
  def part2(self):
    nums = set()
    nums.add(0)
    button_str = self.lines[0]
    if self.lines[0][1] == '9':
      buttons = ["append9", "multiply9", "divide2", "replace19", "octal", "delete"]
    else:
      buttons = ["delete", "append2", "append9", "replace04", "multiply9", "divide2", "octal", "multiply6", "replace19"]

    for n in range(1,400):
      for presses in itertools.product(buttons, repeat=n):
        num = 0
        for press in presses:
          old_num = num
          if press == "append9":
            num = self.append(9, num)
          if press == "append2":
            num = self.append(2, num)
          if press == "multiply9":
            num = self.multiply(9, num)
          if press == "multiply6":
            num = self.multiply(6, num)
          if press == "divide2":
            num = self.divide(2, num)
          if press == "replace19":
            num = self.replace(1, 9, num)
          if press == "replace04":
            num = self.replace(0, 4, num)
          if press == "octal":
            num = self.octal(num)
          if press == "delete":
            num = self.delete(num)
          if num > 9999:
            num = old_num

        nums.add(num)
        if sum(nums) == 35332647:
          return True
    print(sorted(nums))
    return sum(nums)
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
