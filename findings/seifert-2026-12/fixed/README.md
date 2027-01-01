# Nine switches are necessary and sufficient on the fixed kf121 diagram

This is a statement about [the supplied 48-crossing diagram](../kf121_sh-1_tw-3.json).
All crossing changes precede any Reidemeister moves. The unrestricted interval
remains **8 ≤ u ≤ 9**. The [57-move proof](../../../certs/unknotting_number_le/dd2bb160e0018256.cert)
switches zero-based rows 28, 1, 4, 5, 6, 16, 17, 38 and 39, then removes
all crossings with 21 slides, 21 bigon deletions and six kink deletions.

## Reducing the cases

The [Seifert graph calculation](../README.md) gives an upper bound
U = w + V − 2M + 1 = −16 on Rasmussen's s, in our sign convention.
The oriented smoothing remains fixed under switches. A negative-to-positive
switch raises w by two and deletes a negative edge, so M cannot decrease
and U rises by at most two. A positive-to-negative switch lowers w by
two and adds one negative edge, so M falls by at most one and U cannot
increase. An unknot needs U ≥ 0. Thus any solution of length at most eight
in switches must use exactly eight distinct negative sites. A repeated
switch on the same site cancels. There are 34 such sites and 18,156,204
eight-subsets. No symmetry quotient is used.

## Two coloring obstructions

In a finite field, let the incoming under and over colors be a and b.
The outgoing colors must be qa + (1−q)b and b, with q = t or its inverse
according to the crossing sign. The operation x * y = tx + (1−t)y is
idempotent, invertible in x and right self-distributive. These give
coloring bijections under R1, R2 and R3. An unknot admits only constant
colorings. A nonconstant coloring therefore excludes it.

Use one variable per incoming visit and one relation per outgoing visit.
Dropping the last variable sets its color to zero. Dropping any one
equation is harmless. To see this, assign an exponent e to each outgoing
visit by starting at zero and adding −sign at each underpass and +sign
at each overpass. The checker verifies e(over) − e(under) = sign
at every crossing. The increments stay fixed when a crossing is switched.
Multiplying each relation (outgoing minus required color) by t raised
to its exponent makes the weighted sum telescope to zero. All weights
are units. Thus a singular reduced matrix produces a nonconstant coloring.

1. At t = −1 the integer minor A of order 95 reduces mod 2 to an upper
   triangular matrix with diagonal ones. Its determinant is odd. If the
   residue modulo 2⁶⁴ differs from both 1 and −1, some odd prime divides
   this determinant. Reduction modulo that prime proves nontriviality.
   There are **18,458** subsets remaining.
2. At t = 2 eliminate the overpass equalities, leaving 48 arc variables.
   Drop one underpass relation and one variable. Clearing any halves by
   powers of two gives an integer minor. If its determinant is zero or
   has an odd prime divisor, a nonconstant coloring exists over an odd
   prime field. Hence the rational minor for an unknot must be a signed
   power of two. Modulo 65,537 the signed powers are precisely the signed
   powers with exponents 0 through 15, since 2¹⁶ = −1. Testing this
   necessary condition leaves **20** subsets.

For step 1 let i and j index under and over visits. Switching changes A
by −2(eᵢ + eⱼ)(eᵢ − eⱼ)ᵀ with omitted coordinates set to zero. Here eᵢ
denotes a coordinate vector. Write the changes as columns of B and rows
of C. The matrix determinant lemma gives det(A + B C) as det(A) times
the corresponding principal minor of I + C A⁻¹ B. The checker enumerates
these minors by Schur complements. Every pivot is odd because each update
is zero mod 2. Wrapping u64 arithmetic is exact in this ring. All 1,128
two-site updates are compared with freshly rebuilt matrices.

## Final obstruction

For the last 20 subsets, [bracket.rs](bracket.rs) evaluates the
[Kauffman bracket](https://www.numdam.org/item/10.5802/aif.1700.pdf#page=9)
at A = 3 modulo 65,537 by summing the two smoothings with coefficients
A and A⁻¹, merging equal remaining port pairings. Each closed loop
contributes δ = −A² − A⁻², including the first loop. Both possible writhe
conventions for the unknot are checked, δ times (−A³) raised to w or −w.
Every remaining diagram differs from both. The nine-switch positive control
passes all three tests and is separately verified by the move replay.

## Reproduction

Run `python3 -I tools/check_findings.py` from the repository root after
building the release verifier. It compiles [direct.rs](direct.rs) with
rustc, feeds the literal PD from the source record, checks the counts
and verifies that the certificate starts with the required switches.
The lower-bound checker uses only the Rust standard library.
