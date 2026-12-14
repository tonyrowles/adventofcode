import argparse
import re
from z3 import *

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
    
  def process(self, instr, x):
    acc = x
    words = re.findall(r'[a-zA-Z+-<>0-9=]+', instr)
    
    if words[2] == "acc": #addition instruction
      cond = True
      if len(words) > 5: #conditional
        if words[7] == '<':
          cond = acc < int(words[8])
        elif words[7] == '>':
          cond = acc > int(words[8])
      if cond:
        acc = acc + int(words[4])
    else: #subtraction instruction
      cond = True
      if len(words) > 5:
        if words[7] == '<':
          cond = acc < int(words[8])
        elif words[7] == '>':
          cond = acc > int(words[8])
      if cond:
        acc = int(words[2]) - acc

    return acc
    
  def part1(self):
    acc = -1955
    for line in self.lines:
      acc = self.process(line, acc)
      


    return acc
  
  def merge(self, intervals):
    if not intervals:
      return []
    sorted_intervals = sorted(intervals, key=lambda x: x[0])   #(1,5)  (3,6)  (4,7)  
    merged_intervals = [sorted_intervals[0]]
    
    for L, H in sorted_intervals[1:]:
      last_L = merged_intervals[-1][0]
      last_H = merged_intervals[-1][1]

      if L <= last_H + 1:
        merged_intervals[-1] = (last_L, max(H, last_H))
      else:
        merged_intervals.append((L,H))

    return merged_intervals

  def part2(self):
    # acc = acc + X -> prev_acc = acc - X -> [low - X, high - X]
    # acc = X - acc -> prev_acc = X - acc -> [X - high, X - low]

    intervals = [(2026, 2026)]

    for line in reversed(self.lines):
      words = re.findall(r'[a-zA-Z+-<>0-9=]+', line)
#      print(line)
#      print(words)
      prev_intervals = []
      for L, H in intervals:
        if words[2] == "acc": # acc = acc + X
          X = int(words[4])
          if len(words) > 5: #conditional
            Y = int(words[8])
            if words[7] == '<':
              # assume no branch - prev_acc >= Y
              prev = [L, H]
              if prev[0] < Y:   #(1,5)   (3)  (3,5)
                prev[0] = Y
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
              # assume yes branch - prev_acc < Y
              prev = [L-X, H-X]   #(1, 5)  (4)  (1, 3)
              if prev[1] >= Y:
                prev[1] = Y-1
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
            elif words[7] == '>':
              # assume yes branch - prev_acc > Y
              prev = [L-X, H-X]   #(1,5)   (3)  (4,5)
              if prev[0] <= Y:
                prev[0] = Y+1
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
              # assume no branch - prev_acc <= Y
              prev = [L, H]
              if prev[1] > Y:
                prev[1] = Y
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
          else: #no conditional
            prev_intervals.append((L-X, H-X))
        else: # acc = X - acc
          X = int(words[2])
          if len(words) > 5: #conditional
            Y = int(words[8])
            if words[7] == '<':
              # assume no branch - prev_acc >= Y
              prev = [L, H]
              if prev[0] < Y:   #(1,5)   (3)  (3,5)
                prev[0] = Y
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
              # assume yes branch - prev_acc < Y
              prev = [X-H, X-L]   #(1, 5)  (4)  (1, 3)
              if prev[1] >= Y:
                prev[1] = Y-1
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
            elif words[7] == '>':
              # assume yes branch - prev_acc > Y
              prev = [X-H, X-L]   #(1,5)   (3)  (4,5)
              if prev[0] <= Y:
                prev[0] = Y+1
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
              # assume no branch - prev_acc <= Y
              prev = [L, H]
              if prev[1] > Y:
                prev[1] = Y
              if prev[0] <= prev[1]:
                prev_intervals.append((prev[0], prev[1]))
          else: #no conditional
            prev_intervals.append((X-H, X-L))       
        
      #print(prev_intervals)
      intervals = self.merge(prev_intervals)
    
    total = 0
    for L, H in intervals:
      total += H-L+1
    return total


  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
