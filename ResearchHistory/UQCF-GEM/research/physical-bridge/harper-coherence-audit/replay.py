"""Reproduce the March spectrum, audit its numbers, and compare dephasing models."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

# Reuse the checked-in v15.23 binary Schur channel on the chosen two-mode subspace.
ARCHIVE = Path(__file__).resolve().parents[3] / "demos/v15.23-sufficient-channel-family"
sys.path.insert(0, str(ARCHIVE))
import retention_family


def harper(alpha):
    sites = np.arange(100)
    h = np.diag(2 * np.cos(2 * np.pi * alpha * sites)).astype(complex)
    h[sites, (sites + 1) % 100] = -1
    h[sites, (sites - 1) % 100] = -1
    return h


def march_numbers():
    # Part 4 reuses c_f=0.01 and omits the extra factor in part 2.
    small = Decimal("0.01") * Decimal("0.7387") * Decimal("0.01")
    large = Decimal("0.01") * Decimal("0.7387")
    return {
        "part2_percent": str(100 * small),
        "part2_lifetime_us": str(100 * (1 + small)),
        "part2_rate_per_s": str(10000 * (1 - small)),
        "part2_entropy_over_kB": str(Decimal("23.026") * (1 - small)),
        "part4_percent": str(100 * large),
        "part4_implied_lifetime_us": str(100 * (1 + large)),
        "ratio_of_increments": str(large / small),
    }


def evolve(energies, rate, times):
    # Exact invariant subspace of the full H. Fixed illustrative J/hbar in s^-1.
    omega = np.diag(1e4 * energies)
    z = np.diag([1., -1.])
    initial = np.full((2, 2), 0.5 + 0j)
    projectors = (np.diag([1., 0.]), np.diag([0., 1.]))

    def rhs(t, state):
        rho = state.reshape(2, 2)
        return (-1j * (omega @ rho - rho @ omega)
                + 0.5 * rate * (z @ rho @ z - rho)).ravel()

    sol = solve_ivp(rhs, (0., times[-1]), initial.ravel(), t_eval=times,
                    method="DOP853", rtol=1e-11, atol=1e-13)
    if not sol.success:
        raise RuntimeError(sol.message)
    states = sol.y.T.reshape(-1, 2, 2)
    contrast = 2 * np.abs(states[:, 0, 1])
    envelope = np.exp(-rate * times)
    np.testing.assert_allclose(contrast, envelope, rtol=0., atol=1e-8)
    for t, c, state in zip(times, envelope, states):
        phases = np.exp(-1j * omega.diagonal() * t)
        unitary_state = phases[:, None] * initial * phases.conj()
        archived = retention_family.apply(unitary_state, projectors, retention_family.binary(c))
        np.testing.assert_allclose(state, archived, rtol=0., atol=1e-8)
        np.testing.assert_allclose(state.diagonal(), [0.5, 0.5], atol=1e-10)
        np.testing.assert_allclose(state, state.conj().T, atol=1e-10)
        if np.linalg.eigvalsh(state).min() < -1e-10:
            raise ValueError("nonpositive evolved state")
    return {"rate_per_s": rate, "T2_us": "infinite" if rate == 0 else 1e6 / rate,
            "numerical_contrast": np.round(contrast, 9).tolist()}


def flux_control(spectrum, index):
    """Two supplied noise models agree at zero flux and predict different flux dependence."""
    # L = sqrt(kappa) H/J. Set its zero-flux decay rate to the same reference rate.
    reference_rate = 10000
    reference_gap = np.ptp(spectrum[0])
    kappa = 2 * reference_rate / reference_gap**2
    rows = []
    for j in (0, index):
        pair = spectrum[j, [0, -1]]
        jump = np.sqrt(kappa) * np.diag(pair)
        initial = np.full((2, 2), 0.5)
        square = jump @ jump
        dissipator = jump @ initial @ jump - (square @ initial + initial @ square) / 2
        slope_rate = -dissipator[0, 1] / initial[0, 1]
        ratio = (np.ptp(pair) / reference_gap)**2
        np.testing.assert_allclose(slope_rate / reference_rate, ratio, atol=1e-12)
        rows.append({"grid_index": j, "energy_noise_rate_ratio": round(float(ratio), 10),
                     "energy_noise_T2_us": round(float(1e6 / slope_rate), 8),
                     "constant_rate_T2_us": 100})
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--spectrum", type=Path, help="export all 50,000 flux-energy pairs as CSV")
    parser.add_argument("--figure", type=Path, help="render the spectrum and controlled phase envelopes")
    args = parser.parse_args()
    flux = np.linspace(0, 1, 500)
    spectrum = []
    for alpha in flux:
        h = harper(alpha)
        values = np.linalg.eigvalsh(h)
        np.testing.assert_allclose(values.sum(), h.trace().real, atol=1e-10, rtol=0)
        np.testing.assert_allclose(values @ values, np.sum(abs(h)**2), atol=1e-10, rtol=0)
        spectrum.append(values)
    spectrum = np.array(spectrum)
    np.testing.assert_allclose(spectrum, spectrum[::-1], atol=1e-10, rtol=0)
    exact_ring = np.sort(2 - 2 * np.cos(2 * np.pi * np.arange(100) / 100))
    np.testing.assert_allclose(spectrum[0], exact_ring, atol=1e-12)
    index = int(np.argmin(abs(flux - 0.618)))
    energies = spectrum[index, [0, -1]]
    times_us = np.array([0, 25, 50, 100, 200])
    runs = [evolve(energies, rate, times_us * 1e-6) for rate in [0, 5000, 10000, 20000]]
    if args.spectrum:
        np.savetxt(args.spectrum, np.column_stack([flux.repeat(100), spectrum.ravel()]),
                   delimiter=",", header="flux_ratio,energy_over_J", comments="")
    if args.figure:
        import matplotlib.pyplot as plt
        fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
        ax.scatter(flux.repeat(100), spectrum.ravel(), s=.06, color="#195867", rasterized=True)
        ax.axvline(flux[index], color="#b64b32", linewidth=1)
        ax.set(title="March spectrum", xlabel="Flux ratio", ylabel="Energy / J")
        t = np.linspace(0, 200, 401)
        for row in runs:
            rate = row["rate_per_s"]
            line, = bx.plot(t, np.exp(-rate * t * 1e-6), label=f"{rate:,} / s")
            bx.scatter(times_us, row["numerical_contrast"], color=line.get_color(), s=16)
        bx.set(title="Same Hamiltonian, four dephasing rates", xlabel="Time (µs)",
               ylabel="Normalized phase contrast", ylim=(-0.03, 1.07))
        bx.legend(frameon=False)
        fig.savefig(args.figure, dpi=150)
    print(json.dumps({"march": march_numbers(), "flux_points": len(flux), "sites": 100,
                      "energy_values": spectrum.size, "selected_flux_index": index,
                      "selected_flux": float(flux[index]), "energy_pair_over_J": energies.round(10).tolist(),
                      "times_us": times_us.tolist(), "runs": runs,
                      "exploratory_flux_control": flux_control(spectrum, index)}, indent=2))


if __name__ == "__main__":
    main()
