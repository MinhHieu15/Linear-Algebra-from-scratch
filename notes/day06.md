# Day 06 — Linear combinations

**Watched:** 3Blue1Brown Ch 2 *Linear combinations, span, and basis vectors* · LA M1 › 03 › 01 + assignment *Doing some vector operations* · LA M1 › 04 › 01

## Key ideas (in my own words)

Answer each in 1–2 lines:


## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is a linear combination of vectors:
  - A linear combination is a sum of vectors multiplied by scalar coefficients, such as `2 * [1, 2] + 3 * [3, -1] = [11, 1]`.

- What does `u - v` look like as an arrow:
  - It is the arrow from the tip of `v` to the tip of `u` when both vectors start at the same origin.

- What does the parallelogram rule say about `u + v` and `v + u`:
  - Both vectors end at the same point because vector addition is commutative: `u + v = v + u`.

- What is the span of two vectors, and when is it only a line:
  - The span is all points reachable by linear combinations of the vectors. It is only a line when the vectors are parallel or one is the zero vector.

- What are basis vectors (3Blue1Brown's `i` and `j`):
  - They are the standard unit vectors `[1, 0]` and `[0, 1]`, which point along the x-axis and y-axis.

- How is `A @ p` a linear combination of the columns of `A`:
  - The entries of `p` are the coefficients used to scale the columns of `A`. Adding the scaled columns gives `A @ p`.


## Worked examples by hand

Do these on paper first, then check in NumPy:


## Worked examples by hand

Do these on paper first, then check in NumPy:

1. With `u = [2, 1]` and `v = [-1, 3]`, compute `u - v`, `2u + v` and `3u - 2v`.

   - `u - v = [3, -2]`
   - `2u + v = [3, 5]`
   - `3u - 2v = [8, -3]`

2. Find `a` and `b` so that `a * [1, 0] + b * [1, 1] = [5, 2]`.

   - `a = 3`, `b = 2`

3. Can you reach `[1, 1]` with a mix of `[1, 2]` and `[2, 4]`? Why or why not?

   - No. Both vectors lie on the line `y = 2x`, but `[1, 1]` does not lie on that line.


## Still unclear

-
