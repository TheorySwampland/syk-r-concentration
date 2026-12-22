# The complete scalar rank-four projection theorem

Date: 2026-11-01. Status: a new uniform actual-witness theorem, pending independent review. For every odd \(q\ge9\), a nonempty actual-net open excludes the entire scalar projection of every coefficient-rank-at-most-four raw source, at every physical depth. The derivation below closes all depths at least four; the complete [depth-three normal theorem](scalar-polynomial-normal.md) supplies the remaining new depth. All Borel raising types, lower-rank degenerations, and actual deformation branches are retained. No generic RC conclusion follows from this scalar projection theorem.

The unit [entry](../ENTRY.md) was reread in full. All scalar target relations are retained. The finite auxiliary representation decompositions below occur with arbitrary physical multiplicities; they are not finite lists of physical \((q,N)\) rank tests.

## Complete source and witness

Write \(d=s-1\). The complete scalar source and target are

\[
S_d,\qquad S_{d+2}/\mathcal H_{d+2},
\qquad S=\mathbb C[x,y,z],\quad \Delta=xz-y^2.
\]

The body highest lines are \(\gamma_i=\Delta^ix^{d-2i}\). The [complete four-space list](scalar-four-chain.md) retains every scalar Borel Jordan type and every possible highest correction. Any Borel-stable coefficient space not contained in \(\Delta S_{d-2}\) contains the highest top-Cartan line \(\mathbb Cx^d\).

For \(s\ge5\), use the actual reducible orthogonal spin representation

\[
U=R_j\oplus(T\otimes L),
\quad R_j=\operatorname{Sym}^{2j}\mathbb C^2,
\quad T=\operatorname{Sym}^1\mathbb C^2,
\]

\[
j=\begin{cases}4,&h\text{ even},\\5,&h\text{ odd},\end{cases}
\qquad \dim L=h-j,
\qquad q=2h+1.
\tag{1}
\]

The multiplicity dimension is even and nonnegative in the stated range. Its symplectic form, together with the alternating form on \(T\), produces the invariant symmetric form needed to make

\[
\Omega_*=xF-yH-zE
\tag{2}
\]

an actual alternating net. Its full exterior square consists of blocks of types \(\Lambda^2R_j\), \(R_j\otimes T\), and restrictions of \(T\otimes T\), with all multiplicities retained. Put \(n=2j\), so \(n=8,10\) in this section.

The [literal-kernel support bound](scalar-four-chain.md), equation (3), excludes every coefficient-rank-at-most-four source whose full coefficient space has a factor \(\Delta\), at this same witness. The harmonic quotient is injective on \(\Delta S_d\). This is not an application of a generic-net property to a special net.

Use auxiliary coordinates \(\delta=t_2-t_1\), \(\tau=t_1+t_2\), \(p=t_1t_2\), and auxiliary highest vectors \(w_k=\delta^k\), with odd \(1\le k\le n-1\). The six actual coefficients are \(FF,-FH,-FE,HH,HE,EE\).

## Lower coefficient rank and trivial raising

The lower-rank degenerations are absent at (1) for every \(s\ge5\). Here are the precise uses of the previously derived formulas.

* A common \(\Delta\) factor is already excluded by the literal-kernel bound.
* The canonical scalar plane is injective for any integer auxiliary spin \(j\ge2\), except for its contained rank-one resonance at \(s=j-1\). This follows from equations (3.6)–(3.8) of the pinned [scalar spin calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/scalar-spin.md). The exceptional depths are three and four for (1), outside \(s\ge5\).
* The regular scalar three-chain obstruction in [scalar-three-chain.md](scalar-three-chain.md), equation (11), remains nonzero for \(n=8,10\), \(d\ge4\). Its factors \(2d-n+4\) are positive; its other polynomial factors are \(4(d^2+14d+5)\) and \(4(d^2+18d+2)\), respectively. The mixed and half-spin calculations in that note hold for all \(n>2\).
* The scalar raising type \(2+1\) remains excluded by the same parity argument and the exact mixed obstruction \(-b[1+3(n-2)/(4s^2-1)]\) in [scalar-raising-type.md](scalar-raising-type.md).

For trivial raising action, the proof of the latter note also extends to \(n=8,10\), \(s\ge5\). On the highest top-Cartan coefficient its decisive nondivisible term is

\[
D_{n,k,s}\delta^k,
\qquad D_{n,k,s}=n(n-2k)-2sk(n-k+1).
\tag{3}
\]

Every possible compensation from the next scalar highest line is divisible by \(p\). For \(k=1\), (3) is negative because \(s>j-1\). For \(k\ge3\), use \(k(n-k+1)\ge2(n-1)\) and \(n(n-2k)\le n(n-6)\le40\); the second term is at least \(20(n-1)\). Hence (3) is nonzero. The other auxiliary block types have no two highest weights differing by a nonzero multiple of four, so their trivial-raising tensors reduce to rank one, already excluded.

Thus every coefficient-rank-at-most-three raw source and the entire four-dimensional trivial-raising type are absent at the same witness.

## The type two plus one plus one

In \(\Lambda^2R_j\), all auxiliary highest weights are congruent to two modulo four. The highest coefficient at the bottom of a body two-chain has auxiliary weight two modulo four away from the coefficients paired with separate scalar highest lines. Such a highest tensor cannot exist.

In \(R_j\otimes T\) and \(T\otimes T\), two separate scalar highest lines would require two auxiliary highest weights differing by a nonzero multiple of four. Those blocks have only two highest weights differing by two. This is also impossible. The argument retains every multiplicity by projection to one complete block.

## Two two-step chains

The only non-\(\Delta\) form is

\[
\langle\gamma_0,\beta_0,\gamma_\ell,\beta_\ell\rangle,
\qquad
\beta_i=\Delta^ix^{d-2i-1}y,
\qquad \ell\ge1.
\tag{4}
\]

The mixed and half-spin blocks cannot supply the two auxiliary highest weights separated by \(4\ell\), so only \(\Lambda^2R_j\) remains. The lowest body output \(z^2\beta_\ell\) is nonzero and exclusive. Its coefficient forces the last auxiliary highest vector to be \(w_1\). The first chain consequently has auxiliary highest vector \(bw_k\), \(k=2\ell+1\), and its predecessor is \(-b\tau w_k/2\), with \(b\ne0\).

If \(\ell\ge2\), the highest surviving body row has no contribution from the second chain. On its first chain it is

\[
(HH+2sFE)(-\tfrac b2\tau w_k)-FH(bw_k).
\]

Its \(p\tau\delta^{k-2}\) coefficient is

\[
2b k(k-1)(2-s)\ne0.
\tag{5}
\]

If \(\ell=1\), the second chain can contribute only a multiple of \(p\tau\delta\) to that row. The coefficient of \(\tau\delta^3\) must still vanish, giving

\[
-\frac12n(3n-14)+2s(n-3)=0.
\tag{6}
\]

For \(n=8\), its left side is \(10(s-4)\), nonzero for \(s\ge5\). For \(n=10\), it is \(2(7s-40)\), nonzero at every integral \(s\). This excludes (4) completely in the required range.

## A three-chain and a highest line

Write the heads as \(\gamma_i\) and \(\gamma_ell\), with \(\min(i,\ell)=0\). If \(\ell=i+1\), the separate line and the last chain coefficient have the same body weight, hence proportional auxiliary highest coefficients; the tensor has rank at most three. Otherwise the mixed and half-spin blocks cannot match their highest-weight difference, a nonzero multiple of four. Only \(\Lambda^2R_j\) remains.

Suppose the chain starts at \(i=0\) and the separate line is \(\gamma_\ell\). For \(\ell\ge3\), the lowest line output forces its auxiliary coefficient to be \(w_1\). The middle quadratic outputs of that line lie below every chain output and are independent, because \(\ell\ge1\) makes all six line outputs independent. They would force \(HHw_1=0\), impossible. Thus only \(\ell=2\) remains.

Suppose instead that the separate highest line is \(\gamma_0\), and the chain starts at \(i\ge1\). If \(i\ge2\), the exclusive \(yz\gamma_0\) row forces its auxiliary highest coefficient to be \(w_1\). The chain would then require a still larger auxiliary highest weight, impossible. Thus only \(i=1\) remains.

In either surviving arrangement, the exclusive lowest output forces the final auxiliary highest coefficient to be \(w_1\), and the total spin is

\[
n+d-5,
\tag{7}
\]

four below the absolute maximum \(n+d-1\). We now exclude the entire highest block (7), retaining both arrangements and all their free corrections.

## The complete deficit-four determinant

Let \(v_a=w_{2a+1}\), of auxiliary spin \(J=n-2a-1\), and let \(\gamma_j\) have body spin \(L=d-2j\). Use the normalized Clebsch–Gordan highest coupling

\[
H(a,j,c)=\sum_{i=0}^c(-1)^i\binom ci
\frac{(2L-c+1)_i}{(2J)_{\underline i}}
F_A^iv_a\otimes F_B^{c-i}\gamma_j.
\tag{8}
\]

The complete basis of (7), for \(d\ge4\), is

\[
H(0,0,4),\ H(0,1,2),\ H(0,2,0),\
H(1,0,2),\ H(1,1,0),\ H(2,0,0).
\tag{9}
\]

Normalize the actual compound by the proved scalar isomorphism \(\Delta:S_d\to S_{d+2}/\mathcal H_{d+2}\). At each body weight, this is the inverse of the full matrix consisting of \(\Delta\) times the source monomials and the one harmonic relation from \((x+2ty+t^2z)^{d+2}\). Thus every target relation is retained.

The exact six-by-six matrices and their row-factorized determinant certificates are saved in [scalar-four-deficit-8.json](scalar-four-deficit-8.json) and [scalar-four-deficit-10.json](scalar-four-deficit-10.json). The [symbolic script](scalar-four-deficit.py) generates (8)–(9), applies all six coefficients of the original compound, performs the complete quotient, and verifies that every image lies in the full highest block. It rejects floating-point coefficients.

Their determinants are

\[
\boxed{
\det\mathcal K_{8,d}
=\frac{212336640(d-2)(d+7)
(d^4+3d^3-84d^2-34d+24)}
{(2d-1)(2d+1)^2(2d+3)^3},}
\tag{10}
\]

\[
\boxed{
\det\mathcal K_{10,d}
=\frac{1105920000(d-3)
(d^5+13d^4-141d^3-1663d^2+110d+600)}
{(2d-1)(2d+1)^2(2d+3)^3}.}
\tag{11}
\]

Here juxtaposition of the parenthesized polynomial with the preceding factors denotes multiplication.

Both are nonzero at every integer \(d\ge4\). For the quartic \(P_4\) in (10), on \(4\le d\le7\) one has

\[
P_4(d)=d^2(d^2+3d-84)-34d+24<0,
\]

while

\[
P_4(8+t)=t^4+35t^3+372t^2+1246t+8>0
\quad(t\ge0).
\]

For the quintic \(P_5\) in (11), put \(f(d)=d^3+13d^2-141d-1663\). It is increasing for \(d\ge4\), and \(f(11)=-310\). Thus on \(4\le d\le11\),

\[
P_5(d)\le-310d^2+110d+600<0.
\]

For the remaining integral range,

\[
P_5(12+t)=t^5+73t^4+1923t^3+21773t^2+92822t+37200>0.
\]

This proves the required uniform nonvanishing, without sampling scalar depths. Consequently the entire type \(3+1\) is excluded.

## The regular four-chain and the high-depth theorem

The [complete regular-four-chain calculation](scalar-four-chain.md) excludes the last raising type at (1), for every \(d\ge4\), retaining the full chain parameter and all auxiliary blocks. Its exterior-square obstruction has factor

\[
n(n-4)(2d-n+4)(2d+3n-6),
\]

which is nonzero for \(n=8,10\), \(d\ge4\). The mixed and half-spin branches are excluded there as well.

All five four-dimensional Jordan types are now excluded, and the earlier sections retain every lower-rank degeneration. The closed projective rank-at-most-four raw-kernel locus is Borel-stable at (1); if nonempty, it would contain one of these highest points. Therefore that locus is empty for every scalar depth \(s\ge5\).

## The complete depth-four boundary

At \(s=4\), \(d=3\), choose \(j=4\) for even \(h\), and \(j=3\) for odd \(h\), with the same paired half-spin completion. Thus \(n=8\) or \(n=6\). Both choices are available for every corresponding physical \(q\ge9\).

A common \(\Delta\) factor has source dimension only three and is excluded by the same-witness lower-rank statements. The lower-rank statements at \(n=6,8,d=3\) follow from the canonical plane, three-chain, and raising-type formulas already cited: none has its rank-one resonant depth here, and the three-chain obstruction is nonzero. Types \(2+1+1\) and \(1+1+1+1\) have too many distinct scalar highest heads, since \(S_3=V_6\oplus V_2\).

The type \(2+2\), and every regular four-chain with nonzero lowest body square, lie in the full total-spin-deficit-three block. With \(n\) retained as an indeterminate, its exact three-by-three determinant is

\[
\boxed{-\frac{5n^3(n-10)(n-4)(n-2)}{63}.}
\tag{12}
\]

It is nonzero at both auxiliary representations \(n=6,8\). The full matrix is [scalar-four-deficit-symbolic-drop-3-body-3.json](scalar-four-deficit-symbolic-drop-3-body-3.json).

The only rank-four type \(3+1\) still possible has the chain on \(\Delta S_1\) and the separate line \(x^3\). It lies in deficit four. Delete precisely the absent covariant \(H(0,2,0)\) from (9), and compute the full actual quotient. Its five-by-five determinant, again with arbitrary \(n\), is

\[
\boxed{-\frac{n^2(n-10)(n-4)(n-2)}{3969}
\bigl(n^5-106n^4+2780n^3-14120n^2+12384n-2304\bigr).}
\tag{13}
\]

The final polynomial equals \(34560\) at the spin-three representation and \(215040\) at the spin-four representation. Thus it is nonzero at both required blocks. The full matrix is [scalar-four-deficit-symbolic-body-3.json](scalar-four-deficit-symbolic-body-3.json). Equations (12)–(13) are symbolic auxiliary-size identities for one structural body boundary, with arbitrary physical multiplicities.

Finally the exceptional regular four-chain with vanishing lowest square is the \(d=3,\lambda=1/18\) branch in [scalar-four-chain.md](scalar-four-chain.md). Its exact quotient equations exclude all \(n\ge8\), and its recorded extension to \(n=6\) has the already nonzero necessary scalar \(10J(J+1)-48\), with \(J\ge3\). Thus no source-boundary branch remains.

The same closed projective incidence argument proves rank-at-most-four absence at the complete scalar depth-four source.

## Generic projection and the complete scalar theorem

For each physical scalar depth \(s\ge4\), the preceding sections supply one actual witness with no nonzero coefficient-rank-at-most-four raw source. Proper projection of the closed projective incidence therefore gives a nonempty open in the irreducible space of the three original alternating matrices. Only finitely many scalar depths occur at fixed \(q\); their opens have nonempty intersection.

Projection to a scalar depth followed by any functional on its complete symplectic multiplicity factor preserves the actual raw equation and cannot increase coefficient rank. Hence, on one common nonempty actual-net open,

\[
\boxed{
K_\Omega a=0,\quad t(a)\le4
\quad\Longrightarrow\quad
\operatorname{pr}_{b=0,\ s\ge4}a=0,
\qquad q\ge9\text{ odd}.}
\tag{14}
\]

Depths one and two have their separately accepted complete generic injections. The [complete actual depth-three theorem](scalar-polynomial-normal.md) gives a nonempty generic rank-at-most-four exclusion at that depth for every odd \(q\ge9\). For odd \(h\), its spin-three witness has full injection. For even \(h\), it retains the entire special kernel, its exact smooth rank-four fiber, the rank-constrained normal, and a clean-fiber argument excluding ramified branches. The special-net depth-three kernels in [scalar-four-chain.md](scalar-four-chain.md) are real and are removed by this actual deformation, not by assuming that a larger even spin is generic.

Intersect those three depth-specific opens with the finite intersection giving (14). All are nonempty opens in the same irreducible space of three original alternating matrices. Applying arbitrary functionals on every full symplectic multiplicity space gives the simultaneous conclusion:

**Theorem.** For every odd \(q\ge9\), there is one nonempty actual-net Zariski open such that

\[
\boxed{
K_\Omega a=0,\quad t(a)\le4
\quad\Longrightarrow\quad\operatorname{pr}_{b=0}a=0.}
\tag{15}
\]

Every scalar depth and multiplicity is included in (15), and there is no quadratic-shadow hypothesis.

This is a raw-source projection theorem. It neither passes scalar projections through eta nor removes incoming images, eta boundaries, spectator terms, primitive corrections, or higher compounds. Full second-compound injection and RC remain unresolved.
