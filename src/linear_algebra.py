"""Small NumPy demos of core linear-algebra ideas from MATH1350.

Run `python src/linear_algebra.py` to execute the self-checks.
"""
import numpy as np


def project(v, onto):
    """Orthogonal projection of v onto the vector `onto`."""
    return (v @ onto) / (onto @ onto) * onto


def gram_schmidt(vectors):
    """Orthonormal basis for the span of the (linearly independent) row vectors."""
    basis = []
    for v in np.asarray(vectors, dtype=float):
        for b in basis:
            v = v - project(v, b)
        basis.append(v / np.linalg.norm(v))
    return np.array(basis)


def check_eigenpairs(A):
    """Return the eigenvalues of A after asserting A @ v == lambda * v for each pair."""
    vals, vecs = np.linalg.eig(A)
    for lam, v in zip(vals, vecs.T):
        assert np.allclose(A @ v, lam * v)
    return vals


if __name__ == "__main__":
    q = gram_schmidt([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    assert np.allclose(q @ q.T, np.eye(3)), "rows should be orthonormal"

    p = project(np.array([3.0, 4.0]), np.array([1.0, 0.0]))
    assert np.allclose(p, [3.0, 0.0])

    vals = check_eigenpairs(np.array([[2.0, 0.0], [0.0, 3.0]]))
    assert sorted(vals) == [2.0, 3.0]
    print("all checks passed")
