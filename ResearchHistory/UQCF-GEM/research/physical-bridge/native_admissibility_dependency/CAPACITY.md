# Can first-use information capacity force a second event?

Exploratory follow-up to ddeb077fa0e5fc01fa97748a98ba3f29de591ad6. See CAPACITY_PROTOCOL.md. Run python3 capacity.py with NumPy and assertions enabled. The inherited replay runs first. Compare capacity.txt allowing for roundoff. The final coherent input probe was added after the channel comparison. No independent review or integrated workflow closure.

## Necessary capacity versus available capacity

Fix the pure ready auxiliary state and require a reversible dilation of a specified reduced chart channel. Write the isometry as V = sum_e K_e tensor |e>, with e ranging over orthogonal auxiliary labels. Stack each K_e as a row of coefficients in a matrix C. The channel on all input matrix units determines C†C up to conjugation and index reshaping, by summing products over e. Therefore rank C is invariant for that channel and lower bounds the auxiliary dimension. Conversely rotating the auxiliary basis removes zero rows outside the support, giving a minimal isometry of precisely that dimension. This is a dimension statement for a given channel, with no guarantee of physical minimality, prescribed extra symmetries or further use. A specified input state or the classical chart incidences alone do not specify that channel.

## A fully used fourth dimension

Start from the earlier plus lift with fourth label z. Terminal inputs retain 0. The doubly duplicated input A produces y = uniform terminal vector tensor E, where E=(x+y_tag)/sqrt(2) denotes the even combination of the two leaf tags. For single-duplicate inputs only, interchange E and z in the auxiliary factor. Their chart amplitudes remain the difference of compatible same and split endpoints divided by sqrt(2). Orthogonality to the double output is preserved, and both exchange symmetries hold. In the original three-tag lift the coefficient rank is 3. In the new one it is 4, since terminal, double and single outputs collectively span 0, E, z and the odd tag direction on the auxiliary side. No auxiliary dimension can be removed while preserving this new channel. The archived atomic descendants agree with the occupied endpoints for all nine inputs.

All nine reduced basis outputs agree across lifts, but 8 of 81 matrix units differ. Let B be the normalized uniform sum of the four singly duplicated chart inputs. The incoming (A ± B)/sqrt(2) has same-holder probability 1 or 0 in the original lift and 1/2 in the new one, with chart trace distance 1/2. Indeed the two components have the same auxiliary tag E originally, then orthogonal tags E and z. Preparation and readout are analyst-supplied diagnostics.

## Same entire first isometry, arbitrary terminal weight on repetition

Now hold the new four-tag V fixed for every input including coherent superpositions. Let J insert tag 0. Q=I-(J-V)(J-V)† exchanges ready nonterminal columns and their orthogonal images and fixes terminal ready columns. Write a=JA and t=uniform terminal vector tensor z. Both a and t are orthogonal to the whole image V. For t this follows from cancellation of same and split amplitudes in every single-duplicate column. Both vectors are fixed by holder and leaf exchanges. The invariant terminal sector has dimension 6, while V occupies 4 invariant dimensions.

Define U_theta by composing Q with a rotation on the plane (a,t), identity elsewhere. Each U_theta is one fixed reversible law. It agrees with V on the entire ready subspace. With no reset, U_theta squared on a equals cos(theta) a + sin(theta) t. Thus the terminal weight ranges over [0,1]. At one extreme all four withdrawals are legal again. At the other every supported chart has zero legal withdrawals and the reduced chart state is identical to that after the first use. Only the tag changed from E to z. These are counts on chart basis states, not a physical measurement. The two completions do not differ in the first-use channel or its minimal capacity.

## What is forced

If the same unitary acts again, inner-product preservation gives <Ua,U²a> = <a,Ua> = 0 here, at any capacity. The whole state must leave its prior ray, even when the charts show no change. More generally successive overlaps under a repeated unitary are constant. This identity presumes recurrence. The first isometry and distinguishability also admit a history ending after that first event, or an identity continuation if different operations are allowed. A conservation requirement on events cannot by itself require another event. If one postulates a continuing homogeneous evolution, that premise supplies recurrence.

The result concerns the stated lift, auxiliary system and swap symmetries. The original three-tag invariant-sector argument stands under its assumptions. Neither the existence of a tag, the choice of first channel, the continuation on complementary inputs nor invocation follows from the archived deletion operation. Repeated membership restoration is outside that deletion-only rule.
