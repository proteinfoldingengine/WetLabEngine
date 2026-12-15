"""Four preparations, two relative phases, one fixed binary receiver.

Run with Python 3.10+ and SymPy (tested with 1.14.0)
    python four_arm.py

The qutrit writer at strength 1/2 is reconstructed from the definitions in
https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py#L20-L40
The joint projection and traceless-sector test are from
https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7735016014

This comparison starts from the coherent writer and uses no ray resolution.
The split into transpose-antisymmetric and symmetric traceless sectors,
the reference basis, the phase settings, and the receiver are supplied.
Only the binary click flag is read. A zero contrast is relative to that
flag. It does not imply that the complete states agree or that the
receiver is inactive. The pre-read evolution preserves quantum information
on the specified input space. The binary readout alone cannot recover it.
"""

from sympy import I, Matrix, MatrixBase, Rational as R, diag, eye, simplify, sqrt, zeros


def check(name, actual, expected):
    """Require exact equality without a numerical tolerance."""
    difference = simplify(actual - expected)
    target = zeros(*difference.shape) if isinstance(difference, MatrixBase) else 0
    if difference != target:
        raise AssertionError(f"{name} failed, difference = {difference}")


def make_writer():
    """Use orthonormal Hermitian operator slots for the nine-level token."""
    identity = eye(3)
    basis = [identity / sqrt(3), diag(1, -1, 0) / sqrt(2),
             diag(1, 1, -2) / sqrt(6)]
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        unit = identity[:, i] * identity[j, :]
        basis += [(unit + unit.T) / sqrt(2), I * (unit - unit.T) / sqrt(2)]

    gram = Matrix(9, 9, lambda i, j: (basis[i].H * basis[j]).trace())
    check("operator slots", gram, eye(9))

    # Each 3 by 3 block is the pointer amplitude at one token slot.
    writer = Matrix.vstack(sqrt(R(8, 3)) * basis[0],
                           *(slot / sqrt(24) for slot in basis[1:]))
    # All sector projectors include the identity on the pointer.
    scalar = diag(eye(3), zeros(24))
    antisymmetric = diag(*(eye(3) if f.T == -f else zeros(3) for f in basis))
    symmetric = eye(27) - scalar - antisymmetric
    return writer, scalar, antisymmetric, symmetric


def marginals(encoding):
    """Apply the encoding to half of a maximally entangled qutrit pair.

    The amplitude matrix has token rows and pointer-spectator columns.
    The spectator never enters the receiver.
    """
    amplitudes = encoding.reshape(9, 9) / sqrt(3)
    token = amplitudes * amplitudes.H
    pointer_spectator = amplitudes.T * amplitudes.conjugate()
    return token, pointer_spectator


def main():
    writer, scalar, sector_a, sector_b = make_writer()
    check("writer isometry", writer.H * writer, eye(3))
    w0, wa, wb = R(8, 9), R(1, 24), R(5, 72)
    for sector, weight in [(scalar, w0), (sector_a, wa), (sector_b, wb)]:
        check("sector weight", writer.H * sector * writer, weight * eye(3))

    # The read first tests for the complement of the intact writer range.
    # A click requires a subsequent traceless token. Both failure paths
    # are included in the no-click probability, without postselection.
    intact = writer * writer.H
    outside = eye(27) - intact
    click = (sector_a + sector_b) * outside
    reject = scalar * outside
    no_click_effect = intact.H * intact + reject.H * reject
    check("complete read", click.H * click + no_click_effect, eye(27))
    check("intact quietness", click * writer, zeros(27, 3))

    token_ref, pair_ref = marginals(writer)
    bell = eye(3).reshape(9, 1) / sqrt(3)
    check("intact token", token_ref, diag(R(8, 9), *([R(1, 72)] * 8)))
    check("intact pointer and spectator", pair_ref,
          R(7, 8) * bell * bell.H + eye(9) / 72)

    expected = {(1, I): R(2815, 23328), (1, -I): R(2815, 23328),
                (I, I): R(128, 729), (I, -I): R(2303, 11664)}
    print("alpha  beta   click       no click")
    for a, alpha in [(1, "0"), (I, "pi/2")]:
        encodings, flags = [], []
        for b, beta in [(I, "+pi/2"), (-I, "-pi/2")]:
            # a and b are exp(i alpha) and exp(i beta). The scalar sector
            # is the common phase reference. This is an active rotation.
            unitary = scalar + a * sector_a + b * sector_b
            encoding = unitary * writer
            check("unitarity", unitary.H * unitary, eye(27))
            check("complete pre-read isometry", encoding.H * encoding, eye(3))
            token, pair = marginals(encoding)
            check("matched token", token, token_ref)
            check("matched pointer and spectator", pair, pair_ref)

            # The effects on the input are scalar for every pointer state.
            # The marginal equalities above refer to the entangled probe.
            accepted = click * encoding
            yes = accepted.H * accepted
            no = encoding.H * no_click_effect * encoding
            p, q = simplify(yes.trace() / 3), simplify(no.trace() / 3)
            check("click", yes, expected[a, b] * eye(3))
            check("no click", no, (1 - p) * eye(3))
            check("both flags", p + q, 1)

            # Independent scalar expansion from V^dagger U V = m I.
            m = w0 + wa * a + wb * b
            formula = wa * abs(a - m)**2 + wb * abs(b - m)**2
            check("amplitude expansion", p, formula)
            encodings.append(encoding)
            flags.append((p, q))
            print(f"{alpha:<6} {beta:<6} {str(p):<11} {q}")

        # The complete plus/minus contrast is identical for both alpha
        # settings, even though the flag's sensitivity changes.
        overlap = R(31, 36)
        check("plus/minus overlap", encodings[0].H * encodings[1],
              overlap * eye(3))
        distance = sum(abs(x - y) for x, y in zip(*flags)) / 2
        check("binary total variation", distance, 0 if a == 1 else R(85, 3888))
        print(f"  Binary contrast for alpha = {alpha} is {distance}")

    print("PASS. Pre-read isometries and both probe marginals verified.")
    print("Global plus/minus trace distance for the entangled probe is",
          sqrt(1 - overlap**2), "at both settings.")
    print("Only the sensitivity of this supplied binary read was tested.")


if __name__ == "__main__":
    main()
