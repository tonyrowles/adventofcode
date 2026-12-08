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
    
  def part1(self):
    seed = self.lines[0].split(" ")[1]
    start = int(self.lines[1].split(" ")[2])
    length = int(self.lines[2].split(" ")[2])
    
    pwd = seed

    for n in range(start+length):
      addon = "".join(reversed(pwd[n:n+n+1]))
      pwd += addon
    
    return pwd[start-1:start+length-1]
      

    pass
  
  def part2(self):
    seed = self.lines[0].split(" ")[1]
    start = int(self.lines[1].split(" ")[2]) + 100000000000000
    length = int(self.lines[2].split(" ")[2])
    
    window = seed

    for n in range(1,start+length+1):
      addon = "".join(reversed(window[0:n]))
      window = window[1:]+addon
      if n % 100000000 == 0:
        print(n)
      if (n + len(window)) >= (start+length):
        print(n)
        print(len(window))
        break
          
    #print(window)
    #adj_start = len(window)-n-1
    adj_start = start - n - 1
    print(adj_start)
    return window[adj_start:adj_start+length]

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
