# Moving support and ten-column literal cycle detection

Date: 2026-10-25. Author: Lacia research team.

Status: new uniform analytical results, awaiting independent review. When odd \(q\ge881\), one nonempty full coefficient open has no nonzero degree-\((q+1)\) cycle supported in any codimension-ten subspace. Consequently every ten-tuple of maximal-rank symplectic powers with independent support normals has no common literal cycle for each coefficient in this open. Nevertheless, no ten powers, even with independently varying bodies, are jointly injective on the full ambient source in the same range. The principal-cohomology column theorem remains open because its independent boundary primitives are not eliminated here.

The unit [entry](../ENTRY.md) was read in full. No finite \((q,N)\) exterior instance, enumeration, or numerical rank certificate is used. The threshold is obtained from one symbolic estimate and is not optimized.

## Statement

Write

\[
q=2s+3,\qquad R\cong\mathbb C^{6s+7},\qquad k=q+1=2s+4.
\]

**Theorem.** Suppose \(s\ge439\), equivalently odd \(q\ge881\).

1. There is one nonempty Zariski open of actual coefficients \(\gamma\in\Lambda^qR\) such that, simultaneously for every codimension-ten subspace \(H\subset R\),
   \[
   \gamma:\Lambda^{q+1}H\hookrightarrow\Lambda^{2q+1}R.
   \tag{1}
   \]
2. For every coefficient in that same open, and every ten maximal-rank two-forms \(\Omega_i\in\Lambda^2R\) whose support hyperplanes have independent normals,
   \[
   \ker\gamma\cap\bigcap_{i=1}^{10}
   \ker\left(\Omega_i^s:\Lambda^{q+1}R\to\Lambda^{2q-2}R\right)=0.
   \tag{2}
   \]
   This coefficient open can be intersected with the accepted balanced coefficient open.
3. For every ten two-forms \(\Omega_i\), including degenerate forms, the ambient common kernel in (2) before intersection with \(\ker\gamma\) is nonzero.

The coefficient open is independent of both the support and the power tuple. In particular, each nonzero degree-\((q+1)\) cycle has support codimension at most nine there. The second statement also gives a nonempty joint open in the actual coefficient and power parameters, because (2) is the injectivity of one stacked matrix of actual exterior multiplications.

## Weighted wedge tensor on a fixed support

Choose \(R=H\oplus U\), with

\[
d=\dim H=6s-3,\qquad\dim U=10,\qquad
\kappa=\binom d{2s+4}.
\]

The actual coefficient tensor

\[
T:\Lambda^qR\otimes\Lambda^kH\longrightarrow\Lambda^{q+k}R
\]

splits by carrier degree \(j\). Set

\[
d_j=\binom{10}j,\qquad
a_j=\binom d{2s+3-j},\qquad
c_j=\binom d{2s-10+j}.
\tag{3}
\]

The coefficient and target blocks have dimensions \(d_ja_j\) and \(d_jc_j\). The target formula uses exterior duality on \(H\), since its body degree is \(4s+7-j\). For \(s\ge5\), all eleven wedge blocks are nonzero.

Use invariant Hermitian metrics for \(U(H)\), orthogonal carrier monomials, and equal metrics on the carrier copies at each degree. The source \(\Lambda^kH\) is irreducible. Independently rescaling the nonzero wedge blocks allows their contributions to the source Gram operator to be any scalars \(w_j I\), where

\[
w_j>0,\qquad\sum_{j=0}^{10}w_j=1.
\]

The coefficient and target Gram operators are scalar on each carrier copy. Their scalars are, by the common tensor trace,

\[
\frac{w_j\kappa}{d_ja_j},\qquad
\frac{w_j\kappa}{d_jc_j}.
\tag{4}
\]

There are no off-diagonal carrier terms: the output carrier monomial is exactly the coefficient carrier monomial. Thus this calculation does not collapse inequivalent carrier blocks.

Define the explicit capacity

\[
C_s=\sum_{j=0}^{10}d_j
\min\left\{\frac{a_j}{3},\frac{2c_j}{3}\right\},
\qquad
w_j=\frac{d_j}{C_s}
\min\left\{\frac{a_j}{3},\frac{2c_j}{3}\right\}.
\tag{5}
\]

Equations (4)--(5) give

\[
\|G_{\rm coefficient}\|\le\frac{\kappa}{3C_s},
\qquad
\|G_{\rm target}\|\le\frac{2\kappa}{3C_s}.
\tag{6}
\]

The differentiated rank-stratum argument used in the [single-power theorem](odd-maximal-power-rank.md) now applies to this actual wedge tensor. More explicitly, if a smooth affine source rank-\(r\) stratum has dimension \(e\), differentiating its coefficient-kernel sections makes the tensor vanish on the product of its tangent space, coefficient kernel, and left kernel. The three commuting slot projections then have total trace at most twice the tensor norm. Since the source Gram is the identity, (6) implies

\[
e\le\theta_s r,
\qquad
\theta_s\le\frac{\kappa}{C_s}.
\tag{7}
\]

When \(C_s>\kappa\), every nonzero projective source rank stratum has dimension strictly less than the number of actual linear coefficient conditions it imposes. The bad-coefficient incidence has dimension strictly below \(\dim\Lambda^qR\). Its projection is closed because the source is projective. This first proves generic coefficient injection for each fixed \(H\). The dimension margin below makes the assertion simultaneous over all \(H\). Every coefficient slot in this argument belongs to the same actual \(\gamma\).

## Exact asymptotic capacity and an explicit range

Relative to \(B_s=\binom d{2s}\), fixed binomial shifts give

\[
\frac{\kappa}{B_s}\longrightarrow16,\qquad
\frac{a_j}{B_s}\longrightarrow2^{3-j},\qquad
\frac{c_j}{B_s}\longrightarrow2^{j-10}.
\tag{8}
\]

At the chosen coefficient-to-target Gram ratio \(1:2\), the two limiting entries in (5) cross at \(j=6\). Put

\[
S_4=\sum_{j=0}^4\binom{10}j2^j=4521,
\qquad
S_5=S_4+\binom{10}5 2^5=12585.
\]

By binomial symmetry,

\[
\begin{aligned}
\lim_{s\to\infty}\frac{C_s}{B_s}
&=\frac{2S_5}{3\cdot1024}
+\frac{S_4}{3\cdot128}\\
&=\frac{10223}{512}.
\end{aligned}
\tag{9}
\]

In particular,

\[
\limsup\theta_s\le\frac{8192}{10223}<1.
\tag{10}
\]

An explicit sufficient range follows without evaluating any exterior matrix. Every downward binomial ratio used to compare the entries in (3) with \(\kappa\) is at least

\[
r_s=\frac{2s-9}{4s+7}
=\frac12\left(1-\frac{25}{4s+7}\right).
\tag{11}
\]

Indeed, \(a_j/\kappa\) uses \(j+1\) successive downward ratios and \(c_j/\kappa\) uses \(14-j\); all their numerator degrees lie between \(2s-9\) and \(2s+4\). Both numbers of factors are at most fourteen. Hence (9), applied termwise to (5), gives

\[
\frac{C_s}{\kappa}
\ge\frac{10223}{8192}
\left(1-\frac{25}{4s+7}\right)^{14}
\ge\frac{10223}{8192}
\left(1-\frac{350}{4s+7}\right).
\tag{12}
\]

At \(s=439\), the last expression is

\[
\frac{10223\cdot1413}{8192\cdot1763}
=1+\frac{2603}{14442496}>1;
\]

it increases with \(s\). This proves the fixed-support injection for every \(s\ge439\).

For comparison, on a codimension-nine support, the corresponding full-source asymptotic capacity is

\[
\max_{0\le t\le1}
\sum_{j=0}^9\binom9j
\min\{t2^{3-j},(1-t)2^{j-9}\}
=\frac{8553}{640}<16.
\tag{13}
\]

To verify the maximum, the concave piecewise-linear function changes slope at the usual equality points. At \(t=1/5\), the derivative immediately before is \(7\cdot2851/512>0\), and immediately after is \(-203/512<0\); its value is \(3\cdot2851/640\). Thus every carrier-preserving equivariant weighting for the full exterior source on a codimension-nine support has asymptotic slope at least \(10240/8553>1\). Extra primitive conditions could still improve that source; (13) is not an obstruction to actual coefficient injection.

## Simultaneous moving support

The fixed-support estimate has enough coefficient codimension to absorb the entire Grassmannian. For every nonzero \(a\in\Lambda^{q+1}R\), the actual coefficient slice has rank at least

\[
\operatorname{rank}\left[a:\Lambda^qR\longrightarrow\Lambda^{2q+1}R\right]
\ge R_q:=\binom{2q-3}{q}.
\tag{14}
\]

Choose a nonzero coordinate coefficient \(a_I\), with \(|I|=q+1\). Restrict coefficient columns to the \(q\)-subsets \(J\subset I^c\), and restrict output rows to \(I\cup J\). A column \(J'\subset I^c\) can enter row \(I\cup J\) only when \(J'\subset J\), hence only when \(J'=J\). The resulting square minor is diagonal with entries \(\pm a_I\), proving (14).

Put \(\lambda_s=\kappa/C_s\). For a fixed \(H\), (7) bounds the dimension of the projective source rank-\(r\) stratum by \(\lambda_s r-1\). The condition \(\gamma a=0\) imposes \(r\) actual coefficient equations. Thus the bad-coefficient incidence over this stratum has dimension at most

\[
\dim\Lambda^qR-(1-\lambda_s)r-1,
\]

and its union has coefficient codimension at least

\[
\boxed{\left\lceil(1-\lambda_s)R_q+1\right\rceil.}
\tag{15}
\]

The explicit estimate (12), valid for every \(s\ge439\), gives

\[
\frac{C_s}{\kappa}\ge\frac{14445099}{14442496},
\qquad
1-\lambda_s\ge\frac{2603}{14445099}>\frac1{6000}.
\tag{16}
\]

For \(q\ge881\), binomial unimodality and \(2q-5\ge3q/2\) give

\[
R_q\ge\binom{2q-3}{3}\ge\frac{9q^3}{16},
\qquad
\frac{R_q}{6000}>30q>10(3q-12).
\tag{17}
\]

The last quantity is exactly the dimension of

\[
\mathcal G=\operatorname{Gr}(3q-12,R).
\]

Let \(\mathcal S\) be its tautological subbundle and form the closed incidence

\[
\mathcal I=\{(\gamma,H,[a]):
H\in\mathcal G,\ [a]\in\mathbb P(\Lambda^{q+1}H),\ \gamma a=0\}.
\]

The projective bundle \(\mathbb P(\Lambda^{q+1}\mathcal S)\) is proper, so the projection of \(\mathcal I\) to the coefficient space is closed. By (15)--(17), its dimension is at most

\[
\dim\Lambda^qR-(1-\lambda_s)R_q-1+\dim\mathcal G
<\dim\Lambda^qR.
\]

Its complement is the required single nonempty full coefficient open. This proves the simultaneous statement (1), with the same threshold as the fixed-support calculation. A vector supported in a subspace of codimension greater than ten is also contained in a codimension-ten support, so the stated support bound follows as well.

The [general source-extension lemma](robust-quartic-cycle-exclusion.md#enlarging-a-controlled-tensor-source) also applies here. For any fixed \(Z\supset\Lambda^{q+1}H\), with \(e=\dim(Z/\Lambda^{q+1}H)\), the bad coefficient codimension is at least

\[
\boxed{\left\lceil(1-\lambda_s)R_q-e+1\right\rceil.}
\tag{18}
\]

For an algebraic family of such extensions, its parameter dimension must additionally be subtracted. This is available for genuine restrictions on boundary directions; it does not allow arbitrary coefficient-dependent extensions without counting their incidence parameters.

## Moving support and the exact quadratic quotient

Let \(\Omega\) have maximal rank on \(R\), and let \(V\) be its support hyperplane. Write \(R=V\oplus\mathbb Ce\). On the component containing \(e\), multiplication by \(\Omega^s\) is the hard-Lefschetz isomorphism

\[
\Omega^s:\Lambda^qV\xrightarrow{\sim}\Lambda^{2q-3}V.
\]

On \(\Lambda^{q+1}V\), its kernel is exactly the primitive space. Consequently,

\[
\ker\left(\Omega^s:\Lambda^{q+1}R\to\Lambda^{2q-2}R\right)
=P_V^{q+1}\subset\Lambda^{q+1}V.
\tag{19}
\]

For maximal-rank forms \(\Omega_1,\ldots,\Omega_m\), put

\[
H=\bigcap_iV_i,\qquad d=\dim H\ge6s+7-m.
\]

Let \(\tau_i\in\Lambda^2H^*\) be the restriction to \(H\) of the inverse alternating form of \(\Omega_i\) on \(V_i\). The contraction characterization of symplectic primitivity and (19) give the exact identity

\[
\boxed{\quad
\bigcap_i\ker\Omega_i^s
=\{a\in\Lambda^kH:\iota_{\tau_i}a=0\text{ for all }i\}.
\quad}
\tag{20}
\]

Under the natural pairing with \(\Lambda^kH^*\), contraction is transpose to exterior multiplication. Therefore

\[
\boxed{\quad
\dim\bigcap_i\ker\Omega_i^s
=\dim\left[\Lambda H^*/(\tau_1,\ldots,\tau_m)\right]^k.
\quad}
\tag{21}
\]

This keeps the actual dependence of the inverse forms and does not replace their contractions by unrelated linear maps. For ten independent support normals, (19) places the common ambient kernel inside the source of (1). Since (1) holds simultaneously for all these supports, this proves (2) simultaneously for all the stated power tuples.

## Why varying the bodies cannot give ambient injection

The quotient in (21) supplies a general obstruction. For any \(m\) even quadratic forms \(\tau_i\) on a \(d\)-dimensional space, put

\[
E=\Lambda H^*,\qquad Q=E/(\tau_1,\ldots,\tau_m),\qquad
D=\lfloor d/2\rfloor.
\]

The algebra generated by the \(\tau_i\) has dimension at most \(\binom{D+m}m\), because all its monomials of total quadratic degree above \(D\) vanish. Lifts of a graded basis of \(Q\) generate \(E\) as a module over this algebra: substitute \(E_j=Q_j+\sum_i\tau_iE_{j-2}\) and induct on degree. If \(Q^k=0\), generation in degree one implies \(Q^j=0\) for every \(j\ge k\). It follows that

\[
\boxed{\quad
Q^k=0\quad\Longrightarrow\quad
2^d\le\binom{D+m}m\sum_{j=0}^{k-1}\binom dj.
\quad}
\tag{22}
\]

For fixed \(m\), the right side divided by \(2^d\) tends to zero along \(d=6s+O(1)\), \(k=2s+4\): the first factor is polynomial and the binomial lower tail is exponentially small. Thus no fixed number of varying powers is ambient injective for all sufficiently large \(s\).

For the explicit ten-column range above, let \(d_0=6s-3\), and suppose first that all ten forms have maximal rank. Their support intersection has \(d\ge d_0\). The normalized binomial lower tail decreases when \(d\) increases, by the elementary coupling of binomial random variables. Also, for \(d_0\ge30\),

\[
\binom{\lfloor d/2\rfloor+10}{10}\le d_0^{10},
\]

because \(d\le6s+7=d_0+10\). For \(s\ge29\),

\[
\frac12-\frac{k-1}{d_0}
=\frac{s-9/2}{6s-3}\ge\frac17.
\]

The binomial Chernoff bound therefore makes the necessary right side of (22), divided by \(2^d\), at most

\[
d_0^{10}\exp(-2d_0/49)<1
\qquad(d_0\ge2631).
\tag{23}
\]

For the last strict inequality, at \(d_0=2631\) one has \(10\log d_0<80<2d_0/49\), and the difference \(2d_0/49-10\log d_0\) increases for \(d_0>245\). Since \(s\ge439\) gives \(d_0\ge2631\), (22) contradicts ambient injectivity. Formula (21) proves assertion 3 for maximal-rank forms.

Finally, ambient injection is an open minor condition in the affine space of tuples \((\Omega_i)\). Any nonempty such open would meet the dense open of maximal-rank tuples. Thus its impossibility there excludes degenerate tuples as well. The same conclusion holds for fewer than ten powers by padding a family with repeated forms.

## Remaining principal condition

For the actual cohomology problem, a kernel representative satisfies

\[
\gamma a=0,\qquad
\Omega_i^s a=\gamma b_i,
\qquad b_i\in\Lambda^{q-2}R.
\tag{24}
\]

The support conclusion in (19) applies when the right side is zero. No argument here forces the independent \(b_i\) in (24) to come from one vector \(v\) as \(b_i=\Omega_i^s v\). If such alignment were proved, subtracting \(\gamma v\) would reduce (24) to (2), and the ten principal columns would be injective. The new theorem completely handles that resulting literal-cycle obligation in the stated range, uniformly over the supports and powers, but it does not supply the alignment.

The extension bound (18) does not directly absorb unrestricted primitives. Their naive parameter count is \(10\binom{3q-2}{q-2}\), while the available margin is a positive constant times \(R_q=\binom{2q-3}{q}\). Their ratio grows exponentially like \((27/16)^q\), up to a polynomial factor. Moreover the spaces obtained by lifting \(\gamma b_i\) depend on \(\gamma\). A useful application of (18) therefore requires a smaller actual boundary family or an independent algebraic parameterization of its allowed directions.

The moving-body conclusion is therefore precise: ten powers necessarily leave ambient vectors, yet generic actual coefficients remove every literal cycle among them. Their remaining possible cohomological kernel must involve nonzero and nonaligned boundary primitives.
