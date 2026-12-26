"""Finite cube diagnostics: row dynamics vs independent conductance and event constructions."""

import numpy as np
from scipy.linalg import expm, solve
from scipy.stats import poisson


def row_generator(depth, alpha):
    nodes = len(depth)
    n = nodes.bit_length() - 1
    G = np.zeros((nodes, nodes))
    for x in range(nodes):
        for j in range(n):
            y = x ^ (1 << j)
            G[x, y] = np.exp(min(0.0, (depth[y] - depth[x]) / alpha))
        G[x, x] = -G[x].sum()
    return G


def network(depth, alpha, T):
    n = int(np.log2(len(depth)))
    v = np.exp((depth - np.log(n)) / alpha)
    z = np.arange(len(depth))
    diff = z[:, None] ^ z[None, :]
    adj = ((diff & (diff - 1)) == 0) & (diff != 0)
    W = np.minimum(v[:, None], v) * adj
    S = W.sum(axis=1)
    return np.diag(S) - W, S, v / T


def test(n, alpha, T, t, s, lamb, rng):
    depth = rng.exponential(size=2**n)
    uniform = np.ones(2**n) / (2**n)
    G = row_generator(depth, alpha)
    L, S, u = network(depth, alpha, T)
    assert np.max(abs(L + u[:, None] * T * G)) < 1e-10
    rho = uniform @ expm(t * T * G)
    same = rho @ np.diag(expm(s * T * G))
    reward = np.exp(-s * S / u)
    silent = rho @ reward
    assert 0 < silent < same < 1
    alt = uniform @ solve(L + lamb * np.diag(u), lamb * u * reward, assume_a="pos")
    # Poisson proposals: independent uniform spin choice, followed by
    # Metropolis accept/reject, including rejections in the step count.
    P = np.eye(2**n) + G / n
    assert np.min(P) > -1e-14
    b = uniform.copy()
    event = 0.0
    p = lamb / (lamb + n * T)
    geom = 0.0
    max_steps = max(
        int(np.ceil(36 / (-np.log(1 - p)))), int(poisson.isf(1.0e-15, n * T * t)) + 1
    )
    w = poisson.pmf(np.arange(max_steps), n * T * t)
    for j in range(max_steps):
        # No actual departures during the followup Poisson interval
        g = b @ np.exp((np.diag(P) - 1) * s * T * n)
        event += w[j] * g
        geom += (1 - p) ** j * p * g
        b = b @ P
    assert abs(event - silent) < 2e-11 and abs(geom - alt) < 2e-11
    assert abs(rho @ np.exp(-s * S / (u * n)) - silent) > 1e-4
    assert abs(rho @ np.exp(-s * S * n / u) - silent) > 1e-4
    return np.array([same - silent, abs(event - silent), abs(geom - alt)])


def local_tree(rng, alpha):
    # Mark the first root children by the leading Poisson points;
    # bounded depth and width here, so no truncation is claimed harmless.
    weight = [np.inf]
    children = [[]]
    levels = [[0]]
    for k in [5, 3, 3, 3]:
        nxt = []
        for i in levels[-1]:
            for w in np.cumsum(rng.exponential(size=k)) ** (-1 / alpha):
                nxt.append(len(weight))
                children[i].append(len(weight))
                children.append([])
                weight.append(w)
        levels.append(nxt)
    v = np.array(weight)
    S = v[levels[1]].sum()
    cap = []
    for r in range(1, len(levels)):
        first = levels[r][0]
        L = np.zeros((first, first))
        C = np.zeros(first)
        for x in reversed(range(first)):
            for y in children[x]:
                c = min(v[x], v[y])
                L[x, x] += c
                if y >= first:
                    C[x] += c
                else:
                    C[x] += c * C[y] / (c + C[y])
                    L[x, y] -= c
                    L[y, x] -= c
                    L[y, y] += c
        voltage = solve(L, np.eye(first)[0], assume_a="pos")
        cap.append(C[0])
        assert abs(C[0] * voltage[0] - 1) < 1.0e-10
        # Starting right after a departure, hit the boundary before the root.
        escape = (
            1
            if r == 1
            else 1 - np.dot(v[levels[1]], voltage[levels[1]]) / (S * voltage[0])
        )
        assert abs(escape - C[0] / S) < 1.0e-10
    assert np.all(np.diff(cap) < 0)
    return S, cap[-1]


def main():
    rng = np.random.default_rng(120011)
    rows = []
    for n in [2, 4, 6, 8]:
        for alpha in [0.51, 2 / 3, 0.8, 0.98]:
            for T in [0.6, 2.5]:
                rows.append(test(n, alpha, T, 0.8, 0.5, 1.3, rng))
    print(
        "cube trials",
        len(rows),
        "range same minus silent",
        np.min(rows, 0)[0],
        np.max(rows, 0)[0],
    )
    print("max errors: deterministic, exponential ages", np.max(rows, 0)[1:])
    a = np.array([local_tree(rng, 2 / 3) for i in range(120)])
    print("finite-tree escape range", np.quantile(a[:, 1] / a[:, 0], [0, 0.5, 1]))


if __name__ == "__main__":
    main()
