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

  def count_squares(self, y, x, n, grid) -> int:

#   ..#.#   (
#   .....
#   ..#.#
    
    count = 0
    
    for d in range(n):
      p1 = (y, x)
      p2 = (p1[0] + d, p1[1] + n-d)
      p3 = (p2[0] + n-d, p2[1] - d)
      p4 = (p3[0] - d, p3[1] - (n-d))
      
 #     if d==1 and n==4:
 #       print(p1, p2, p3, p4)
      
      test = ""
      
      coords = [p1[0],p1[1],p2[0],p2[1],p3[0],p3[1],p4[0],p4[1]]
      
      if sorted(coords)[0] < 0 or sorted(coords)[-1] >= len(grid):
        pass
      else:
        test += grid[p1[0]][p1[1]]
        test += grid[p2[0]][p2[1]]
        test += grid[p3[0]][p3[1]]
        test += grid[p4[0]][p4[1]]
        
        if test == '####':
          count += 1
   
    return count
  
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

    count = 0
    rows = len(self.lines)
    cols = len(self.lines[0])
    
    for y in range(rows):
      for x in range(cols):
        if self.lines[y][x] == '#':
          for n in range(x+1, cols):
            if self.lines[y][n] == '#':
              try:
                if self.lines[y + (n-x)][x] == '#' and self.lines[y + (n-x)][n] == '#':
                  count += 1
              except IndexError:
                pass
                
    return count
  
  def part2(self):
    count = 0
    rows = len(self.lines)
    cols = len(self.lines[0])
    
    for y in range(rows):
      for x in range(cols):
        if self.lines[y][x] == '#':
          for n in range(1, cols+1):
            count += self.count_squares(y, x, n, self.lines)
    return count
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
