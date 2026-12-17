import argparse
import re
import networkx as nx
from itertools import combinations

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
    
    #  ###.###
    #  ##...##
    #  .##....
    #  ###..##
    #  ###.###

      # LRUD
      
      # LU 
      # LR 
      # LD 
      # RU 
      # RD 
      # UD 
    
    pass

  def parse_input(self, inpt):
    recursive_rooms = {}
    mundane_rooms = {}

    rooms = re.split(r'Room "(.)":', inpt)

    for name, block in zip(rooms[1::2], rooms[2::2]):
      rows = block.split()
      n = len(rows)//2

      recursive_rooms[name] = rows[:n]
      mundane_rooms[name] = rows[n:]
      
    return recursive_rooms, mundane_rooms

  def compress(self, graph, size):
    # map room(s) to shortest paths between doors

    boundary = [ (row,col) for row,col in graph if row in (0,size-1) or col in (0,size-1) ]

    compressed = nx.Graph()

    for i, j in enumerate(boundary):
      distances = nx.single_source_dijkstra_path_length(graph, j)

      for k in boundary[i+1:]:
        if k in distances:
          compressed.add_edge(j, k, weight=distances[k])

    return compressed

  def raw_graph(self, grid):
    n = len(grid)
    graph = nx.grid_2d_graph(n, n)

    graph.remove_nodes_from([(row, col) for row in range(n) for col in range(n) if grid[row][col]=='#'])

    # compress to the shortest paths thru tile
    return self.compress(graph, n)

  def expand_room(self, seed, previous, prev_size):
    graph = nx.Graph()
    size = len(seed) * prev_size

    for r, row in enumerate(seed):
      for c, room in enumerate(row):
        child = previous[room]

        translated_room = nx.relabel_nodes(child, lambda p: (r*prev_size+p[0], c*prev_size+p[1]))

        graph.update(translated_room)

    # link connected doorways
    for r, c in list(graph.nodes):
      for r2, c2 in [(r+1, c), (r, c+1)]:
        if (r2, c2) not in graph:
          continue

        if (r//prev_size, c//prev_size) != (r2//prev_size, c2//prev_size):
          graph.add_edge((r,c), (r2,c2), weight=1)

    return self.compress(graph, size)

  def shortest_path(self, graph, size):
    paths = [data["weight"] for x, y, data in graph.edges(data=True) if {x[1], y[1]} == {0, size-1}]
    return min(paths)

  def part1(self):

    recursive_rooms, mundane_rooms = self.parse_input(self.file)

    # initial graphs
    graphs = {name: self.raw_graph(grid) for name, grid in mundane_rooms.items()}

    size = len(mundane_rooms['T'])
    seed_size = len(recursive_rooms['T'])

    for depth in range(1,10): # 9 recursions
      graphs = {name: self.expand_room(template, graphs, size) for name, template in recursive_rooms.items()}

      size *= seed_size

      print(depth)
      print(size)
      print(self.shortest_path(graphs['T'], size))

    return self.shortest_path(graphs['T'], size)

    pass
  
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
