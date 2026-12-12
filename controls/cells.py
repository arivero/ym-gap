"""Numerical checks of the local SU(3) gauge slice, not equilibrium samples."""
from itertools import combinations, product
import numpy as np

from wilson import adj, basis


def shift(x, axis, step=1):
    return x[:axis]+(x[axis]+step,)+x[axis+1:]


def interior(x, length):
    return min(x) > 0 and max(x) < length


def geometry(length):
    sites = list(product(range(length+1), repeat=4))
    edges = [(x, k) for x in sites for k in range(4) if x[k] < length]
    index = {e: n for n, e in enumerate(edges)}
    faces = np.array([[index[x, i], index[shift(x, i), j],
                       index[shift(x, j), i], index[x, j]]
                      for x in sites for i, j in combinations(range(4), 2)
                      if max(x[i], x[j]) < length])
    return sites, edges, index, faces


def charts(length, edges):
    """Scalar variation matrix, with one column for each independent log."""
    columns = {}
    entries = []
    for i, (x, k) in enumerate(edges):
        if not (interior(x, length) or interior(shift(x, k), length)):
            continue
        key = (x, k) if k else (x[1:], 0)
        j = columns.setdefault(key, len(columns))
        entries.append((i, j, 1. if k else length**-.5))
    result = np.zeros((len(edges), len(columns)))
    for i, j, value in entries:
        result[i, j] = value
    return result


def group_exp(a):
    eig, vec = np.linalg.eigh(-1j*a)
    return (vec*np.exp(1j*eig)[..., None, :]) @ adj(vec)


def group_log(u):
    # The tests use only matrices near the identity in this chart.
    eig, vec = np.linalg.eig(u)
    result = (vec*(1j*np.angle(eig))[..., None, :]) @ np.linalg.inv(vec)
    result = (result-adj(result))/2
    np.testing.assert_allclose(np.trace(result, axis1=-2, axis2=-1), 0, atol=1e-10)
    return result


def gauge(links, frames, edges):
    start = np.array([frames[x] for x, _ in edges])
    end = np.array([frames[shift(x, axis)] for x, axis in edges])
    return start @ links @ adj(end)


def spread(length, ref, links, sites, edges, index):
    # Monotone paths, with the height coordinate appended last.
    reference = {}
    for x in sites:
        if not any(x):
            reference[x] = np.eye(3)
        else:
            axis = next(k for k in (0, 3, 2, 1) if x[k])
            prev = shift(x, axis, -1)
            reference[x] = reference[prev] @ ref[index[prev, axis]]
    frames = reference.copy()
    for x in sites:
        if interior(x, length):
            prev = shift(x, 0, -1)
            frames[x] = frames[prev] @ links[index[prev, 0]]

    axial = gauge(links, frames, edges)
    rotations = {x: np.eye(3) for x in sites}
    for y in product(range(1, length), repeat=3):
        v = axial[index[(length-1,)+y, 0]]
        b = group_log(v)
        for t in range(1, length):
            rotations[(t,)+y] = group_exp(-t*b/length)
    result = gauge(axial, rotations, edges)
    for y in product(range(length+1), repeat=3):
        column = np.array([result[index[(t,)+y, 0]] for t in range(length)])
        np.testing.assert_allclose(column-column[0], 0, atol=1e-12)
    return result


def run(length):
    sites, edges, index, faces = geometry(length)
    matrix = charts(length, edges)
    np.testing.assert_allclose(matrix.T @ matrix, np.eye(matrix.shape[1]), atol=1e-13)
    curl = matrix[faces[:, 0]]+matrix[faces[:, 1]]-matrix[faces[:, 2]]-matrix[faces[:, 3]]
    eigenvalues, eigenvectors = np.linalg.eigh(curl.T @ curl)
    bottom = eigenvalues[0]
    np.testing.assert_allclose(bottom, 4*np.sin(np.pi/(2*length))**2, rtol=2e-12)
    if length**2*bottom < 1-1e-10:
        raise ArithmeticError("curl coercivity")

    rng = np.random.default_rng(20261213+length)
    generators = basis()

    def algebra(count, size):
        return np.einsum("ni,ijk->njk", size*rng.normal(size=(count, 8)), generators)

    ref = group_exp(algebra(len(edges), .0004/length**2))
    changes = group_exp(algebra(len(edges), .0003/length**2))
    fixed = np.count_nonzero(matrix, axis=1) == 0
    changes[fixed] = np.eye(3)
    links = changes @ ref
    raw_frames = group_exp(algebra(len(sites), 1.))
    frames = {x: r if interior(x, length) else np.eye(3) for x, r in zip(sites, raw_frames)}
    result = spread(length, ref, links, sites, edges, index)
    transformed = spread(length, ref, gauge(links, frames, edges), sites, edges, index)
    np.testing.assert_allclose(result, transformed, atol=2e-12, rtol=0)
    logs = group_log(result)
    direction = eigenvectors[:, 0]
    w = (matrix @ direction)[:, None, None]*generators[0]
    torsion = logs[faces[:, 0]]+logs[faces[:, 1]]-logs[faces[:, 2]]-logs[faces[:, 3]]
    if np.max(np.linalg.norm(torsion, axis=(1, 2))) > .05/length**2:
        raise ArithmeticError("curl chart")

    def action(u):
        a, b, c, d = [u[faces[:, col]] for col in range(4)]
        hol = a @ b @ adj(c) @ adj(d)
        return np.sum(np.abs(hol-np.eye(3))**2)/6.

    np.testing.assert_allclose(action(links), action(result), rtol=1e-10)
    value = action(group_exp(logs))
    def second(step):
        return (action(group_exp(logs+step*w))+action(group_exp(logs-step*w))
                -2*value)/step**2
    hessian = (4*second(.001)-second(.002))/3
    if abs(hessian-bottom/3) > .005*bottom:
        raise ArithmeticError("near-flat directional Hessian")
    print(f"L={length}  columns={matrix.shape[1]:4}  L² curl bottom={length**2*bottom:.8f}"
          f"  3 Hessian / curl bottom={3*hessian/bottom:.9f}")


if __name__ == "__main__":
    for length in (2, 3, 4, 5):
        run(length)
