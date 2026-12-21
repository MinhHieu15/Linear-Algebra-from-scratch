# Linear Algebra from scratch

![tests](https://github.com/MinhHieu15/Linear-Algebra-from-scratch/actions/workflows/test.yml/badge.svg)

Implementing linear algebra from scratch in Python and NumPy: vectors, matrices, solving linear systems, inverses, determinants, change of basis, Gram–Schmidt, eigenvalues, QR and SVD.

60-day plan: [ROADMAP.md](ROADMAP.md). One new function per day, each with tests checked against `np.linalg`.

## Layout

```
linalg/      the library (no np.linalg inside)
tests/       pytest, results checked against NumPy
notebooks/   experiments and plots: dayXX_<topic>.ipynb
notes/       theory notes: dayXX.md (template: notes/_template.md)
```

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

## Progress

| Day | Topic | Code | Notes |
|---|---|---|---|
| 01 | NumPy basics, repo setup | [notebook](notebooks/day01_numpy.ipynb) | [notes](notes/day01.md) |
| 02 | Indexing, masks, broadcasting, `as_vector` | [notebook](notebooks/day02_indexing.ipynb) · [vectors.py](linalg/vectors.py) | [notes](notes/day02.md) |
| 03 | NumPy exercises, `is_zero_vector`, `vectors_close` | [notebook](notebooks/day03_exercises.ipynb) · [vectors.py](linalg/vectors.py) | [notes](notes/day03.md) |
| 04 | Why linear algebra: apples & bananas, parameter space | [notebook](notebooks/day04_parameter_space.ipynb) | [notes](notes/day04.md) |
| 05 | Vector add and scale | [notebook](notebooks/day05_add_scale.ipynb) · [vectors.py](inalg/vectors.py) | [notes](notes/day05.md) |
| 07 | Dot product and L2 norm | [notebook](notebooks/day07_dot_norm.ipynb) | [notes](notes/day07.md) |
| 08 | Angle and cosine similarity | [notebook](notebooks/day08_cosine.ipynb) | [notes](notes/day08.md) |
| 09 | Scalar and vector projection | [notebook](notebooks/day09_projection.ipynb) | [notes](notes/day09.md) |
| 10 | Change of basis via projection | [notebook](notebooks/day10_change_basis.ipynb) · [vectors.py](inalg/vectors.py) | [notes](notes/day10.md) |
| 11 | Linear independence check (2D/3D) | [notebook](notebooks/day11_linear_independence.ipynb) · [vectors.py](inalg/vectors.py) | [notes](notes/day11.md) |
| 12 | Projecting noisy data onto a line | [notebook](notebooks/day12_projecting_data.ipynb) | [notes](notes/day12.md) |
| 13 | Module 2 assessment in code | [notebook](notebooks/day13_assessment.ipynb) | [notes](notes/day13.md) |
