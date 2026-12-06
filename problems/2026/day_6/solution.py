import argparse
import re
import networkx as nx
import matplotlib.pyplot as plt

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
    G = nx.Graph()
    for line in self.lines:
      src, conns = line.split('-')
      dests = conns.split(',')
      for dest in dests:
        G.add_edge(int(src), int(dest))
#    print(G)
#    print(G.nodes)

#    nx.draw(G, with_labels=True)
#    plt.savefig("test.png")
    while len(G) > 1:
      DV = G.degree()
      sorted_by_degree = sorted(DV, key=lambda x: x[1])
      lowest_degree = sorted_by_degree[0][1]
      for node in sorted_by_degree:
        if node[1] == lowest_degree:
          G.remove_node(node[0])
        else:
          break

    print(G)
    print(G.nodes)
    return False
  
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
