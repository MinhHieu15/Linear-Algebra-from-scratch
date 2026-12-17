# Day 12 — Projecting data onto a line

**Watched:** 3Blue1Brown Ch 2 *Linear combinations, span, and basis vectors* · Ch 13 *Change of basis* (first half) · LA M2 › 03 › 04, 05 (applications, assignment *linear-dependency*)

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is the shadow (projection) of a point on a line through the origin:
-
- Why is the leftover `p - shadow` the shortest path from the point to the line:
-
- How do I measure how well one line fits a whole cloud of points:
-
- Why do `r`, `2 * r` and `-r` describe the same line:
-
- Why do I subtract the mean before I fit a line through the origin:
-

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Project `p = [4, 2]` onto the line along `r = [1, 0]`, then onto the line along `r = [1, 1]`. Find the distance from `p` to each line. Which line is closer?
2. For the points `[2, 1]`, `[-2, -1]`, `[1, 1]`, `[-1, -1]`, find the total distance to the line along `[1, 0]` and to the line along `[1, 1]`. Which line fits better?
3. The points `[1, 3]`, `[3, 5]`, `[2, 4]` have mean `[2, 4]`. Subtract the mean, then guess the best line through the origin for the new points. What is its total distance?

## Still unclear

-
