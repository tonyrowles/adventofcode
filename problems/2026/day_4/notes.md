# Day 4 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

day 1 is clearly exponential but the inputs are short enough to brute force it.  presumably day 2 will blow that up somehow

as expected, day 2 makes the input size massive.  new plan is to test each character against the remainder of the code using modular arithmetic, rather than building every possible string. so it should be only O(c*n^2)?