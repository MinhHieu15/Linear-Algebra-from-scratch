# Day 09 — Projection

**Watched:** 3Blue1Brown Ch 9 *Dot products and duality* · LA M2 › 02 › 03 (projection) · assignment *dot-product-of-vectors*

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is the scalar projection of `s` onto `r`, and what is its formula:
  - It is the length of the shadow of `s` on the line of `r`.
    The formula is `(r . s) / |r|`.
- What is the vector projection, and how is it different from the scalar projection:
  - It is the shadow as a vector: `p = ((r . s) / (r . r)) * r`.
    The scalar projection is only a number (a length), the vector projection is a vector along `r`.
- Why is the vector projection divided by `r . r` and not by `|r|`:
  - Multiplying by `r` adds one more `|r|` to the length.
    Dividing by `r . r = |r|^2` cancels both, so the length of `r` does not matter.
- What does a negative scalar projection mean in a picture:
  - The angle between `s` and `r` is more than 90 degrees.
    The shadow falls behind the origin, pointing the other way from `r`.
- Why is the leftover `s - p` at a right angle to `r`:
  - `p` takes all of `s` that lies along `r`, so nothing along `r` is left in `s - p`.
    So `(s - p) . r = 0`, which means a right angle.

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Find the scalar and vector projection of `s = [2, 5]` onto `r = [1, 0]`.
2. Find the scalar and vector projection of `s = [10, 5]` onto `r = [3, 4]`. Check that `s - p` is at a right angle to `r`.
3. Find the scalar projection of `s = [-1, 3]` onto `r = [4, 3]`. Is the shadow in front of or behind the origin?

## Still unclear

-
