import argparse
import re
import networkx as nx
import itertools
from z3 import Int, sat, Solver, IntVector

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
    nodes = dict()
    betweens = []
    froms = []

    for line in self.lines:
      instr = line.split(" ")
      if "is at" in line:
        x, y = instr[-1].split(",")
        nodes[instr[0]] = (int(x), int(y))
        #nodes.append((instr[0], x, y))
      elif "is between" in line:
        #betweens[instr[0]] = (instr[3], instr[5])
        betweens.append((instr[0], instr[3], instr[5]))
      else: # is...from
        x, y = instr[2].split(",")
        #froms[instr[0]] = (int(x), int(y))
        #froms[instr[-1]] = ()
        froms.append((instr[0], int(x), int(y), instr[-1]))
        froms.append((instr[-1], int(x)*-1, int(y)*-1, instr[0]))

    for n in range(100):

      for f in froms:
        if f[0] not in nodes and f[3] in nodes:
          (x1, y1) = nodes[f[3]]
          x2 = x1 + f[1]
          y2 = y1 + f[2]
          nodes[f[0]] = (x2, y2)

      for b in betweens:
        if b[1] in nodes and b[2] in nodes:
          (x1, y1) = nodes[b[1]] 
          (x2, y2) = nodes[b[2]]
          x3 = (x2+x1)//2
          y3 = (y2+y1)//2
          nodes[b[0]] = (x3, y3)
          #print(b)

      #print(nodes)

    return nodes["SHOVEL"]
    pass
  
  def part2(self):
    # "A is at" a_x = i, a_y = j
    # "A is between B and C"
    #   b_x + c_x = 2*a_x
    #   b_y + c_y = 2*a_y
    # "A is __ from B"
    #   a_x = b_x + i
    #   a_y = b_y + j


    nodes = dict()
    betweens = []
    froms = []

    for line in self.lines:
      instr = line.split(" ")
      if "is at" in line:
        x, y = instr[-1].split(",")
        nodes[instr[0]] = (int(x), int(y))
      elif "is between" in line:        
        betweens.append((instr[0], instr[3], instr[5]))
      else: # is...from
        x, y = instr[2].split(",")
        froms.append((instr[0], int(x), int(y), instr[4]))
        froms.append((instr[4], int(x)*-1, int(y)*-1, instr[0]))

    for n in range(100000):

      for f in froms:
        if f[0] not in nodes and f[3] in nodes:
          (x1, y1) = nodes[f[3]]
          x2 = x1 + f[1]
          y2 = y1 + f[2]
          nodes[f[0]] = (x2, y2)
        elif f[0] in nodes and f[3] not in nodes:
          (x1, y1) = nodes[f[0]]
          x2 = x1 + f[1]*-1
          y2 = y1 + f[2]*-1
          nodes[f[3]] = (x2, y2)

      for b in betweens:
        if b[0] not in nodes and b[1] in nodes and b[2] in nodes:
          (x1, y1) = nodes[b[1]] 
          (x2, y2) = nodes[b[2]]
          x0 = (x2+x1)//2
          y0 = (y2+y1)//2
          nodes[b[0]] = (x0, y0)
        elif b[0] in nodes and b[1] not in nodes and b[2] in nodes:
          # 1 is between ? and 2
          (x0, y0) = nodes[b[0]]
          (x2, y2) = nodes[b[2]]
          x1 = x0*2 - x2
          y1 = y0*2 - y2
          nodes[b[1]] = (x1, y1)
        elif b[0] in nodes and b[1] in nodes and b[2] not in nodes:
          (x0, y0) = nodes[b[0]]
          (x1, y1) = nodes[b[1]]
          x2 = x0*2 - x1
          y2 = y0*2 - y1
          nodes[b[2]] = (x2, y2)


          #print(b)

      


    # try solving with what we know from applying rules in order

    str_nodes = re.findall(r'\b[A-Z]+\b', " ".join(self.lines))
    un = list(dict.fromkeys(str_nodes)) # preserving order

    x = [Int(f'x_{i}') for i in un]
    y = [Int(f'y_{i}') for i in un]

    s = Solver()

    for line in self.lines:
      instr = line.split(" ")
      if "is at" in line:
        i, j = instr[-1].split(",")
        a = instr[0]
        s.add(x[un.index(a)] == int(i))
        s.add(y[un.index(a)] == int(j))
      elif "is between" in line:
        a = instr[0]
        b = instr[3]
        c = instr[5]
        s.add(x[un.index(b)] + x[un.index(c)] == 2 * x[un.index(a)])
        s.add(y[un.index(b)] + y[un.index(c)] == 2 * y[un.index(a)])
      else:
        a = instr[0]
        b = instr[4]
        i, j = instr[2].split(",")
        s.add(x[un.index(a)] == x[un.index(b)] + int(i))
        s.add(y[un.index(a)] == y[un.index(b)] + int(j))

    for node, coords in nodes.items():
      a = un.index(node)
      i = coords[0]
      j = coords[1]
      s.add(x[a] == i)
      s.add(y[a] == j)


    if s.check() == sat:
      m = s.model()
      shovel = un.index("X")
      shovel_x = m.eval(x[shovel], model_completion=True).as_long()
      shovel_y = m.eval(y[shovel], model_completion=True).as_long()
      return (shovel_x, shovel_y)

    else:
      print('failed to solve')
      print(s)



  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
