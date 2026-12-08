import argparse
import math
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
    seed_length = len(seed)
    pwd_length = seed_length

    # n + n+1 + n+2... = kn + k
    # 

    # 2*pwd_l = n(n+1) + 2*seed_l

    # 2*pwd_l = n^2 + n + 2*seed_l

    # n^2 + n - 2(pwd_l - seed_l) = 0

    # quadratic formula

    # n = -1 +/- sqrt(1 - 4*-2(pwd_l-seed_l)) / 2

    def steps_to_reach_length(seed_length, target_length):
      if seed_length > target_length:
        return 0
      return (math.isqrt(8 * (target_length - seed_length) - 1) + 1) // 2

    
    steps_required = steps_to_reach_length(seed_length, start+length) #real_input = 14142136
    print(steps_required)
    # at step n, you are slicing from index n-1 + n characters  (need str length 2n-1)
    calculation_run = True

    if (calculation_run):
      cycles = steps_required
      for n in range(1,steps_required+1):
        #addon = "".join(reversed(window[0:n]))
        #window = window[1:]+window[0:n][::-1]
        window = window + window[n-1:n-1+n][::-1]

        if len(window) >= (2*steps_required-1):
          #cycles = n
          print(n)
          break

      with open("dump.txt", "w", encoding="utf-8") as f:
        f.write(str(cycles))
        f.write("\n")
        f.write(window)
        f.write("\n")
    
    with open("dump.txt", "r", encoding="utf-8") as f:
      n = int(f.readline().strip())
      window = f.readline().strip()
      #print(window)
      addon = window[n-1:n-1+n][::-1]
      prev_addon = window[n-2:n-2+n-1][::-1]
      last_two = prev_addon+addon

      o_steps = n-2
      offset = ((o_steps*(o_steps + 1)) // 2) + seed_length + 1

      

      #print(last_two)
      print(offset)
      
      return last_two[start-offset:start-offset+length]

      

    return

    #print(window)
    #adj_start = len(window)-n-1
    #adj_start = start - n - 1
    #print(adj_start)
    #return window[adj_start:adj_start+length]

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
