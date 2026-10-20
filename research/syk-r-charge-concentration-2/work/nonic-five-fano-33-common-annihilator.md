# Nonic five-block common annihilator at dimension thirty-three

Date: 2026-10-20. Status: exact bounded support enumeration and a direct family obstruction. No physical multiplication matrix, rank calculation, or random coefficient was used. This is not an independent review of inherited results.

All three specified quotient types have a large degree-twelve common annihilator. Even the least obstructed type, \(w=3\), has dimension \(3415980\). Thus none of these families can provide a small-corank degree-twelve wall witness.

## Family

Take four seven-coordinate blocks labelled by the nonzero elements \(1,\ldots,7\) of \(\mathbf F_2^3\), and a five-coordinate block with labels

\[
P=\{3,4,5,6,7\}.
\]

The old character group is \((\mathbf F_2^3)^5\), with subset character given by bitwise exclusive-or within each block. The total exterior character is

\[
\tau=(0,0,0,0,3).
\]

For

\[
v=(1,1,1,1,w),\qquad w\in\{3,1,4\},
\]

let \(\mathcal C_w\subseteq\Lambda^9\mathbb C^{33}\) be the full span of coefficient monomials with old character \(\tau\) or \(\tau+v\). These are the three specified symmetry representatives. The computation concerns the literal coefficient space for each displayed representative.

Write

\[
\mathcal A_w^{12}
=\bigcap_{C\in\mathcal C_w}
\ker\bigl(C\wedge-:\Lambda^{12}\mathbb C^{33}\to\Lambda^{21}\mathbb C^{33}\bigr).
\]

The exact result is

| \(w\) | Second coefficient character | \(\dim\mathcal A_w^{12}\) |
| --- | --- | ---: |
| \(3\) | \((1,1,1,1,0)\) | \(3415980\) |
| \(1\) | \((1,1,1,1,2)\) | \(29670372\) |
| \(4\) | \((1,1,1,1,7)\) | \(26134063\) |

For \(w\ne3\), both allowed partial-block characters are nonzero. Every coefficient monomial then meets the five-coordinate block, so any source containing that entire block annihilates every coefficient. This gives the elementary lower bound \(\binom{28}{7}=1184040\). The exact counts include many further source monomials.

## Exact gate

The argument is the same monomial-kernel reduction used in the [undecic five-block support gate](undecic-five-fano-route.md#common-annihilator). For a fixed coefficient monomial \(e_T\), distinct source monomials disjoint from \(T\) have distinct nonzero outputs under multiplication by \(e_T\). Its kernel is therefore spanned by monomials whose supports meet \(T\). Intersecting these coordinate subspaces over the coefficient monomial basis proves that \(\mathcal A_w^{12}\) is itself monomial.

Consequently a source support \(S\) of size twelve is counted precisely when its complement \(R\), of size twenty-one, contains no nine-subset with character \(\tau\) or \(\tau+v\).

For a local complement \(R_i\), define the degree set

\[
D_{R_i}(c)=\{|T|:T\subseteq R_i,\ \operatorname{char}(T)=c\}.
\]

The two allowed global branches must remain separate. Across the first four blocks, accumulate

\[
A=D_{R_1}(0)+\cdots+D_{R_4}(0),\qquad
B=D_{R_1}(1)+\cdots+D_{R_4}(1),
\]

where \(+\) is the Minkowski sum of degree sets. The final available degree sets are

\[
A+D_{R_5}(3),\qquad B+D_{R_5}(3\mathbin{\mathrm{xor}}w).
\]

A complement is bad exactly when neither set contains nine.

The [script](nonic-five-fano-33-common-annihilator.py) enumerates the \(128\) local subsets of one full block and the \(32\) subsets of the partial block. Equal triples consisting of complement size and the two degree bitsets are merged with exact integer multiplicities. Boolean degree convolution implements Minkowski addition, truncated above degree nine. Only states which can still reach total complement size twenty-one are retained. Thus no global source or target monomial list is constructed.

The full block has \(22\) signature types. After the successive four full blocks, there are \(22,171,475,202\) states. The respective final counts are \(92,55,66\) for \(w=3,1,4\). Every run accounts for exactly

\[
\binom{33}{12}=354817320
\]

source monomials. The bad counts, grouped by the number of partial-block coordinates in the complement, are:

| Partial complement size | \(w=3\) | \(w=1\) | \(w=4\) |
| --- | ---: | ---: | ---: |
| \(0\) | \(31868\) | \(1184040\) | \(1184040\) |
| \(1\) | \(658512\) | \(12432420\) | \(9489231\) |
| \(2\) | \(2574816\) | \(15610264\) | \(15282104\) |
| \(3\) | \(150528\) | \(422912\) | \(178688\) |
| \(4\) | \(0\) | \(0\) | \(0\) |
| \(5\) | \(256\) | \(20736\) | \(0\) |

The [integer record](nonic-five-fano-33-common-annihilator.json) retains every bad final bitset type and the count for every individual partial complement. The old character-\(\tau\) coefficient space alone has common-annihilator dimension \(45985692\), consistently in all three runs.

## Local obstruction

There is a direct explanation for the \(256\) last-row monomials at \(w=3\).

In each full block choose a two-dimensional subspace \(H_i\subset\mathbf F_2^3\) not containing \(1\), and take

\[
R_i=(H_i\setminus\{0\})\cup\{1\},\qquad R_5=P.
\]

Each \(R_i\) has size four, and the global complement has size twenty-one. The local degree sets are

\[
D_{R_i}(0)=\{0,3\},\qquad D_{R_i}(1)=\{1,4\},
\]

\[
D_P(3)=\{1,2,5\},\qquad D_P(0)=\{0,3,4\}.
\]

An allowed old-character-\(\tau\) subset of this complement therefore has degree \(3a+b\), with \(b\in\{1,2,5\}\). An allowed old-character-\(\tau+v\) subset has degree \(4+3a+b\), with \(b\in\{0,3,4\}\). Neither expression is divisible by three, so neither can equal nine.

There are four choices of \(H_i\) in each block, giving \(4^4=256\) distinct common-annihilator monomials. Each complementary source support has old character

\[
\chi=(1,1,1,1,0)=\tau+v.
\]

In the quotient by \(\langle v\rangle\), all these sources lie in the wall character \([\tau]\). Since the coefficient has quotient character \([\tau]\), their incoming degree-three space has quotient character \([0]\). Its old character-zero part consists of seven Fano lines in each full block and the two partial lines \(\{3,4,7\}\), \(\{3,5,6\}\), hence has dimension \(4\cdot7+2=30\). Its old character-\(v\) part is zero in degree three, since every one of the five local characters is nonzero and requires at least one coordinate.

For every actual coefficient in the \(w=3\) family, the incoming image in this quotient character therefore has dimension at most thirty, while its degree-twelve kernel contains the displayed \(256\)-space. This proves directly

\[
\boxed{h_C^{12}([\tau])\ge256-30=226.}
\]

This characterwise obstruction uses no enumeration or rank premise.

## Scope

The full exact common-annihilator count gives an even larger total cohomology bound. The degree-three incoming space has dimension at most \(\binom{33}{3}=5456\), so every \(C\in\mathcal C_w\) satisfies

\[
h_C^{12}\ge\dim\mathcal A_w^{12}-5456.
\]

In particular, at \(w=3\),

\[
h_C^{12}\ge3415980-5456=3410524.
\]

These are obstructions to the specified coefficient families as small-wall witnesses. Degree twelve is an allowed endpoint in dimension thirty-three, so the obstruction is not a counterexample to closed-window concentration or RC there. It also says nothing adverse about unrestricted nonic coefficients in dimension thirty-three.

## Record

The single bounded run for all three types took \(0.023116583\) seconds and reached \(20430848\) resident bytes, below the authorized \(30\)-second and \(256\)-MiB limits. The script also imposes a \(25\)-second CPU limit and checks elapsed time and peak resident memory before writing its result.

Reproduction uses only the Python standard library:

```sh
uv run --no-project --no-config --offline python research/syk-r-charge-concentration-2/work/nonic-five-fano-33-common-annihilator.py
```

Only this note, its script, and its JSON record were created. No dependency, physical matrix, numerical rank, or random-coefficient artifact was written.
