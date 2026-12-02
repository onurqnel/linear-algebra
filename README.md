# Linear Algebra (MATH1350, Trent University, Winter 2025)

My worked coursework for a first university linear algebra course, plus a few short NumPy scripts that turn the course's core algorithms into runnable code.

**Course topics:** vector and scalar products and projections, vector spaces, linear independence and bases, systems of linear equations, matrix algebra, determinants, eigenvalues and eigenvectors, Gram-Schmidt and orthogonal projections, and linear transformations (kernel, image, standard matrices).

## What's here

| Path | Contents |
|---|---|
| [`src/linear_algebra.py`](src/linear_algebra.py) | Projection, Gram-Schmidt orthonormalisation and an eigenpair check in NumPy. It includes assert-based self-checks. |
| [`coursework/assignments/`](coursework/assignments) | 10 quizzes and 7 tests (PDFs and scans). |
| [`coursework/exercises/`](coursework/exercises) | 10 exercise sets. |
| [`coursework/seminars/`](coursework/seminars) | 7 seminar sheets. |
| [`coursework/tests/`](coursework/tests) | 4 further tests. |
| [`coursework/course-outline.pdf`](coursework/course-outline.pdf) | Official course outline. |

## Run the code

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/linear_algebra.py   # prints "all checks passed"
```

## Technical notes

- **Gram-Schmidt:** the classical algorithm, which subtracts each earlier basis vector's projection from the next vector. It is easy to read. It loses accuracy on nearly dependent inputs, and modified Gram-Schmidt or QR (`np.linalg.qr`) is the numerically stable alternative.
- **Eigenpairs:** `np.linalg.eig` does the computation. The script then checks `A @ v == λ v` for every pair, so a wrong result fails loudly.

## My role

Sole author of the solutions and code in this repository.

## License

Code is released under the [MIT License](LICENSE). The course outline, test and quiz sheets and seminar material come from the course and its instructor, and the license does not cover them.
