# Day 11 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

part 1 is just running the math/conditionals

part 2 is a system of equations with a single unknown (initial id value) with multiple solutions.  the solution space is huge (z3 shows min solution -146767284341294 max solution 152542771253801, so iterating through all solutions is going to be impossible.

plan is to invert the equations and find gaps in the solution space where the constraints are NOT true.  essentially finding the bands of solution ids via binary search

update: while this process works, it is very slow and given the solution space it is probably never going to finish

new plan is to walk the instructions backwards from the end (where we know it collapses to 2026 for valid inputs) and compute the ranges of possible previous values that could have produced the current step.  this should then reach the same result of a set of ranges of values that can be summed up for the answer.  like walking backwards up a funnel.