# Day 10 — Change of basis

**Watched:** 3Blue1Brown Ch 2 *Linear combinations, span, and basis vectors* · Ch 13 *Change of basis* (first half) · LA M2 › 03 › 01 (changing basis) · assignment *changing-basis*

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is a basis, and what are the coordinates of a vector in that basis:
  - A basis is a set of vectors that can build every vector by a linear combination.
    The coordinates are the numbers in front of the basis vectors in that combination.
- Why does the same vector have different numbers in different bases:
  - The arrow does not change, but the steps used to reach it do.
    Each basis counts steps along different directions, so the numbers are different.
- How do I find one coordinate with a projection, and what is the formula:
  - Project the vector onto that basis vector. The coordinate is `(r . b) / (b . b)`.
    It is the number in front of `b` in the vector projection.
- Why must the basis vectors be at right angles for this to work:
  - Then the part of `r` along one `b` does not mix with the other basis vectors.
    If they are not at right angles, the projections overlap and the numbers are wrong.
- How do I check that my coordinates are right:
  - Rebuild the vector: coordinate 1 times `b1` plus coordinate 2 times `b2`.
    If I get back the same vector, the coordinates are right.

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Check that `b1 = [2, 1]` and `b2 = [-2, 4]` are at a right angle. Find the coordinates of `r = [3, 4]` in this basis, then rebuild `r`.
2. Find the coordinates of `v = [5, 1]` in the basis `b1 = [1, 1]`, `b2 = [1, -1]`.
3. Try the projection formula on `r = [3, 4]` with `c1 = [1, 0]`, `c2 = [1, 1]`. Rebuild `r` from your answer. What goes wrong?

## Still unclear

-
