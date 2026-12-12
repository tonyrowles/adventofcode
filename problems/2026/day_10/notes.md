# Day 10 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

Part 1 can reuse a lot of the graphing from day 9.  Convert the regions to graphs, find the shortest paths between robots and shelters, and then compute the sums/products for the answer.



current thought for part 2 is to make a graph where the nodes are sets of tuples (one tuple for the position of each robot in the group).  the end state is when all the robots are at the shelter locs.  so, build out edges for all the possible state transitions, and then find shortest path again.  tricky part is figuring out how to build the network of states (and does it become impossibly large on the real data set).  one optimization i can try later is to exploit the fact that each robot is in its own walled in section of the overall region, and robots can't cross into each other's paths (this isn't stated in the problem statement, but appears to be true in the inputs)