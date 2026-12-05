# Day 08 — Angle and cosine similarity

**Watched:** 3Blue1Brown Ch 9 *Dot products and duality* · LA M2 › 02 › 02 (cosine)

## Key ideas (in my own words)

Answer each in 1–2 lines:

- How are `u . v`, `|u|`, `|v|` and the angle `theta` linked:
  - `u . v = |u| |v| cos(theta)`.
- How do I get `theta` back from the cosine:
  - `theta = arccos((u . v) / (|u| |v|))`. It gives radians from 0 to pi.
    `np.degrees` turns it into degrees.
- What does cosine similarity measure, and what does it ignore:
  - It measures how much two vectors point the same way (1 same, 0 right angle, -1 opposite).
    It ignores their lengths.
- Why do I clip the cosine to [-1, 1] before `arccos`:
  - Rounding can give a value like `1.0000000000000002`, and `arccos` of that is `nan`.
    Clipping puts it back in the range `arccos` accepts.
- Why has the zero vector no angle with any other vector:
  - Its length is 0, so the formula divides by 0.
    It has no direction, so there is nothing to measure an angle from.

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Find the angle between `[1, 1]` and `[1, -1]`.
2. Find `cos(theta)` for `u = [3, 4]` and `v = [4, 3]`.
3. Find the cosine similarity of `[1, 2, 2]` and `[2, 4, 4]`. Why is it the value you get?

## Still unclear

-
