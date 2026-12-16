"""Vector operations (Phase 1, Days 2–14).

Rule: never call np.linalg in this file. np.linalg is only used in tests, as the reference.
"""

import numpy as np


def as_vector(x):
    """Day 2: convert a list or array into a 1D float array.

     Raise ValueError if the input is not 1-dimensional.

    >>> as_vector([1, 2, 3])
    array([1., 2., 3.])
    """
    x = np.asarray(x, dtype = float)
    if x.ndim != 1:
        raise ValueError("Input must be 1-dimensional")
    return x


def is_zero_vector(v, tol=1e-10):
    """Day 3: return True if every entry of v is within tol of zero.

    Floats carry tiny rounding errors, so never test with == 0.
    Remember Day 2, Task 3.3: compare the *absolute value* with tol.

    >>> is_zero_vector([1e-12, -3e-11])
    True
    >>> is_zero_vector([0.0, 0.001])
    False
    """
    v = as_vector(v)
    return np.all(np.abs(v) < tol)


def vectors_close(u, v, tol=1e-10):
    """Day 3: return True if u and v have the same length and every pair of
    entries differs by less than tol.

    Raise ValueError if the lengths differ (comparing a 2D vector with a 3D
    vector is a bug in the caller, not a False answer).

    >>> vectors_close([0.1 + 0.2, 1.0], [0.3, 1.0])
    True
    """
    u = as_vector(u)
    v = as_vector(v)
    if u.shape != v.shape:
        raise ValueError("Vectors must have the same length")
    return np.all(np.abs(u - v) < tol)


def add(u, v):
    """Day 5: return the vector u + v, built with a for loop.

    Add the entries one by one: result[i] = u[i] + v[i].
    Do not write u + v on whole arrays here (that is what the tests compare against).
    Raise ValueError if the lengths differ.

    >>> add([1, 2], [3, -1])
    array([4., 1.])
    """
    u = as_vector(u)
    v = as_vector(v)
    if u.shape != v.shape:
        raise ValueError("Vectors must have the same length")
    result = np.zeros(len(u))
    for i in range(len(u)):
        result[i] = u[i] + v[i]
    return result



def scale(k, v):
    """Day 5: return the vector k * v (k is a number), built with a for loop.

    Multiply the entries one by one: result[i] = k * v[i].

    >>> scale(3, [1, 2])
    array([3., 6.])
    """
    v = as_vector(v)
    result = np.zeros(len(v))
    for i in range(len(v)):
        result[i] = k * v[i]
    return result


def sub(u, v):
    """Day 6: return the vector u - v.

    Build it from your own functions: u - v is u + (-1) * v.
    Raise ValueError if the lengths differ.

    >>> sub([1, 2], [3, -1])
    array([-2.,  3.])
    """
    u = as_vector(u)
    v = as_vector(v)
    if u.shape != v.shape:
        raise ValueError("Vectors must have the same length")
    result = add(u, scale(-1,v))
    return result


def linear_combination(coeffs, vectors):
    """Day 6: return c0 * v0 + c1 * v1 + ... for coeffs [c0, c1, ...]
    and vectors [v0, v1, ...].

    Start from a zero vector and loop: result = add(result, scale(c, v)).
    Raise ValueError if the number of coeffs is not the number of vectors.

    >>> linear_combination([2, 3], [[1, 0], [0, 1]])
    array([2., 3.])
    """
    if len(coeffs) != len(vectors):
        raise ValueError("Need one coefficient per vector")
    result = np.zeros(len(vectors[0]))
    for i in range(len(vectors)):
        result = add(result, scale(coeffs[i], vectors[i]))
    return result


def dot(u, v):
    """Day 7: return the dot product u . v = u[0]*v[0] + u[1]*v[1] + ...

    Start from total = 0.0 and add u[i] * v[i] in a for loop.
    Do not use np.dot or @ here (that is what the tests compare against).
    Raise ValueError if the lengths differ.

    >>> dot([1, 2, 3], [4, -5, 6])
    12.0
    """
    u = as_vector(u)
    v = as_vector(v)
    if len(u) != len(v):
        raise ValueError("Vectors must have the same length!")
    total = 0.0
    for i in range(len(u)):
        total = total + u[i] * v[i]
    return total


def norm(v):
    """Day 7: return the length (L2 norm) of v: the square root of v . v.

    Build it from your own dot and np.sqrt. Never np.linalg.norm here.

    >>> norm([3, 4])
    5.0
    """
    v = as_vector(v)
    return np.sqrt(np.dot(v,v))


def cosine_similarity(u, v):
    """Day 8: return cos(theta) = (u . v) / (|u| * |v|), a number from -1 to 1.

    Build it from your own dot and norm.
    Raise ValueError if u or v is the zero vector (it has no direction).
    Use is_zero_vector for that check.

    >>> cosine_similarity([1, 0], [-2, 0])
    -1.0
    """
    u = as_vector(u)
    v = as_vector(v)
    if is_zero_vector(u) or is_zero_vector(v):
        raise ValueError('Zero vector has no direction')
    return dot(u,v) / (norm(u)*norm(v))


def angle(u, v):
    """Day 8: return the angle between u and v in radians, from 0 to pi.

    Use np.arccos on your own cosine_similarity. Rounding can give 1.0000000000000002,
    and np.arccos of that is nan, so first clip the cosine to [-1, 1] with np.clip.

    >>> angle([1, 0], [0, 2])
    1.5707963267948966
    """
    return np.arccos(np.clip(cosine_similarity(u, v), -1.0, 1.0))


def scalar_projection(s, r):
    """Day 9: return the scalar projection of s onto r: (r . s) / |r|.

    It is the signed length of the shadow of s on the line of r.
    It is negative when the angle between s and r is more than 90 degrees.
    Build it from your own dot and norm.
    Raise ValueError if r is the zero vector (there is no line to project onto).

    >>> scalar_projection([10, 5], [3, 4])
    10.0
    """
    s = as_vector(s)
    r = as_vector(r)
    if is_zero_vector(r):
        raise ValueError('There is no line to project onto')
    return dot(r,s) / norm(r)



def vector_projection(s, r):
    """Day 9: return the vector projection of s onto r: ((r . s) / (r . r)) * r.

    It is the shadow of s on the line of r, as a vector that points along r.
    Build it from your own dot and scale.
    Raise ValueError if r is the zero vector.

    >>> vector_projection([10, 5], [3, 4])
    array([6., 8.])
    """
    s = as_vector(s)
    r = as_vector(r)
    if is_zero_vector(r):
        raise ValueError('There is no line to project onto')
    return scale(dot(r,s)/dot(r,r), r)


def change_basis_orthogonal(v, basis):
    """Day 10: return the coordinates of v in an orthogonal basis.

    basis is a list of vectors [b0, b1, ...] that are all at a right angle to each other.
    The coordinate along b_i is (v . b_i) / (b_i . b_i): the number in front of b_i
    in the vector projection of v onto b_i (Day 9).
    Build it from your own dot.
    Raise ValueError if a basis vector is the zero vector, or if two basis vectors
    are not at a right angle (use a tolerance, not == 0).

    >>> change_basis_orthogonal([3, 4], [[2, 1], [-2, 4]])
    array([2. , 0.5])
    """
    v = as_vector(v)
    vectors = [as_vector(b) for b in basis]
    for b in vectors:
        if is_zero_vector(b):
            raise ValueError("Basis vector must not be the zero vector")
    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            if abs(dot(vectors[i], vectors[j])) > 1e-10:
                raise ValueError("Basis vectors must be at right angles")
    coords = np.zeros(len(vectors))
    for i, b in enumerate(vectors):
        coords[i] = dot(v, b) / dot(b, b)
    return coords


def is_linearly_independent(vectors, tol=1e-10):
    """Day 11: return True if no vector in the list is a combination of the others.

    This is the "naive" version for small cases. Day 46 rewrites it with rank.
    Steps:
    - turn each vector into a vector with as_vector; raise ValueError if the list is
      empty or the vectors have different lengths
    - more vectors than entries (for example 3 vectors in 2D): always dependent, so False
    - 1 vector: independent unless it is the zero vector
    - 2 vectors (any length): independent unless one is the zero vector or they lie on
      the same line (Day 8: |cos| = 1, or the 2D determinant u0*v1 - u1*v0 is 0)
    - 3 vectors of length 3: independent unless the determinant (triple product
      u . (v x w), written out by hand) is within tol of 0
    - any other case: raise ValueError (not supported yet)
    Never call np.linalg here.

    >>> is_linearly_independent([[2, 1], [-2, 4]])
    True
    >>> is_linearly_independent([[1, 2], [3, 6]])
    False
    """
    if len(vectors) == 0:
        raise ValueError("Need at least one vector")
    vectors = [as_vector(v) for v in vectors]
    n = len(vectors[0])
    for v in vectors:
        if len(v) != n:
            raise ValueError("Vectors must have the same length")

    if len(vectors) > n:
        return False
    for v in vectors:
        if is_zero_vector(v, tol):
            return False

    if len(vectors) == 1:
        return True
    if len(vectors) == 2:
        u, v = vectors
        return bool(abs(abs(cosine_similarity(u, v)) - 1) > tol)
    if len(vectors) == 3 and n == 3:
        u, v, w = vectors
        cross = [v[1] * w[2] - v[2] * w[1],
                 v[2] * w[0] - v[0] * w[2],
                 v[0] * w[1] - v[1] * w[0]]
        det = 0.0
        for i in range(3):
            det = det + u[i] * cross[i]
        return bool(abs(det) > tol)
    raise ValueError("Not supported yet: use rank (Day 46)")


