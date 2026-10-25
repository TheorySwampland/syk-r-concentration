# Polynomial loss for the secondary pencil

Date: 2026-10-25. Author: Lacia research team.

Status: exact Toeplitz normalization, a quantitative equivalence between generic injectivity and polynomial-loss coercivity, an integral comparison with the actual quadratic Schur kernel, and a uniform rank-drop theorem on corank-two symplectic powers. No generic-rank theorem for the compressed pencil is proved.

The unit [entry](../ENTRY.md) was reread in full. This note uses the exact compressed-module identification in [even polarization width](secondary-even-polarization-width.md#coefficient-sheaf-and-growth-criterion). No finite exterior instance, enumeration, or numerical rank computation is used.

## Compressed pencil

Let \(q\ge7\) be odd, put \(N=3q-3\), \(k=q-5\), and write \(E=\Lambda W\), where \(\dim W=N\). Fix the \(\eta\)-coefficient degree \(b\), and retain the actual universal homology spaces
\[
\mathsf A_b=H_\eta^{b,q+1},
\qquad
\mathsf B_b=H_\eta^{b,2q-4}.
\]
Set
\[
U=\Lambda^kW,\qquad R=S_H=\operatorname{Sym}(U^*),
\qquad D=\dim U.
\]
After choosing Hermitian inner products and an orthonormal coefficient basis, the induced multiplication by the actual even form is the linear pencil
\[
T_b(x)=\sum_{i=1}^D x_iT_i:\mathsf A_b\longrightarrow\mathsf B_b.
\tag{1}
\]
Its degree-\(a\) polynomial map is
\[
T_{b,a}:R_a\otimes\mathsf A_b
\longrightarrow R_{a+1}\otimes\mathsf B_b.
\tag{2}
\]
The cited reduction proves, over the full polynomial coefficient ring,
\[
\mathcal Q_{a,b}=\ker T_{b,a},
\qquad
\mathcal K_b=\ker\left[R\otimes\mathsf A_b
\longrightarrow R(1)\otimes\mathsf B_b\right].
\tag{3}
\]
Throughout, the grading convention is \(M(t)_a=M_{a+t}\).

## Exact Toeplitz identity

Use the Fischer norm \(\|x^\alpha\|_F^2=\alpha!\) on \(R_a\). On \(\mathbb P(U)\), equip \(\mathcal O(a)\) with the Fubini–Study metric and normalize the invariant measure to have mass one. Equivalently, integrate the homogeneous polynomial on the unit sphere in \(U\). For \(f\in R_a\),
\[
\|f\|_{\mathrm{sph},a}^2
=c_a\|f\|_F^2,
\qquad c_a=\frac{(D-1)!}{(a+D-1)!}.
\tag{4}
\]
This follows by integrating monomials: different monomials are orthogonal, and
\(\int |z^\alpha|^2\,d\mu=\alpha!(D-1)!/(a+D-1)!\).

Define the positive matrix symbol
\[
\sigma([z])=\frac{T_b(z)^*T_b(z)}{\|z\|^2}.
\tag{5}
\]
It is independent of the nonzero representative of the projective point. Let \(\Pi_a\) denote orthogonal projection onto the holomorphic sections of \(\mathcal O(a)\otimes\mathsf A_b\).

**Proposition.** Under the unitary identification \(f\mapsto c_a^{-1/2}f\) between Fischer polynomials and these sections,
\[
\boxed{\qquad
\frac1{a+D}T_{b,a}^*T_{b,a}
=\Pi_a\sigma\Pi_a.
\qquad}
\tag{6}
\]

Indeed, multiplication by \(T_b(z)\) maps holomorphic sections of \(\mathcal O(a)\otimes\mathsf A_b\) to those of \(\mathcal O(a+1)\otimes\mathsf B_b\). Its squared norm is the integral of \(\langle f,\sigma f\rangle\), so its adjoint product is exactly \(\Pi_a\sigma\Pi_a\). The change from spherical to Fischer norms multiplies this adjoint product by
\(c_a/c_{a+1}=a+D\), proving (6).

There is no asymptotic remainder in (6). In particular, a kernel section lies in \(\ker T_b(z)\) at every point: its nonnegative squared pointwise norm has zero integral, and it is continuous. This agrees with the algebraic kernel sheaf in the cited reduction. A positive generic-rank kernel sheaf would still contribute its leading Hilbert term after twisting; the Toeplitz description does not remove that term through a subleading correction.

## Scalar Fischer inequality

Let \(f\ne0\) be a homogeneous scalar polynomial of degree \(n\), and let \(M_f\) denote multiplication by \(f\). Its Fischer adjoint is \(M_f^*=\overline f(\partial)\). The exact normal-ordering identity is
\[
\boxed{\qquad
M_f^*M_f
=\sum_\alpha\frac1{\alpha!}
M_{\partial^\alpha f}M_{\partial^\alpha f}^*.
\qquad}
\tag{7}
\]
The sum is finite; a derivative or a negative-degree polynomial space is interpreted as zero.

Here is a coefficient proof. Write \(f=\sum_\gamma c_\gamma x^\gamma\). Applying the multivariable Leibniz rule to each term of \(\overline f(\partial)f(x)\) gives
\[
\partial^\beta x^\gamma
=\sum_{\alpha\le\beta,\gamma}
\frac{\beta!\gamma!}
{\alpha!(\beta-\alpha)!(\gamma-\alpha)!}
x^{\gamma-\alpha}\partial^{\beta-\alpha}.
\]
These are precisely the coefficients obtained by expanding the right side of (7). Every summand there is positive semidefinite. The terms with \(|\alpha|=n\) are constant operators and sum to
\[
\sum_{|\alpha|=n}\frac{|\partial^\alpha f|^2}{\alpha!}I
=\sum_{|\alpha|=n}\alpha!|c_\alpha|^2I
=\|f\|_F^2I.
\]
Consequently, in every homogeneous input degree and also for vector-valued inputs,
\[
\boxed{\qquad \|fu\|_F^2\ge\|f\|_F^2\|u\|_F^2.\qquad}
\tag{8}
\]

For an upper bound, if \(g\) and \(u\) have degrees \(d\) and \(t\), respectively, then
\[
\|gu\|_F^2\le\binom{d+t}{d}\|g\|_F^2\|u\|_F^2.
\tag{9}
\]
To prove this, identify a degree-\(d\) polynomial with a symmetric tensor whose squared tensor norm is \(\|g\|_F^2/d!\). Polynomial multiplication is symmetrization of the tensor product, and symmetrization is an orthogonal projection. Multiplying back by \((d+t)!\) gives (9).

If \(G\) is a matrix of homogeneous degree-\(d\) polynomials, Cauchy–Schwarz over its input components therefore yields
\[
\boxed{\qquad
\|M_G|_{R_t}\|^2
\le\binom{d+t}{d}\|G\|_{F,\mathrm{HS}}^2,
\qquad
\|G\|_{F,\mathrm{HS}}^2=\sum_{i,j}\|G_{ij}\|_F^2.
\qquad}
\tag{10}
\]

## Polynomial-loss equivalence

Suppose \(n=\dim\mathsf A_b>0\). If \(\mathsf A_b=0\), the corresponding kernel statement is already trivial. Generic injectivity of (1), vanishing of \(\mathcal K_b\), and eventual polynomial-loss coercivity of (2) are equivalent.

The quantitative implication is explicit. Assume (1) has full column rank over \(\operatorname{Frac}(R)\). Choose \(n\) rows with nonzero determinant \(f(x)\), let \(P\) be that constant row-selection matrix, and set
\[
G(x)=\operatorname{adj}(PT_b(x))P.
\]
Then \(f\) has degree \(n\), \(G\) has degree \(n-1\), and
\[
G T_b=fI_{\mathsf A_b}.
\tag{11}
\]
Applying (8) and then (10) to \(T_{b,a}u\), whose coefficient degree is \(a+1\), gives
\[
\boxed{
\|T_{b,a}u\|_F^2
\ge
\frac{\|f\|_F^2}{\|G\|_{F,\mathrm{HS}}^2}
\frac{\|u\|_F^2}{\binom{a+n}{n-1}}
\qquad(a\ge0).
}
\tag{12}
\]
Thus a nonzero maximal minor supplies a positive lower bound with loss of order \((a+1)^{-(n-1)}\). For the normalized Toeplitz operator in (6), the corresponding bound has the additional factor \((a+D)^{-1}\).

Conversely, suppose there are constants \(c>0\), \(L\ge0\), and \(a_0\) such that
\[
\|T_{b,a}u\|_F^2\ge c(a+1)^{-L}\|u\|_F^2
\qquad(a\ge a_0).
\tag{13}
\]
A nonzero homogeneous vector in \(\mathcal K_b\) could be multiplied by a power of any nonzero coefficient variable to give a nonzero kernel vector in every larger degree. This contradicts (13). Hence \(\mathcal K_b=0\), which is equivalent to full column rank over the fraction field. The same argument works if strict positive lower bounds are known only along an unbounded sequence of degrees.

The implication (12) is conditional on the actual maximal minor. It does not construct such a minor for \(T_b\). Polynomial loss can coexist with the small positive eigenvalues of [the mixed Fischer operator](mixed-fischer-schur-quasimode.md), but changing the type of estimate does not by itself supply the missing generic-rank input.

## Actual determinant comparison

The central even multiplication does provide a nonzero determinant before passage to \(\eta\)-homology. The following comparison keeps track of exactly what it controls.

Fix \(b\ge1\), and write \(S_{\eta,b-1}\) for the ordinary polynomial coefficient space of \(\eta\)-degree \(b-1\). Let
\[
L_H:E^{q+1}\longrightarrow E^{2q-4}
\]
be the universal central multiplication matrix. It is square of size
\[
e=\binom N{q+1}=\binom N{2q-4}.
\]
Its determinant \(g=\det L_H\) is a nonzero homogeneous polynomial of \(H\)-degree \(e\), by the Lefschetz specialization in the even-polarization note. Its adjugate has degree \(e-1\).

Use the \(H\)-degree of the primitive \(c\) as the grading index \(\ell\), and define
\[
\begin{aligned}
(\mathcal C_b)_\ell
&=R_\ell\otimes S_{\eta,b-1}\otimes E^{q-4},\\
(\mathcal F_b)_\ell
&=H\bigl(R_{\ell-1}\otimes S_{\eta,b-1}\otimes W\bigr).
\end{aligned}
\tag{14}
\]
In particular, \((\mathcal F_b)_0=0\). Define the actual quadratic Schur map by
\[
\Theta(c)=\eta\,\operatorname{adj}(L_H)(\eta c).
\tag{15}
\]
On a degree-\(\ell\) input its target is
\[
R_{\ell+e-1}\otimes S_{\eta,b+1}\otimes E^{2q+1}.
\tag{16}
\]
It vanishes on \(\mathcal F_b\): for \(c=Hv\), commutation of the even form with \(\eta\) and the adjugate identity give
\[
\Theta(Hv)=\eta\operatorname{adj}(L_H)H\eta v
=g\eta^2v=0.
\]
Thus the graded kernel
\[
\mathcal J_b
=\ker\left[
\mathcal C_b/\mathcal F_b
\xrightarrow{\ \Theta\ }
R(e-1)\otimes S_{\eta,b+1}\otimes E^{2q+1}
\right]
\tag{17}
\]
is well defined. No torsion-freeness of \(\mathcal C_b/\mathcal F_b\) is assumed.

Project an actual secondary pair to its primitive class:
\[
(c,d)\longmapsto[c]\in\mathcal C_b/\mathcal F_b,
\qquad
\eta d=0,\quad Hd=\eta c.
\tag{18}
\]
Let \(\mathcal I_b\) be its graded image. The exact degrees are
\[
\boxed{\qquad
(\mathcal I_b)_\ell\cong\mathcal Q_{\ell-1,b},
\qquad \mathcal I_b\cong\mathcal K_b(-1).
\qquad}
\tag{19}
\]
The component at \(\ell=0\) is zero. To prove injectivity of this projection, suppose \(c=Hv\). Then
\(H(d-\eta v)=0\). The nonzero determinant of \(L_H\) makes its polynomial action injective, so \(d=\eta v\). The pair is therefore exactly a forced pair. Conversely, changing a representative by a forced pair changes \(c\) by an element of \(\mathcal F_b\), so (18) is well defined.

For an actual pair, (18) and the adjugate identity give
\[
\Theta(c)=\eta\operatorname{adj}(L_H)H d=g\eta d=0,
\]
and hence \(\mathcal I_b\subseteq\mathcal J_b\).

For the reverse comparison, take \([c]\in(\mathcal J_b)_\ell\) and set
\[
c'=gc,\qquad d'=\operatorname{adj}(L_H)(\eta c).
\tag{20}
\]
Then
\[
Hd'=\eta c',\qquad \eta d'=\Theta(c)=0.
\]
These are the original secondary equations. Their degrees are
\[
\deg_H d'=\ell+e-1,\quad \deg_\eta d'=b,
\qquad
\deg_H c'=\ell+e,\quad \deg_\eta c'=b-1.
\tag{21}
\]
Thus (20) is a pair in \(\mathcal Q_{\ell+e-1,b}\), and its projection is \(g[c]\in(\mathcal I_b)_{\ell+e}\). Replacing \(c\) by \(c+Hv\) changes (20) by the forced pair \((Hgv,\eta gv)\), so this construction also respects the quotient.

We have proved the integral inclusions
\[
\boxed{\qquad
g\mathcal J_b\subseteq\mathcal I_b\subseteq\mathcal J_b.
\qquad}
\tag{22}
\]
All three terms retain the same \(H\), \(\eta\), and forced-boundary relation.

## Growth consequence and remaining rank

The quotient \(\mathcal J_b/\mathcal I_b\) is a finitely generated graded module annihilated by the nonzero polynomial \(g\). Its support therefore has dimension at most \(D-1\), and
\[
\dim(\mathcal J_b/\mathcal I_b)_\ell=O(\ell^{D-2}).
\tag{23}
\]
Using (19), this gives
\[
\dim(\mathcal J_b)_{a+1}
=\dim\mathcal Q_{a,b}+O(a^{D-2}).
\tag{24}
\]
After passage to \(\operatorname{Frac}(R)\), (22) becomes equality. Consequently
\[
\operatorname{rank}_R\mathcal J_b
=\operatorname{rank}_R\mathcal I_b
=\operatorname{rank}_R\mathcal K_b.
\tag{25}
\]

The central determinant thus bounds the comparison error with the actual quadratic Schur kernel. It does not bound that kernel's leading rank.

## A larger characteristic locus

The pointwise pencil does have forced rank drop on an explicit locus closer to the Lefschetz locus than the decomposable forms in [the earlier compressed obstruction](mixed-fischer-schur-quasimode.md#actual-primary-quotient). This is still a special-fiber statement, not a nonzero polynomial kernel.

Let \(\omega\in\Lambda^2W\) have corank two, and set
\[
H_0=\omega^{k/2},\qquad
B_0=\binom N{q+1},\quad C_0=\binom N{q-4},\quad
d_\eta=\binom Nq,\quad s_b=\binom{d_\eta+b-1}{b}.
\tag{26}
\]
The central multiplication by \(H_0\) has nullity
\[
\boxed{\qquad
\kappa_0=\dim\ker(H_0:E^{q+1}\to E^{2q-4})
=\frac{q-5}{3q-3}B_0.
\qquad}
\tag{27}
\]
Moreover,
\[
H_0:W\to E^{q-4}\text{ is injective},
\qquad
H_0:E^{2q+1}\to E^{N-1}\text{ is surjective}.
\tag{28}
\]

For (27), split \(W=W_0\oplus Z\), where \(\dim Z=2\) and \(\omega\) is nondegenerate on \(W_0\). Decompose source and target by their \(Z\)-degree \(j=0,1,2\). The ordinary Lefschetz theorem on \(W_0\) says that the central map is surjective for \(j=0\), an isomorphism for \(j=1\), and injective for \(j=2\). Only the first component contributes a kernel, of dimension
\[
\binom{N-2}{q+1}-\binom{N-2}{q-1}
=\frac{q-5}{N}\binom N{q+1}.
\]
The same decomposition proves (28): the source degree is in the injective Lefschetz range for the first map, and each nonzero target component is in the surjective range for the second.

Let \(L_0=\ker(H_0:E^{q+1}\to E^{2q-4})\). Since \(H_0\) is even, universal multiplication by \(\eta\) sends
\[
S_{\eta,b}\otimes L_0
\longrightarrow
S_{\eta,b+1}\otimes
\ker(H_0:E^{2q+1}\to E^{N-1}).
\]
The target exterior kernel has dimension \(C_0-N\) by (28). Consequently the space of literal \(\eta\)-cycles killed by \(H_0\) has dimension at least
\[
\kappa_0s_b-(C_0-N)s_{b+1}.
\tag{29}
\]
Every such cycle gives a distinct primary cohomology class. Indeed, if \(d=\eta v\) and \(H_0d=0\), then \(\eta(H_0v)=0\). The established universal injection of \(\eta\) on exterior degree \(q-4\) gives \(H_0v=0\), and (28) then gives \(v=0\). Thus (29) is an actual cohomological lower bound:
\[
\boxed{\qquad
\dim\ker T_b(H_0)
\ge \kappa_0s_b-(C_0-N)s_{b+1}.
\qquad}
\tag{30}
\]

The denominator in the following threshold is positive uniformly:
\[
\kappa_0-C_0+N>0.
\tag{31}
\]
To see this, \((q-5)/(3q-3)\ge1/9\) for \(q\ge7\), whereas
\[
\frac{B_0}{C_0}
=\frac{(2q+1)(2q)(2q-1)(2q-2)(2q-3)}
{(q-3)(q-2)(q-1)q(q+1)}>32.
\]
Pair the outer factors, whose ratio exceeds \(4\); pair the next two, whose ratio is \(4(q-1)/(q-2)>4\); the remaining ratio \((2q-1)/(q-1)\) exceeds \(2\). This proves the displayed strict inequality and then (31).

Using \(s_{b+1}/s_b=1+(d_\eta-1)/(b+1)\), formula (30) is strictly positive whenever
\[
\boxed{\qquad
b+1>
\frac{(C_0-N)(d_\eta-1)}{\kappa_0-C_0+N}.
\qquad}
\tag{32}
\]
Hence for each fixed \(b\) in this range, the characteristic locus of the actual compressed pencil contains all powers \(\omega^{(q-5)/2}\) with \(\operatorname{corank}\omega=2\). The argument uses only ordinary Lefschetz decomposition and dimensions of universal coefficient spaces, not a finite exterior-rank calculation. It does not assert rank drop at a general even form.

## Remaining question

The exact Toeplitz identity leaves no independent positive correction that would remove a generic kernel. Polynomial-loss coercivity is available as soon as the actual pencil has a nonzero maximal minor, and the integral comparison (22) preserves its leading kernel rank. The special-fiber lower bound (30) locates genuine symbol degeneracy but does not make that degeneracy generic.

An estimate \(\dim\mathcal Q_{a,b}=O(a^{D-2})\), or the equivalent maximal minor in (12), still requires additional information about the actual compressed pencil. None of the results above supplies that missing generic-rank input or resolves secondary closure.
