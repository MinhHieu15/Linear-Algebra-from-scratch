# Day 14 — Polish the vectors module

**Watched:** LA M2 › 04 › 02 (Module 2 summary) · no 3Blue1Brown chapter today (review day)

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is a docstring for, and what must it say:
-
- Why did `np.float64(12.0)` break a docstring example that showed `12.0`:
-
- Why fix the function that makes a value, not every function that passes it on:
-
- Why is a test without `assert` dangerous:
-
- Which edge cases should every vector function be tested on, and why:
-

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. Let `v = [2, -1, 3]` and `0 = [0, 0, 0]`. Find `v . 0` and `|0|`. Then explain why `cosine_similarity(v, 0)` has no answer.
2. Let `r = [1, 2]` and `s = [3, 6]`. Find the scalar projection and the vector projection of `s` onto `r`. Compare them with `|s|` and with `s`. Do it again for `s = [-3, -6]`.
3. Find the angle between `[1, 2]` and `[-3, -6]`. What does the answer tell you about the two vectors?

## Still unclear

-
