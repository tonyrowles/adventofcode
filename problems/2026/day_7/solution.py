import argparse
import re
import networkx as nx
import itertools
from z3 import Int, sat, Solver, IntVector, IntVal, Real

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

    G = nx.Graph()   # I think extraneous instructions are screwing up solver, so graph the relationships so we can filter to instructions that actually impact X
    betweens = []
    froms = []
    exacts = []

    for line in self.lines:
      instr = line.split(" ")
      if "is at" in line:
        x, y = instr[-1].split(",")
        G.add_node(instr[0])
        exacts.append((instr[0], int(x), int(y)))
      elif "is between" in line:        
        a, b, c = instr[0], instr[3], instr[5]
        G.add_edges_from([(a, b), (a, c)])
        betweens.append((a, b, c))
      else: # is...from
        x, y = instr[2].split(",")
        a, b = instr[0], instr[4]
        G.add_edge(a, b)
        froms.append((a, int(x), int(y), b))

    connected = nx.node_connected_component(G, "X")

    x = {node: Real(f"x_{node}") for node in connected} # after much debugging, found that using Int was causing problems with the "between" instructions
    y = {node: Real(f"y_{node}") for node in connected}

    s = Solver()

    for fr in froms:
      if fr[0] not in connected:
        continue
      a, i, j, b = fr
      s.add(x[a] == x[b] + i, y[a] == y[b] + j)
      if s.check() != sat:
        print("contradiction")
        print(fr)
        return

    for btw in betweens:
      if btw[0] not in connected:
        continue
      a, b, c = btw
      s.add(x[b] + x[c] == 2 * x[a], y[b] + y[c] == 2 * y[a])
      if s.check() != sat:
        print("contradiction")
        print(btw)
        return

    for ex in exacts:
      if ex[0] not in connected:
        continue
      a, i, j = ex
      s.add(x[a] == i, y[a] == j)
      if s.check() != sat:
        print("contradiction")
        print(ex)
        return

    if s.check() == sat:
      m = s.model()
      return m.eval(x["X"]), m.eval(y["X"])


if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
