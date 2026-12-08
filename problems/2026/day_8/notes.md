# Day 8 notes

<!-- Rough thoughts while solving: what you tried, what broke, what clicked.
     Committed with your solution; the summary on the site is drafted from it. -->

part 1 is a very simple list slicing exercise. presumably part 2 will add something that requires a more efficient search



part 2 - first tried a sliding window instead of keeping the whole string, but it's still way too slow

not sure i fully understand why this worked, but my strategy for part 2 that got the right answer:

first, figure out how many steps you would need to perform in order to produce a total string long enough to contain the password.  turns out this is only in the 10s of millions of steps, but it's still impractical to perform this many iterations

second, realize that at step "n" you are taking a slice of "n" characters beginning at array position "n-1", and then adding it to the end of the string.  because the password lengths are relatively small, the password will be in this last slice, or at most the last two slices (if it spans a border).

calculate enough of the string to get the chars that we would need to take those key slices and add on to the end of the hypothetically  100000000000000 length string if we were actually computing the whole thing.  then figure out the offset (which is the length of the seed plus the sum 1+2+3+...n for the number of steps needed before our final slices) and use that to find the password



&nbsp;