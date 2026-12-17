# Day 12 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

the critical realization was that the inputs are constructed in a much less painful way than they appear, and it turns out that no matter how many you stitch together in the recursive builds, there are effectively only four doorways that matter (N, S, E, W).  

in which case, you can compress a tile down to the shortest paths between its doorways, and then when you assemble a larger grid via a recursive placement, you can compress that down again to some shortest paths, and your graph stays very manageable

also i totally forgot the 24th star is "free" ! 