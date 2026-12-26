"""Laplace check of the marked aging formula using exact finite mixtures of mark pairs."""

from mpmath import mp

mp.dps = 46


def compare(alpha, lamb, s):
    marks = [(mp.mpf(1) / 5, mp.mpf(4)), (mp.mpf(2), mp.mpf(3)), (mp.mpf(5), mp.mpf(6))]
    z = sum(c ** (1 - alpha) for c, S in marks)

    def true_age(t):
        return (
            sum(
                c ** (1 - alpha)
                * mp.betainc(alpha, 1 - alpha, 0, t / (t + s * S / c), regularized=True)
                for c, S in marks
            )
            / z
        )

    obs = mp.quad(lambda t: lamb * mp.exp(-lamb * t) * true_age(t), [0, 1, mp.inf])

    def integrate(logu):
        u = mp.exp(logu)
        return sum(
            alpha * u ** (-alpha) * lamb * u * c / (lamb * u + c) * mp.exp(-s * S / u)
            for c, S in marks
        )

    transform = mp.quad(integrate, [-30, -3, 0, 3, 14, 60, 180])
    transform /= alpha * mp.pi * lamb**alpha * z / mp.sin(mp.pi * alpha)
    assert abs(obs - transform) < mp.mpf("1e-34")
    ordinary = mp.betainc(alpha, 1 - alpha, 0, 1 / (1 + s), regularized=True)
    assert 0 < true_age(1) < ordinary
    print(
        "alpha",
        mp.nstr(alpha, 4),
        "rate",
        lamb,
        "lag",
        s,
        "error",
        mp.nstr(abs(obs - transform), 4),
        flush=True,
    )


if __name__ == "__main__":
    for a in [mp.mpf(51) / 100, mp.mpf(2) / 3, mp.mpf(97) / 100]:
        for rate, s in [("3", ".2"), (".4", "4")]:
            compare(a, mp.mpf(rate), mp.mpf(s))
