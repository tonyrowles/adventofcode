# Day 9 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

part 1 was stuck on "."s with 3 openings (two symbols plus a dot).  but because the rules say every trace connects to only two others, we can just do a second pass that ignores dots and infer the rest



part 2 adds the requirement that the traces form a single closed loop, so that means i need a graph

networkx has is_connected() which returns true if every point in the graph is reachable from every other point, i.e., a single closed loop

my intuition is that i need to fill the remaining "."s using recursion with backtracking, but i need some way to short-circuit before building out the entire grid and testing to see if the graph is connected, which will take a bazillion years on the real input.



holy cow this one was hard.  took several minutes of runtime in the end to crunch the real input so i assume there is much smarter backtracking that could be implemented.  the final key for me was updating not only the current node being tested but all of its neighbors whose possibilities are now more constrained by the rules