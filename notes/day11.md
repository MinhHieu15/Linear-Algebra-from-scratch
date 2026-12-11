# Day 11 — Linear independence and basis

**Watched:** 3Blue1Brown Ch 2 *Linear combinations, span, and basis vectors* (end part) · Ch 13 *Change of basis* (first half) · LA M2 › 03 › 03 (basis, linear independence)

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What does "linearly independent" mean:
-
- Why is a determinant of 0 the same as "dependent" for two vectors in 2D:
-
- What is a basis of a space:
-
- Why does a basis need independent vectors if I want unique coordinates:
-
- Why can three vectors in 2D never be a basis:
-
- Why do I compare a determinant with a tolerance and not with `== 0`:
-

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Are `[4, 2]` and `[6, 3]` independent? Check with the 2D determinant, then say which one is a multiple of the other.
2. For `a = [1, 0, 2]`, `b = [0, 1, 1]`, `c = [1, 1, 3]`, find a combination of `a`, `b`, `c` with coefficients that are not all 0 that gives the zero vector. Are they independent?
3. Is `[[1, 1], [1, -1]]` a basis of 2D? Find the coordinates of `[5, 1]` in it (Day 10), then explain why they are the only ones.

## Still unclear

-
