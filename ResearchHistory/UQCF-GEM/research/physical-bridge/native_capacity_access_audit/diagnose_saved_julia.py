#!/usr/bin/env python3
"""Post-failure diagnostic of one saved Julia certificate; no source execution.

Reads only results.json['julia_certificates']['J:g=1']['unitary'] as numerical
scientific input. This neither regenerates the certificate nor implements a fix.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def frobenius(matrix):
    return float(np.linalg.norm(matrix, ord="fro"))


def spectrum(matrix):
    return [float(value) for value in np.linalg.eigvalsh((matrix + matrix.conj().T) / 2)]


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=here / "results.json")
    parser.add_argument("--output", type=Path, default=here / "numerical_diagnosis.json")
    args = parser.parse_args()
    snapshot_bytes = args.input.read_bytes()
    saved = json.loads(snapshot_bytes)
    unitary = np.asarray(saved["julia_certificates"]["J:g=1"]["unitary"], dtype=complex)
    if unitary.shape != (18, 18):
        raise ValueError("expected the saved 18-dimensional Julia certificate")

    m = unitary[:9, :9]
    d_out = unitary[:9, 9:]
    d_in = unitary[9:, :9]
    identity = np.eye(9, dtype=complex)
    gram_in = identity - m.conj().T @ m
    gram_out = identity - m @ m.conj().T
    square_in = d_in @ d_in - gram_in
    square_out = d_out @ d_out - gram_out
    intertwining = d_out @ m - m @ d_in
    cross = frobenius(intertwining)
    in_error = frobenius(square_in)
    out_error = frobenius(square_out)
    right_error = frobenius(unitary.conj().T @ unitary - np.eye(18))
    left_error = frobenius(unitary @ unitary.conj().T - np.eye(18))
    block_prediction = float(np.sqrt(in_error**2 + out_error**2 + 2*cross**2))

    result = {
        "status": "POST_FAILURE_SAVED_SNAPSHOT_DIAGNOSTIC",
        "input_sha256": hashlib.sha256(snapshot_bytes).hexdigest(),
        "input_certificate": "julia_certificates[J:g=1].unitary",
        "scientific_source_execution": False,
        "new_parameter_cases": 0,
        "implemented_fix": False,
        "matrix_dimension": 18,
        "lower_right_plus_adjoint_M_frobenius": frobenius(unitary[9:, 9:] + m.conj().T),
        "D_in_hermiticity_frobenius": frobenius(d_in - d_in.conj().T),
        "D_out_hermiticity_frobenius": frobenius(d_out - d_out.conj().T),
        "D_in_square_residual_frobenius": in_error,
        "D_out_square_residual_frobenius": out_error,
        "D_out_M_minus_M_D_in_frobenius": cross,
        "U_adjoint_U_minus_I_frobenius": right_error,
        "U_U_adjoint_minus_I_frobenius": left_error,
        "unitarity_from_block_identity": block_prediction,
        "right_error_minus_block_prediction": right_error-block_prediction,
        "sqrt2_times_intertwining_residual": float(np.sqrt(2)*cross),
        "intertwining_share_of_squared_block_residual": 2*cross**2/(in_error**2+out_error**2+2*cross**2),
        "D_in_eigenvalues": spectrum(d_in),
        "D_out_eigenvalues": spectrum(d_out),
        "I_minus_M_adjoint_M_eigenvalues": spectrum(gram_in),
        "I_minus_M_M_adjoint_eigenvalues": spectrum(gram_out),
        "interpretation": "Defect squares are accurate while their independently computed roots violate the shared intertwining identity. A paired-SVD implementation remains a paper-only untested proposal; the archived source gate is unresolved.",
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("Post-failure diagnostic of saved J:g=1 Julia matrix only.")
    print("No scientific source imported or executed; no additional parameter cases; no fix implemented.")
    print("D_out M - M D_in Frobenius:", cross)
    print("Defect square residuals, input/output:", in_error, out_error)
    print("U†U - I Frobenius:", right_error)
    print("Block-identity predicted residual:", block_prediction)
    print("D_in spectrum:", result["D_in_eigenvalues"])
    print("D_out spectrum:", result["D_out_eigenvalues"])
    print("Saved snapshot SHA256:", result["input_sha256"])


if __name__ == "__main__":
    main()
