import argparse
import re
import networkx as nx
import math
from collections import deque
import heapq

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

  def bfs_for_distances(self, shelters, dots):
    dists = {s: 0 for s in shelters}
    queue = deque(shelters)
    while queue:
      x,y = queue.popleft()
      for dx, dy in [(0,-1), (0,1), (-1,0), (1,0)]:
        next_pt = (x+dx, y+dy)
        if next_pt in dots and next_pt not in dists:
          dists[next_pt] = dists[(x,y)] + 1
          queue.append(next_pt)
    
    return dists

  def explore(self, state, dots, G):
    ups = set()
    downs = set()
    lefts = set()
    rights = set()
    for pt in state:
      x, y = pt
      U = (x,y-1) if (x,y-1) in dots else (x,y)
      D = (x,y+1) if (x,y+1) in dots else (x,y)
      L = (x-1,y) if (x-1,y) in dots else (x,y)
      R = (x+1,y) if (x+1,y) in dots else (x,y)

      ups.add(U)
      downs.add(D)
      lefts.add(L)
      rights.add(R)

    new_states = [frozenset(direction) for direction in [ups,downs,lefts,rights]]
    new_nodes = set()

    for new in new_states:
      if new not in G:
        G.add_node(new)
        G.add_edge(state, new)
        new_nodes.add(new)

    return list(new_nodes)

  def get_neighbors(self, state, dots):
    ups = set()
    downs = set()
    lefts = set()
    rights = set()
    for pt in state:
      x, y = pt
      U = (x,y-1) if (x,y-1) in dots else (x,y)
      D = (x,y+1) if (x,y+1) in dots else (x,y)
      L = (x-1,y) if (x-1,y) in dots else (x,y)
      R = (x+1,y) if (x+1,y) in dots else (x,y)

      ups.add(U)
      downs.add(D)
      lefts.add(L)
      rights.add(R)

    new_states = [frozenset(direction) for direction in [ups,downs,lefts,rights]]
    return new_states

  def create_graph_pt2(self, grid):
#    G = nx.Graph()
    dots = set()
    robots = set()
    shelters = set()

    for y, row in enumerate(grid):
      for x, ch in enumerate(row):
        if ch == '#':
          continue
        if ch == 'S':
          shelters.add((x,y))
        if ch == '@':
          robots.add((x,y))
        dots.add((x,y))

    start = frozenset([r for r in robots])
    end = frozenset([s for s in shelters])
#    G.add_node(start)
#    G.add_node(end)

#    explored = set()
#    queue = deque([start])
#    while queue:
#      point = queue.popleft()
#      if point in explored:
#        continue
#      new = self.explore(point, dots, G)
#      explored.add(point)
#      queue.extend(new)

    #print(G)
    return (start, end, dots)




  def astar(self, start, end, dots):
    if start == end:
      return 0

    dists = self.bfs_for_distances(end, dots)

    def heuristic(state):
      return max(dists[pt] for pt in state)

    counter = 0
    pq = [(heuristic(start), 0, counter, start)]
    best_g = {start: 0}

    while pq:
      f, g, _, current = heapq.heappop(pq)

      if current == end:
        return g

      if g > best_g.get(current, math.inf):
        continue

      for neighbor in self.get_neighbors(current, dots):
        new_g = g+1
        if new_g < best_g.get(neighbor, math.inf):
          best_g[neighbor] = new_g
          counter += 1
          heapq.heappush(pq, (new_g + heuristic(neighbor), new_g, counter, neighbor))
    
    return None

  def part2(self):
    regions = []
    grid = []
    for n, line in enumerate(self.lines):
      if line != "":
        grid.append([ch for ch in line])
      else:
        regions.append(self.create_graph_pt2(grid))
        grid = []
      

    answers = []
    for start, end, dots in regions:
      steps = self.astar(start, end, dots)
      answers.append(steps)
      print(steps)

    print(answers)
    return math.prod(answers)
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
