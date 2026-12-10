"""Closed formula for the designated exclusion family at an explicit strength."""

from __future__ import annotations

import numpy as np


def declared_exclusion_dilations(g: float) -> tuple[np.ndarray, np.ndarray]:
    """Build Julia and one-tail shift matrices for the designated family.

    The only parameter is the declared strength. No numerical matrix is
    recognized, projected onto the family or rounded to an endpoint.
    """
    if not np.isscalar(g) or not 0 <= g <= 1:
        raise ValueError("expected a declared strength in [0,1]")
    embedding = np.eye(9)[:, [0, 4, 8]]
    target = np.zeros((9, 3))
    for i in range(3):
        for j in range(3):
            if j != i:
                target[3*i+j, i] = 1 / np.sqrt(2.0)
    J = target @ embedding.T
    E = embedding @ embedding.T
    F = J @ J.T
    M = np.sqrt(g) * J
    c = g / (1 + np.sqrt(1-g))
    identity = np.eye(9)
    D_in = identity - c * E
    D_out = identity - c * F
    julia = np.block([[M, D_out], [D_in, -M.T]])
    zero = np.zeros_like(identity)
    shift = np.block([[zero, D_in, -M.T], [zero, M, D_out], [identity, zero, zero]])
    return julia, shift
