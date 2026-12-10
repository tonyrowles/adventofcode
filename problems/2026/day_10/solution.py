import argparse
import re
import networkx as nx
import math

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
    
  def create_graph(self, grid):
    G = nx.Graph()
    for y, row in enumerate(grid):
      for x, ch in enumerate(row):
        if ch == '#':
          continue
        G.add_node((x,y), char=ch)

    for node, char in G.nodes(data=True):
      x, y = node
      U = (x,y-1)
      D = (x,y+1)
      L = (x-1,y)
      R = (x+1,y)

      for neighbor in [U,D,L,R]:
        if neighbor in G:
          G.add_edge(node, neighbor)

    return G

  def print_grid(self, grid):
    for j in grid:
      for i in j:
        print(i, end="")
      print("")

  def part1(self):
    regions = []
    grid = []
    for n, line in enumerate(self.lines):
      if line != "":
        grid.append([ch for ch in line])
      else:
        regions.append(self.create_graph(grid))
        grid = []

    print(regions)

    answers = []
    for R in regions:
      robots = [n for n, attrs in R.nodes(data=True) if attrs.get("char") == "@"]
      shelters = [n for n, attrs in R.nodes(data=True) if attrs.get("char") == "S"]

      total = 0
      for robot in robots:
        best = math.inf
        for shelter in shelters:
          try:
            path = nx.shortest_path(R, robot, shelter)
            steps = len(path)-1
            if steps < best:
              best = steps
              print(path)
          except nx.NetworkXNoPath:
            pass
        total += best
      
      answers.append(total)

    print(answers)
    return math.prod(answers)
  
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
