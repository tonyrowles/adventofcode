import argparse
import re
import networkx as nx
from copy import deepcopy
import random

class Solution:
  filename_real_input = 'real_input.txt'
  filename_test_input = 'test_input.txt'
  OPENINGS = {
    '|': {'U','D'},
    '-': {'L','R'},
    'L': {'U','R'},
    'J': {'U','L'},
    'F': {'D','R'},
    '7': {'D','L'}
  }
  
  @staticmethod
  def get_nums(string: str) -> list[int]:
    return list(map(int, re.findall(r'[-+]?\d+', string)))
  
  def __init__(self, test=False):
    self.filename = self.filename_test_input if test else self.filename_real_input
    self.file = open(self.filename,'r').read()
    self.lines = self.file.splitlines()
    self.grid = None
    
  def char(self, pt, grid):
    x, y = pt
    return grid[y][x]

  def options(self, openings, tried=[]):

    candidates = []

    if 'U' in openings and 'D' in openings:
      candidates.append('|')
    if 'L' in openings and 'R' in openings:
      candidates.append('-')
    if 'L' in openings and 'D' in openings:
      candidates.append('7')
    if 'D' in openings and 'R' in openings:
      candidates.append('F')
    if 'U' in openings and 'R' in openings:
      candidates.append('L')
    if 'U' in openings and 'L' in openings:
      candidates.append('J')

    if candidates:
      untried = [item for item in candidates if item not in tried]
      return set(untried)
    else:
      return set()

  def print_grid(self, grid):
    for j in grid:
      for i in j:
        print(i, end="")
      print("")

  def printG(self, G):
    grid = [["#" for _ in range(len(self.lines[0])+2)] for _ in range(len(self.lines)+2)]
    for pt in G.nodes:
      x, y = pt
      ch = G.nodes[pt].get('char', ' ')
      grid[y][x] = ch

    self.print_grid(grid)

  def get_neighbors(self, pt, sym):
    x, y = pt
    neighbors = set()
    if sym == 'L':
      neighbors.add((x,y-1)) #above
      neighbors.add((x+1,y)) #right
    if sym == '7':
      neighbors.add((x,y+1)) #below
      neighbors.add((x-1,y)) #left
    if sym == 'F':
      neighbors.add((x,y+1)) #below
      neighbors.add((x+1,y)) #right
    if sym == 'J':
      neighbors.add((x-1,y)) #left
      neighbors.add((x,y-1)) #above
    if sym == '|':
      neighbors.add((x,y-1)) #above
      neighbors.add((x,y+1)) #below
    if sym == '-':
      neighbors.add((x-1,y)) #left
      neighbors.add((x+1,y)) #right

    return(list(neighbors))

  def openings(self, pt, grid):
    x, y = pt
    U = grid[y-1][x]
    D = grid[y+1][x]
    L = grid[y][x-1]
    R = grid[y][x+1]

    U_pt = (x, y-1)
    D_pt = (x, y+1)
    L_pt = (x-1, y)
    R_pt = (x+1, y)

    openings = set()
    if U in ['.', '|', 'F', '7']:
      openings.add("U")
    if D in ['.', '|', 'L', 'J']:
      openings.add("D")
    if L in ['.', '-', 'L', 'F']:
      openings.add("L")
    if R in ['.', '-', '7', 'J']:
      openings.add("R")

    return openings    

  def inferG(self, pt, G):
    x, y = pt
    U = G.nodes[(x, y-1)].get("char", "") if (x, y-1) in G else ""
    D = G.nodes[(x, y+1)].get("char", "") if (x, y+1) in G else ""
    L = G.nodes[(x-1, y)].get("char", "") if (x-1, y) in G else ""
    R = G.nodes[(x+1, y)].get("char", "") if (x+1, y) in G else ""

    openings = set()
    if U in ['|', 'F', '7']:
      openings.add("U")
    if D in ['|', 'L', 'J']:
      openings.add("D")
    if L in ['-', 'L', 'F']:
      openings.add("L")
    if R in ['-', '7', 'J']:
      openings.add("R")
    
    inferred = '.'
    if openings == set(['U', 'D']):
      inferred = '|'
    if openings == set(['L', 'R']):
      inferred = '-'
    if openings == set(['U', 'R']):
      inferred = 'L'
    if openings == set(['U', 'L']):
      inferred = 'J'
    if openings == set(['D', 'R']):
      inferred = 'F'
    if openings == set(['D', 'L']):
      inferred = '7'

    return inferred


  def infer_grid(self, G):
    changed = False
    
    for y in range(1, len(self.lines)+1):
      for x in range(1, len(self.lines[0])+1):
        if (x,y) not in G:
          continue
        oldchar = G.nodes[(x,y)].get("char")
        if oldchar == ".":
          newchar = self.inferG((x,y), G)
          if newchar != oldchar:
            G.add_node((x,y), char=newchar, options=[])
            neighbors = self.get_neighbors((x,y), newchar)
            for n in neighbors:
              if n in G:
                G.add_edge((x,y), n)
            changed = True

    return changed

  def infer(self, pt, grid):
    x, y = pt
    U = grid[y-1][x]
    D = grid[y+1][x]
    L = grid[y][x-1]
    R = grid[y][x+1]

    U_pt = (x, y-1)
    D_pt = (x, y+1)
    L_pt = (x-1, y)
    R_pt = (x+1, y)

    openings = set()
    if U in ['.', '|', 'F', '7']:
      openings.add("U")
    if D in ['.', '|', 'L', 'J']:
      openings.add("D")
    if L in ['.', '-', 'L', 'F']:
      openings.add("L")
    if R in ['.', '-', '7', 'J']:
      openings.add("R")
    
    inferred = '.'
    if openings == set(['U', 'D']):
      inferred = '|'
    if openings == set(['L', 'R']):
      inferred = '-'
    if openings == set(['U', 'R']):
      inferred = 'L'
    if openings == set(['U', 'L']):
      inferred = 'J'
    if openings == set(['D', 'R']):
      inferred = 'F'
    if openings == set(['D', 'L']):
      inferred = '7'

    return inferred

  def infer2(self, pt, grid):
    x, y = pt
    U = grid[y-1][x]
    D = grid[y+1][x]
    L = grid[y][x-1]
    R = grid[y][x+1]

    U_pt = (x, y-1)
    D_pt = (x, y+1)
    L_pt = (x-1, y)
    R_pt = (x+1, y)

    openings = set()
    if U in ['|', 'F', '7']:
      openings.add("U")
    if D in ['|', 'L', 'J']:
      openings.add("D")
    if L in ['-', 'L', 'F']:
      openings.add("L")
    if R in ['-', '7', 'J']:
      openings.add("R")
    
    inferred = '.'
    if openings == set(['U', 'D']):
      inferred = '|'
    if openings == set(['L', 'R']):
      inferred = '-'
    if openings == set(['U', 'R']):
      inferred = 'L'
    if openings == set(['U', 'L']):
      inferred = 'J'
    if openings == set(['D', 'R']):
      inferred = 'F'
    if openings == set(['D', 'L']):
      inferred = '7'

    return inferred

  def part1(self):
    grid = []
    min_x, min_y, max_x, max_y = (1, 1, len(self.lines[0]), len(self.lines))   
    block_row = ['#' for n in range(max_x+2)]
    grid.append(block_row)
    for line in self.lines:
      grow = [n for n in line]
      grow.insert(0, '#')
      grow.append('#')
      grid.append(grow)
    grid.append(block_row)

    changed = True
    while changed:
      changed = False
      for y, row in enumerate(grid):
        if (y < min_y or y > max_y):
          continue
        for x, sym in enumerate(row):
          if (x < min_x or x > max_x):
            continue
          current = grid[y][x]
          if current == '.':
            inferred = self.infer((x, y), grid)
            if inferred != current:
              grid[y][x] = inferred
              changed = True
              current = inferred
          if current == '.':
            inferred = self.infer2((x, y), grid)
            if inferred != current:
              grid[y][x] = inferred
              changed = True




    self.print_grid(grid)
    self.grid = grid # for part 2

    base_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
    total = 0
    
    for y, row in enumerate(grid):
      if (y < min_y or y > max_y):
        continue
      for x, sym in enumerate(row):
        if (x < min_x or x > max_x):
          continue
        if grid[y][x] in base_times.keys():
          pos = 1 + (y-1) + (x-1)*1000
          total += pos * base_times[grid[y][x]]

    return total

  def part2(self):
    G = nx.Graph()
    self.part1() # to get self.grid
    grid = self.grid
    min_x, min_y, max_x, max_y = (1, 1, len(self.lines[0]), len(self.lines))

    unk = dict()

    for y, row in enumerate(grid):
      if (y < min_y or y > max_y):
        continue
      for x, sym in enumerate(row):
        if (x < min_x or x > max_x):
          continue
        if sym == '#':
          continue

        openings = []
        opts = []
        if sym == '.':
          openings = self.openings((x,y), grid)
          opts = self.options(openings, [])

        G.add_node((x,y), char=sym, options=opts)

    for pt, data in G.nodes(data=True):
      for node in self.get_neighbors(pt, data["char"]):
        if node in G:
          G.add_edge(pt, node)
    
    def is_invalid(G):
      for node, data in G.nodes(data=True):
        char = data.get("char", ".")
        if char == ".":
          continue
        for n in self.get_neighbors(node, char):
          if n not in G:
            return True
          n_char = G.nodes[n].get("char", ".")
          if n_char != "." and node not in self.get_neighbors(n, n_char):
            return True # mismatched adjacent tiles

      for conn in nx.connected_components(G):
        if len(conn) < len(G): #subsection of main graph
          if all(G.nodes[node].get("char") != "." and G.degree[node] == 2 for node in conn):
            return True #all nodes filled in on an orphaned loop, can never finish graph


      return False

    def is_valid(G):
      if any(data.get("char") == "." for _, data in G.nodes(data=True)):
        return False #haven't filled all spots
      
      return nx.is_connected(G) and all(deg == 2 for _, deg in G.degree()) #closed loop and everything has exactly 2 connections

    def get_valid_options(pt, G):
      x, y = pt
      checks = [
        ('U', (x, y-1), {'|', 'F', '7'}),
        ('D', (x, y+1), {'|', 'L', 'J'}),
        ('L', (x-1, y), {'-', 'L', 'F'}),
        ('R', (x+1, y), {'-', '7', 'J'}),
      ]

      required = set()
      possible = set()

      for neighbor, node, possibles in checks:
        if node not in G:
          continue
        node_char = G.nodes[node].get("char", ".")
        if node_char == ".":
          possible.add(neighbor)
        elif node_char in possibles:
          required.add(neighbor)
          possible.add(neighbor)

      return [char for char, neighbors in self.OPENINGS.items() if required.issubset(neighbors) and neighbors.issubset(possible)]
      
    def update(G):
      changed = True
      while changed:
        changed = False
        for pt, data in G.nodes(data=True):
          if data.get("char") != ".":
            continue
          
          opts = get_valid_options(pt, G)
          if len(opts) == 0:
            return False #dead end
          
          if len(opts) == 1:
            newchar = opts[0]
            data["char"] = newchar
            data["options"] = []

            for n in self.get_neighbors(pt, newchar):
              if n in G:
                G.add_edge(pt, n)
            
            changed = True

          else:
            data["options"] = opts #update possible options
      
      return not is_invalid(G)

    def solve(G):
      if not update(G): #update inferences and test for invalidity
        return None

      if is_valid(G): #test for success
        return G

      #print(G)
      #print(G.nodes(data=True))

      next_nodes = sorted(
        (n for n, data in G.nodes(data=True) if data.get("options")),
         key=lambda n: len(G.nodes[n]["options"])
      )

      if len(next_nodes) == 0:
        return G if is_valid(G) else None
      else:
        next_node = next_nodes[0]

      for option in G.nodes[next_node].get("options", []):        
        next_G = G.copy()
        next_G.nodes[next_node]["char"] = option
        next_G.nodes[next_node]["options"] = []
        neighbors = self.get_neighbors(next_node, option)
        for n in neighbors:
          if n in next_G:
            next_G.add_edge(next_node, n)

        result = solve(next_G)

        if result is not None:
          return result

      #backtrack
      return None

    solution = solve(G)
    if solution:
      self.printG(solution)

      base_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
      total = 0
    
      for pt, data in solution.nodes(data=True):
        x, y = pt
        char = data.get("char")
        pos = 1 + (y-1) + (x-1)*1000
        total += pos * base_times[char]

      return total

    else:
      return False
    #print("Nodes:", list(G.nodes(data=True)))
    #print("Edges:", list(G.edges(data=True)))
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
  print(result)
