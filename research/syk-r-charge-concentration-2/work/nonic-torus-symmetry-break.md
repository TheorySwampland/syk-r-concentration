# Nonic torus symmetry break

Status: analytic obstruction and exact necessary-condition census. No new physical wall-rank witness is claimed.

## Result

Breaking only the spectator torus, or breaking any directions confined to one local seven-dimensional block, cannot repair the torus-invariant nonic family. A full diagonal identification of two local rank-two tori also fails: even after this two-direction break, there are at least \(1548\) genuine degree-eleven classes.

An exact census tests eleven selected breaks by two independent characters. All eleven retain more than \(454\) isolated obstructed weights. This is not an exhaustive theorem about every two-character lattice.

The first candidate considered here that survives these tests breaks the entire local torus in one block and one short-character direction in a second block. Its retained torus has rank six. The known long/doubled-short parity obstruction drops to \(396\), which is below the cohomology allowance \(454\), leaving only \(58\) dimensions beyond that forced contribution. This is only a necessary gate: its largest physical degree-eleven weight sector has dimension \(461553\), so a direct dense wall test is not practical.

The [census executable](nonic-torus-break-census.py) and [exact record](nonic-torus-break-census.json) preserve the tested lattices, their quotient coordinates, every isolated-weight count, and the rank-six resource gate:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-torus-break-census.py --output research/syk-r-charge-concentration-2/work/nonic-torus-break-census.json
```

## Local multiplication model

Use the four seven-dimensional blocks and spectator space from the [coupled filtration](nonic-coupled-filtration.md). Let \(w_1=(1,0)\), \(w_2=(0,1)\), \(w_3=(-1,-1)\). Write \(L\) for a local long-root weight \(w_i-w_j\), and \(D\) for a doubled-short weight \(\pm2w_i\). Each type has six weights.

At a long weight, choose its degree-two monomial \(r=x_i y_j\). The local weight space is

\[
r\,\Lambda(z)\otimes\mathbb C[p]/(p^2),
\qquad \deg r=2,\quad \deg z=1,\quad \deg p=2,
\]

where \(p=x_k y_k\) on the unused index. Multiplication by the physical cubic is multiplication by \(zp\) in this residual algebra.

At a doubled-short weight, choose its degree-three monomial \(s\). The weight space is

\[
s\,\Lambda(z),\qquad\deg s=3,
\]

and the physical cubic annihilates it. At spectator weight zero the residual algebra is

\[
\Lambda(z_0)\otimes\mathbb C[p_0]/(p_0^2),
\qquad p_0=xy.
\]

At spectator weight \(+1\) or \(-1\), factor out \(x\) or \(y\); only \(\Lambda(z_0)\) remains.

All these are literal cyclic multiplication modules. Every invariant physical multiplier acts through multiplication by its surviving residual polynomial. Thus their tensor products have a graded-commutative Frobenius algebra as residual module.

If the residual source degree \(d\) is odd, an odd coefficient of degree nine gives the alternating pairing

\[
(u,v)\longmapsto\operatorname{top}(uCv)
\]

whenever the residual socle degree is \(2d+9\). An odd-dimensional source therefore forces a kernel vector for every coefficient. In the sectors used below, the physical source has degree eleven, and the incoming physical degree-two space is zero. Each forced vector is a genuine cohomology class.

## One-block break is insufficient

Remove the entire torus on block \(A\), retaining the other three local tori and the spectator torus. Select two doubled-short weights and one long weight on those three retained blocks. Their common degree shift is eight. The residual algebra is

\[
R=\Lambda(\mathbb C^{11})\otimes
\mathbb C[p,p_0]/(p^2,p_0^2),
\]

with \(11\) odd degree-one generators: seven from \(A\), three retained local \(z\)'s, and \(z_0\). Its socle degree is fifteen. The source is \(R^3\), of dimension

\[
\binom{11}{3}+2\binom{11}{1}=187,
\]

which is odd. Choosing the long block in three ways and the three weights independently gives

\[
3\cdot6^3=648
\]

genuine classes for every coefficient in this enlarged family. Any break confined to a single local block defines a subfamily and inherits the obstruction.

Removing the spectator torus as well does not help this count. It replaces the \(11\) odd generators and two even pairs by \(13\) odd generators and one even pair. The source dimension becomes

\[
\binom{13}{3}+\binom{13}{1}=299,
\]

again odd.

The incoming map has rank \(465\) on a nonempty open of either family. One explicit witness is \(C=\phi_A\omega^3\), where \(\omega\) is a maximal-rank invariant quadratic on the 24-dimensional complement of \(A\). The nine local pairs, the spectator pair, and two pairs among the four neutral \(z\)-coordinates make such a quadratic. Local injection by \(\phi_A\) through degree two and symplectic Lefschetz injection by \(\omega^3\) prove incoming injection. Hence generic raw kernel dimension is at least \(648+465=1113\); upper semicontinuity gives that raw lower bound everywhere in the family.

## Full pair diagonal still fails

Break two characters by identifying the tori on blocks \(A,B\) oppositely. A retained character on this pair is

\[
\gamma=w_A-w_B.
\]

The other two local tori and the spectator torus remain independent. There are three useful pair-character families.

For a vertex character \(\gamma=\pm4w_i\), the pair weight space is a fixed degree-six monomial times \(\Lambda(z_A,z_B)\). Taking long weights on the other two blocks and spectator weight zero gives a degree-one residual source of dimension five. Its alternating pairing forces

\[
6\cdot6^2=216
\]

classes.

For an edge midpoint \(\gamma=2(w_i-w_j)\), the pair module is

\[
a\,\Lambda(z_A,z_B)\otimes Q,\qquad
\deg a=4,\qquad
Q=\left(\Lambda(\mathbb C^2_{+1}\oplus\mathbb C^2_{-1})\right)_0,
\]

with

\[
\operatorname{Hilb}(Q)=1+4t^2+t^4.
\]

This identification can be checked directly at \(\gamma=(4,2)\). The maximal first charge forces the four factors

\[
a=A x_1\,A y_3\,B y_1\,B x_3.
\]

All four coordinates with negative first charge are forbidden. The remaining coordinates are \(z_A,z_B\) and \(A x_2,A y_2,B x_2,B y_2\), whose remaining charges are \(+1,-1,-1,+1\). Their zero-charge subalgebra is exactly \(Q\). Any invariant multiplier involving a forbidden coordinate must also involve a mandatory coordinate and therefore annihilates \(a\). Every surviving multiplier acts by literal multiplication in the displayed residual algebra.

The midpoint cases give:

| Other two local types | Spectator weight | Residual source degree | Source dimension | Forced class count |
| --- | --- | ---: | ---: | ---: |
| \(LL\) | \(0\) | 3 | \(45\) | \(216\) |
| \(DL\) or \(LD\) | \(+1\) or \(-1\) | 1 | \(5\) | \(864\) |
| \(DD\) | \(0\) | 1 | \(5\) | \(216\) |

For example, the first source has Hilbert series

\[
(1+t)^5(1+4t^2+t^4)(1+t^2)^3,
\]

whose degree-three coefficient is \(10+7\cdot5=45\).

Finally, at \(\gamma=0\), the pair factor is the actual invariant exterior algebra on \(A\oplus B\). It is Frobenius of socle degree fourteen. Its Hilbert polynomial is

\[
P(t)=E_0(t)^2+6E_S(t)^2+6E_L(t)^2+6E_D(t)^2,
\]

where

\[
\begin{aligned}
E_0(t)&=1+t+3t^2+5t^3+5t^4+3t^5+t^6+t^7,\\
E_S(t)&=t+2t^2+3t^3+3t^4+2t^5+t^6,\\
E_L(t)&=t^2+t^3+t^4+t^5,\\
E_D(t)&=t^3+t^4.
\end{aligned}
\]

Choose \(LL\) on the other two blocks and spectator weight zero. The residual source is degree seven in

\[
P(t)(1+t)^3(1+t^2)^3,
\]

and has dimension \(3595\), which is odd. This contributes another \(6^2=36\) classes.

All listed retained characters are distinct. Summing gives

\[
216+216+864+216+36=\boxed{1548}.
\]

Removing the spectator torus after this pair-diagonal break still leaves an obstruction. The vertex \(LL\), midpoint \(LL\), midpoint \(DD\), and pair-zero \(LL\) cases have source dimensions respectively \(7,77,7,6783\), all odd. Their counts sum to

\[
216+216+216+36=684.
\]

Thus this natural three-character break is also insufficient.

## Isolated-weight census

The original rank-nine torus has \(19440\) obstructed weights already visible in the residual algebra model:

| Local type | Spectator weight | Obstructed weight count |
| --- | --- | ---: |
| Two \(D\), two \(L\) | \(0\) | \(7776\) |
| One \(D\), three \(L\) | \(+1\) or \(-1\) | \(10368\) |
| Four \(L\) | \(0\) | \(1296\) |

Let \(L\) be the rational span of the broken characters. Two old weights merge under the connected retained torus precisely when their difference lies in the saturated lattice \(L\cap\mathbb Z^9\). The script computes exact integral quotient coordinates by rational row reduction.

There are \(376707\) old torus weights with a nonzero physical degree-eleven space. A weight is present precisely when the sum of its local minimal degrees and its spectator minimal degree is at most eleven. Local minimal degrees are \(0,1,2,3\) for \(0,S,L,D\), and spectator minimal degree is its absolute weight. The degree-twenty support is identical by the reciprocal local Hilbert polynomials.

If an old obstructed weight is alone in its retained-torus fiber, every newly permitted nonzero-weight coefficient component acts as zero on that block. Its old forced class therefore survives. This yields a rigorous lower bound requiring no rank computation.

Selected two-character results include:

| Broken-character pattern | Forced isolated classes |
| --- | ---: |
| Disjoint short relations on \(AB\) and \(CD\) | \(2224\) |
| Two short relations on three blocks | \(2328\) |
| Full pair diagonal | \(1296\) |
| Sheared pair diagonal | \(1872\) |
| Dilated pair diagonal | \(2232\) |
| Pair diagonal with a spectator component | \(2016\) |
| Common rank-two diagonal through all four blocks | \(8634\) |

All eleven selected two-character cases in the record fail the \(454\)-class budget. The stronger analytic \(1548\) bound for the full pair diagonal detects classes in merged fibers as well; the isolated-weight test alone cannot detect those.

## Candidate after three breaks

Break both local characters on \(A\), and break the \(w_1\) direction on \(B\), retaining the other coordinate of its weight. The partially retained block has neutral coordinates \(z,x_1,y_1\), two coordinates of charge \(+1\), and two of charge \(-1\). Its charge polynomials are

\[
\begin{aligned}
E_{B,0}(t)&=(1+t)^3(1+4t^2+t^4),\\
E_{B,\pm1}(t)&=(1+t)^3(2t+2t^3),\\
E_{B,\pm2}(t)&=t^2(1+t)^3.
\end{aligned}
\]

The retained torus has rank six. The preceding long/double Frobenius analysis yields:

* At \(B\)-charge \(+2\) or \(-2\), and \(DD\) on \(C,D\), spectator zero gives a degree-three residual source of dimension \(299\). This forces \(2\cdot6^2=72\) classes.
* At \(B\)-charge \(+2\) or \(-2\), and \(DL\) or \(LD\) on \(C,D\), spectator weight \(+1\) or \(-1\) gives the same degree-three residual source dimension \(299\). This forces \(2\cdot2\cdot6^2\cdot2=288\) classes.
* At \(B\)-charge zero, and \(LL\) on \(C,D\), spectator zero gives a degree-seven residual source of dimension \(15509\). This forces \(6^2=36\) classes.

The known bound is consequently \(396\). No assertion is made that these exhaust the kernel or all possible obstructions. The original \(19440\)-weight singleton-fiber test gives zero here, illustrating why a passed necessary gate does not prove rank.

The physical invariant six-form space has dimension \(15171\). There are \(60\) remaining weight-type cases after the evident sign and block symmetries. The largest physical source is the all-zero retained weight, of dimension \(461553\). The next is \(304476\). No matrix of either size was allocated.

This leaves a concrete candidate symmetry reduction, but its full wall still requires a structured argument or computation. A sparse perturbation of the old torus family may be more practical than constructing these enlarged blocks directly.

## Short-weight limitation

The same Frobenius argument cannot simply be extended to the short-weight module. At weight \(w_1\), factor out the neutral \(\Lambda(z)\), and write the remaining six basis vectors as

\[
a=x_1,\quad b=y_2y_3,\quad c=x_1p_2,\quad d=x_1p_3,\quad
e=p_1y_2y_3,\quad f=x_1p_2p_3.
\]

Their degrees are \(1,2,3,3,4,5\). As modules for the even \(p_i\), the spans of \(a,c,d,f\) and of \(b,e\) are separate Frobenius pieces. But the two invariant cubic volume forms connect them: up to the displayed exterior orientation, \(v a=-e\) and \(u b=-f\), while the other cubic products vanish. Arbitrary invariant physical multiplier terms can use these two links independently.

There is no nondegenerate degree-six pairing on this six-dimensional module that is associative for the complete invariant algebra action. Associativity with \(u\) would give \(\langle ub,a\rangle=\pm\langle b,ua\rangle=0\), forcing \(\langle f,a\rangle=0\), although the one-dimensional extreme degrees require that pairing to be nonzero. Thus the direct alternating Frobenius argument used above does not force a class in a short-containing sector. This is a limitation of that obstruction, not a rank proof for those sectors.

The six-dimensional module is also graded indecomposable. A degree-preserving endomorphism must send \(a\) and \(b\) to scalar multiples \(\lambda a,\mu b\). The \(p_i\)-actions then scale \(c,d,f\) by \(\lambda\) and \(e\) by \(\mu\); the two cubic links force \(\lambda=\mu\). Hence its graded endomorphism algebra consists only of scalars. Restoring \(z\) permits an apparent term \(b\mapsto\mu b+\nu za\), but commuting with \(p_2\) forces \(\nu=0\). There is therefore no invariant graded splitting that would justify applying the two separate even-piece parity counts.
