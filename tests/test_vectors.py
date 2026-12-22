"""Tests for linalg/vectors.py, checked against NumPy.
"""

import numpy as np
import pytest

from linalg.vectors import (
    add,
    angle,
    as_vector,
    change_basis_orthogonal,
    cosine_similarity,
    dot,
    is_linearly_independent,
    is_zero_vector,
    linear_combination,
    norm,
    scalar_projection,
    scale,
    sub,
    vector_projection,
    vectors_close,
)

DAY5 = pytest.mark.skip(reason="Day 5: delete the @DAY5 lines when done")
DAY6 = pytest.mark.skip(reason="Day 6: delete the @DAY6 lines when done")
DAY7 = pytest.mark.skip(reason="Day 7: delete the @DAY7 lines when done")
DAY8 = pytest.mark.skip(reason="Day 8: delete the @DAY8 lines when done")
DAY9 = pytest.mark.skip(reason="Day 9: delete the @DAY9 lines when done")
DAY10 = pytest.mark.skip(reason="Day 10: delete the @DAY10 lines when done")
DAY11 = pytest.mark.skip(reason="Day 11: delete the @DAY11 lines when done")
DAY14 = pytest.mark.skip(reason="Day 14: delete the @DAY14 lines when done")




def test_as_vector_from_list():
    v = as_vector([1, 2, 3])
    assert v.dtype == float
    np.testing.assert_array_equal(v, np.array([1.0, 2.0, 3.0]))


def test_as_vector_rejects_2d():
    with pytest.raises(ValueError):
        as_vector([[1, 2], [3, 4]])

def test_as_vector_rejects_scalar():
    with pytest.raises(ValueError):
        as_vector(2)


def test_is_zero_vector_true_for_exact_zeros():
    assert is_zero_vector([0, 0, 0])



def test_is_zero_vector_true_for_tiny_values():
    assert is_zero_vector([1e-12, -3e-11])



def test_is_zero_vector_false_for_small_but_real_values():
    assert not is_zero_vector([0.0, 0.001])



def test_vectors_close_ignores_rounding():
    assert vectors_close([0.1 + 0.2, 1.0], [0.3, 1.0])



def test_vectors_close_false_when_different():
    assert not vectors_close([1.0, 2.0], [1.0, 2.1])


 
def test_vectors_close_matches_numpy():
    rng = np.random.default_rng(0)
    u = rng.normal(size=5)
    for v in (u + 1e-12, u + 1e-3):
        assert vectors_close(u, v) == np.allclose(u, v, rtol=0, atol=1e-10)



def test_vectors_close_rejects_different_lengths():
    with pytest.raises(ValueError):
        vectors_close([1, 2], [1, 2, 3])


def test_is_zero_vector_false_for_negative_values():
    assert not is_zero_vector([-5., 0.0])


# ---- Day 5: add and scale ----


def test_add_small_example():
    np.testing.assert_array_equal(add([1, 2], [3, -1]), np.array([4.0, 1.0]))



def test_add_matches_numpy():
    rng = np.random.default_rng(5)
    u = rng.normal(size=6)
    v = rng.normal(size=6)
    np.testing.assert_allclose(add(u, v), u + v)



def test_add_rejects_different_lengths():
    with pytest.raises(ValueError):
        add([1, 2], [1, 2, 3])



def test_scale_small_example():
    np.testing.assert_array_equal(scale(3, [1, 2]), np.array([3.0, 6.0]))



def test_scale_matches_numpy():
    rng = np.random.default_rng(5)
    v = rng.normal(size=6)
    for k in (2.5, -1.0, 0.0):
        np.testing.assert_allclose(scale(k, v), k * v)



def test_scale_does_not_change_input():
    v = np.array([1.0, 2.0, 3.0])
    scale(10, v)
    np.testing.assert_array_equal(v, np.array([1.0, 2.0, 3.0]))

def test_add_opposite_gives_zero():
    v = np.array([1.5, -2.0, 3.0])
    is_zero_vector(add(v, scale(-1,v)))


# ---- Day 6: sub and linear_combination ----


def test_sub_small_example():
    np.testing.assert_array_equal(sub([1, 2], [3, -1]), np.array([-2.0, 3.0]))


def test_sub_matches_numpy():
    rng = np.random.default_rng(6)
    u = rng.normal(size=6)
    v = rng.normal(size=6)
    np.testing.assert_allclose(sub(u, v), u - v)


def test_sub_rejects_different_lengths():
    with pytest.raises(ValueError):
        sub([1, 2], [1, 2, 3])


def test_linear_combination_small_example():
    result = linear_combination([2, 3], [[1, 0], [0, 1]])
    np.testing.assert_array_equal(result, np.array([2.0, 3.0]))


def test_linear_combination_matches_numpy():
    rng = np.random.default_rng(6)
    coeffs = rng.normal(size=3)
    vectors = rng.normal(size=(3, 5))
    np.testing.assert_allclose(linear_combination(coeffs, vectors), coeffs @ vectors)


def test_linear_combination_of_columns_is_matrix_times_vector():
    A = np.array([[1, 1, 1], [3, 2, 1], [2, 1, 2]])
    p = np.array([1, 2, 3])
    columns = [A[:, j] for j in range(3)]
    np.testing.assert_allclose(linear_combination(p, columns), A @ p)


def test_linear_combination_rejects_wrong_number_of_coeffs():
    with pytest.raises(ValueError):
        linear_combination([1, 2], [[1, 0]])

def test_sub_self_gives_zero():
    v = np.array([1.5, -2., 3.])
    assert is_zero_vector(sub(v,v))


# ---- Day 7: dot and norm ----
def test_dot_small_example():
    assert dot([1, 2, 3], [4, -5, 6]) == 12.0

def test_dot_matches_numpy():
    rng = np.random.default_rng(7)
    u = rng.normal(size=6)
    v = rng.normal(size=6)
    np.testing.assert_allclose(dot(u, v), np.dot(u, v))

def test_dot_rejects_different_lengths():
    with pytest.raises(ValueError):
        dot([1, 2], [1, 2, 3])


def test_dot_is_symmetric():
    rng = np.random.default_rng(7)
    u = rng.normal(size=5)
    v = rng.normal(size=5)
    assert np.isclose(dot(u, v), dot(v, u))


def test_norm_small_example():
    assert norm([3, 4]) == 5.0


def test_norm_matches_numpy():
    rng = np.random.default_rng(7)
    v = rng.normal(size=6)
    np.testing.assert_allclose(norm(v), np.linalg.norm(v))


def test_dot_with_itself_is_norm_squared():
    rng = np.random.default_rng(7)
    v = rng.normal(size=6)
    assert np.isclose(dot(v, v), norm(v) ** 2)

def test_norm_of_scaled_vector():
    v = np.array([1.0, 2.0, 2.0])
    assert np.isclose(norm(scale(-3,v)), 3*norm(v))


# ---- Day 8: cosine similarity and angle ----

def test_cosine_similarity_small_example():
    assert np.isclose(cosine_similarity([1, 0], [1, 1]), 1 / np.sqrt(2))

def test_cosine_similarity_matches_numpy():
    rng = np.random.default_rng(8)
    u = rng.normal(size=6)
    v = rng.normal(size=6)
    expected = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
    np.testing.assert_allclose(cosine_similarity(u, v), expected)

def test_cosine_similarity_ignores_length():
    u = np.array([1.0, 2.0, 3.0])
    v = np.array([4.0, -5.0, 6.0])
    assert np.isclose(cosine_similarity(10 * u, v), cosine_similarity(u, v))

def test_cosine_similarity_rejects_zero_vector():
    with pytest.raises(ValueError):
        cosine_similarity([0, 0], [1, 2])

def test_angle_small_example():
    assert np.isclose(angle([1, 0], [0, 2]), np.pi / 2)

def test_angle_matches_numpy():
    rng = np.random.default_rng(8)
    u = rng.normal(size=6)
    v = rng.normal(size=6)
    cos = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
    np.testing.assert_allclose(angle(u, v), np.arccos(cos))


def test_angle_of_parallel_vectors_is_zero_not_nan():
    # Without np.clip the cosine here is 1.0000000000000002 and arccos gives nan.
    u = np.array([0.3, 0.7])
    assert angle(u, 3 * u) == 0.0

def test_cosine_of_opposite_vectors():
    v = np.array([1.0, 2.0])
    assert np.isclose(cosine_similarity(v, scale(-1, v)), -1)


# ---- Day 9: scalar and vector projection ----
def test_scalar_projection_small_example():
    assert np.isclose(scalar_projection([10, 5], [3, 4]), 10.0)
def test_scalar_projection_matches_numpy():
    rng = np.random.default_rng(9)
    s = rng.normal(size=6)
    r = rng.normal(size=6)
    np.testing.assert_allclose(scalar_projection(s, r), np.dot(r, s) / np.linalg.norm(r))
def test_scalar_projection_rejects_zero_r():
    with pytest.raises(ValueError):
        scalar_projection([1, 2], [0, 0])
def test_vector_projection_small_example():
    np.testing.assert_allclose(vector_projection([10, 5], [3, 4]), np.array([6.0, 8.0]))
def test_vector_projection_matches_numpy():
    rng = np.random.default_rng(9)
    s = rng.normal(size=6)
    r = rng.normal(size=6)
    expected = (np.dot(r, s) / np.dot(r, r)) * r
    np.testing.assert_allclose(vector_projection(s, r), expected)
def test_vector_projection_leftover_is_perpendicular():
    rng = np.random.default_rng(9)
    s = rng.normal(size=6)
    r = rng.normal(size=6)
    leftover = s - vector_projection(s, r)
    assert np.isclose(np.dot(leftover, r), 0.0)
def test_vector_projection_rejects_zero_r():
    with pytest.raises(ValueError):
        vector_projection([1, 2], [0, 0])

def test_projection_twice_changes_nothing():
    rng = np.random.default_rng(9)

    s = rng.random(3)
    r = rng.random(3)

    p = vector_projection(s, r)

    np.testing.assert_allclose(vector_projection(p, r), p)


# ---- Day 10: change of basis via projection ----


def random_orthogonal_basis(rng, n):
    # Columns of Q from QR are at right angles; give each a different length.
    q, _ = np.linalg.qr(rng.normal(size=(n, n)))
    lengths = rng.uniform(0.5, 3.0, size=n)
    return [lengths[i] * q[:, i] for i in range(n)]


def test_change_basis_small_example():
    coords = change_basis_orthogonal([3, 4], [[2, 1], [-2, 4]])
    np.testing.assert_allclose(coords, np.array([2.0, 0.5]))


def test_change_basis_matches_numpy():
    rng = np.random.default_rng(10)
    basis = random_orthogonal_basis(rng, 4)
    v = rng.normal(size=4)
    # The coordinates c solve B c = v, where the columns of B are the basis vectors.
    expected = np.linalg.solve(np.column_stack(basis), v)
    np.testing.assert_allclose(change_basis_orthogonal(v, basis), expected)


def test_change_basis_rebuilds_v():
    rng = np.random.default_rng(10)
    basis = random_orthogonal_basis(rng, 3)
    v = rng.normal(size=3)
    coords = change_basis_orthogonal(v, basis)
    np.testing.assert_allclose(linear_combination(coords, basis), v)


def test_change_basis_standard_basis_gives_v():
    v = np.array([5.0, -1.0, 2.0])
    np.testing.assert_allclose(change_basis_orthogonal(v, np.eye(3)), v)


def test_change_basis_rejects_non_orthogonal_basis():
    with pytest.raises(ValueError):
        change_basis_orthogonal([3, 4], [[1, 0], [1, 1]])


def test_change_basis_rejects_zero_basis_vector():
    with pytest.raises(ValueError):
        change_basis_orthogonal([3, 4], [[1, 0], [0, 0]])

# ---- Day 11: linear independence (2D/3D) ----


def numpy_rank(vectors):
    return np.linalg.matrix_rank(np.column_stack(vectors))


def test_independent_small_examples():
    assert is_linearly_independent([[2, 1], [-2, 4]])
    assert not is_linearly_independent([[1, 2], [3, 6]])


def test_independent_3d_matches_numpy():
    rng = np.random.default_rng(11)
    vectors = list(rng.normal(size=(3, 3)))
    assert numpy_rank(vectors) == 3
    assert is_linearly_independent(vectors)


def test_dependent_3d_matches_numpy():
    rng = np.random.default_rng(11)
    a, b = rng.normal(size=(2, 3))
    vectors = [a, b, 2 * a - b]
    assert numpy_rank(vectors) == 2
    assert not is_linearly_independent(vectors)


def test_two_vectors_in_3d_match_numpy():
    rng = np.random.default_rng(11)
    u, v = rng.normal(size=(2, 3))
    assert is_linearly_independent([u, v]) == (numpy_rank([u, v]) == 2)
    assert not is_linearly_independent([u, -3 * u])


def test_more_vectors_than_dimensions_is_dependent():
    assert not is_linearly_independent([[1, 0], [0, 1], [1, 1]])


def test_zero_vector_is_dependent():
    assert not is_linearly_independent([[0, 0]])
    assert not is_linearly_independent([[1, 0, 0], [0, 0, 0]])
    assert is_linearly_independent([[0, 1]])


def test_independent_rejects_different_lengths():
    with pytest.raises(ValueError):
        is_linearly_independent([[1, 2], [1, 2, 3]])


def test_independent_rejects_empty_list():
    with pytest.raises(ValueError):
        is_linearly_independent([])


# ---- Day 14: plain Python numbers and booleans ----
# np.float64 is a subclass of float, so these use type(x) is float, not isinstance.


@DAY14
def test_dot_returns_plain_float():
    rng = np.random.default_rng(14)
    u, v = rng.normal(size=(2, 4))
    result = dot(u, v)
    assert type(result) is float
    assert np.isclose(result, np.dot(u, v))


@DAY14
def test_norm_returns_plain_float():
    rng = np.random.default_rng(14)
    v = rng.normal(size=4)
    result = norm(v)
    assert type(result) is float
    assert np.isclose(result, np.linalg.norm(v))


@DAY14
def test_cosine_similarity_returns_plain_float():
    rng = np.random.default_rng(14)
    u, v = rng.normal(size=(2, 4))
    result = cosine_similarity(u, v)
    assert type(result) is float
    assert np.isclose(result, np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))


@DAY14
def test_angle_returns_plain_float():
    u = np.array([1.0, 0.0])
    v = np.array([1.0, 1.0])
    result = angle(u, v)
    assert type(result) is float
    assert np.isclose(result, np.pi / 4)


@DAY14
def test_scalar_projection_returns_plain_float():
    rng = np.random.default_rng(14)
    s, r = rng.normal(size=(2, 4))
    result = scalar_projection(s, r)
    assert type(result) is float
    assert np.isclose(result, np.dot(r, s) / np.linalg.norm(r))


@DAY14
def test_is_zero_vector_returns_plain_bool():
    for v in ([0.0, 1e-12], [0.0, 0.001]):
        result = is_zero_vector(v)
        assert type(result) is bool
        assert result == np.allclose(v, 0.0, rtol=0, atol=1e-10)


@DAY14
def test_vectors_close_returns_plain_bool():
    u = np.array([1.0, 2.0])
    for v in (u + 1e-12, u + 1e-3):
        result = vectors_close(u, v)
        assert type(result) is bool
        assert result == np.allclose(u, v, rtol=0, atol=1e-10)
