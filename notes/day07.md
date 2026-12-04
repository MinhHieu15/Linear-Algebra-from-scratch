# Day 07 — Dot product and length

**Watched:** 3Blue1Brown Ch 9 *Dot products and duality* · LA M2 › 01 › 01 · LA M2 › 02 › 01 (modulus, inner product)

## Key ideas (in my own words)

Answer each in 1–2 lines:

- What is the dot product of two vectors, and how do I compute it:
The dot product is a number obtained by multiplying corresponding components and adding the results: u · v = u₁v₁ + u₂v₂ + ... + uₙvₙ.
- What is the length (modulus) of a vector, and how is it Pythagoras:
The length of a vector is the square root of the sum of its squared components: |v| = √(v₁² + v₂² + ... + vₙ²). It is based on the Pythagorean theorem.
- Why is `v . v` equal to `|v|**2`:
Because each component is multiplied by itself, so v · v = v₁² + v₂² + ... + vₙ² = |v|².
- What do a positive, zero, or negative dot product tell me about two arrows:
Positive means the angle is acute, zero means the vectors are perpendicular (90°), and negative means the angle is obtuse.
- Why does the order not matter: `u . v = v . u`:
Because multiplication is commutative, swapping the corresponding components does not change the sum.

## Worked examples by hand

Do these on paper first, then check in NumPy:

1. With `u = [2, 1]` and `v = [-1, 3]`, compute `u . v`, `|u|` and `|v|`.
u · v = 2(-1) + 1(3) = 1

|u| = √(2² + 1²) = √5

|v| = √((-1)² + 3²) = √10

2. Find the length of `[2, 3, 6]`.
|v| = √(2² + 3² + 6²)
    = √(4 + 9 + 36)
    = √49
    = 7
3. Find `k` so that `[1, k] . [2, 4] = 0`. What does this mean for the two arrows?
1(2) + k(4) = 0

2 + 4k = 0

4k = -2

k = -1/2
## Still unclear

-
