# Day 11 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

part 1 is just running the math/conditionals

part 2 is a system of equations with a single unknown (initial id value) with multiple solutions.  the solution space is huge (z3 shows min solution -146767284341294 max solution 152542771253801, so iterating through all solutions is going to be impossible.

plan is to invert the equations and find gaps in the solution space where the constraints are NOT true.  essentially finding the bands of solution ids via binary search