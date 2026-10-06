# Uniform analysis of the invariant four-form family

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: symbolic results submitted for independent review. The construction and its large determinant certificate belong to [the separate nonic seed source](casimir-strong-nonic-seed.md); neither the certificate nor its matrix was recomputed here.

## Outcome

The two terms of the corrected four-form have a uniform representation-theoretic meaning. The original Casimir term is the wedge image of the invariant quadratic tensor in the **lowest** pair-spin summand \(\operatorname{Sym}^2\subset\Lambda^2V^*\). The projected correction is the corresponding tensor from the **highest** pair-spin summand \(\operatorname{Sym}^{2n-2}\subset\Lambda^2V^*\). Here \(V=\operatorname{Sym}^n\mathbb C^2\), \(n=N-1\) is even, and pair-spin refers to this irreducible decomposition of the exterior square.

This interpretation gives closed coefficients for both terms, including a three-pairing formula for the correction with no recursive projector. The full invariant four-form space has dimension \(\lfloor n/6\rfloor\), and the quadratic tensors from all pair-spin summands span it.

At the adjacent size \(N=3p+1\), the dual of \(\Psi^{p/2}\) is not generally the adjacent Laughlin form: they already differ at \((N,p)=(13,4)\). They agree up to scale at \((7,2)\), where the relevant invariant space is one-dimensional.

The exceptions at \((15,4)\) and the observed uncorrected defect at \((21,6)\) have different current proof status. The former is a reviewed obstruction to **every** invariant coefficient in this principal \(\mathrm{SL}_2\) representation. At dimension twenty-one the added highest pair-spin term is independent of the Casimir term, and the separately certified value of their pencil proves generic success along that pencil. The existing modular rank defect of the uncorrected member alone is not a characteristic-zero upper-rank certificate. No uniform formula for its proposed lower-channel radical is proved here.

## Convention and Casimir coefficient

Let \(n\ge4\) be even. Use

\[
v_i=x^{n-i}y^i,\qquad
hv_i=(n-2i)v_i,\quad ev_i=i v_{i-1},\quad fv_i=(n-i)v_{i+1},
\]

and let \(\epsilon_i\) denote the dual basis. Put

\[
g_i=\frac{(-1)^i}{\binom ni},\qquad
g(v_i,v_j)=g_i\delta_{i+j,n},\qquad
\Omega_a(u,v)=g(au,v).
\]

For \(a<b\), the ordered two-form coefficients are

\[
\begin{aligned}
H_{ab}&=(n-2a)g_a\,\delta_{a+b,n},\\
E_{ab}&=-(n-a+1)g_a\,\delta_{a+b,n+1},\\
F_{ab}&=-(a+1)g_a\,\delta_{a+b,n-1}.
\end{aligned}
\tag{1}
\]

For example, \(\Omega_e(v_a,v_b)=a g_{a-1}\delta_{a+b,n+1}\), and \(a g_{a-1}=-(n-a+1)g_a\), proving the middle formula. The other two follow in the same way.

Define

\[
\Psi_n=\Omega_h^2+4\Omega_e\Omega_f.
\]

For a sorted quartet \(I=(a,b,c,d)\), sum over the three pairings

\[
\mathcal P(I)=\{(ab,cd,+1),(ac,bd,-1),(ad,bc,+1)\}.
\]

Then its coefficient is exactly

\[
(\Psi_n)_I
=\sum_{(ij,kl,\sigma)\in\mathcal P(I)}
\sigma\bigl[2H_{ij}H_{kl}+4(E_{ij}F_{kl}+F_{ij}E_{kl})\bigr].
\tag{2}
\]

In particular, it vanishes unless \(a+b+c+d=2n\). A potentially nonzero coefficient requires a pairing with pair sums \((n,n)\) or \((n-1,n+1)\). Formula (2) is simply the signed exterior-product expansion, with its factor two for the square of an even-degree form.

The normalization in [the spectrum source](casimir-spectrum-obstruction.md) is \(\Phi_n=\Psi_n/2\); its eigenvalue formulas must be scaled accordingly when applied to \(\Psi_n\).

## Casimir power as invariant projection

Let \(\mathcal R\) denote the projection onto the invariant summand of any finite-dimensional \(\mathfrak{sl}_2\)-module. The equivariant map \(a\mapsto\Omega_a\) from the adjoint representation extends, since two-forms commute under exterior multiplication, to an algebra homomorphism

\[
\operatorname{Sym}(\mathfrak{sl}_2)\longrightarrow\Lambda^{\mathrm{even}}V^*.
\]

Consequently, for every \(k\ge0\),

\[
\boxed{\Psi_n^k=(2k+1)\,\mathcal R(\Omega_h^{2k}).}
\tag{3}
\]

Here is an algebraic normalization check. Regard \(h,e,f\) as commuting variables. The invariant line in \(\operatorname{Sym}^{2k}(\mathfrak{sl}_2)\) is spanned by \(C^k\), where \(C=h^2+4ef\). Its uniqueness follows directly from the difference of weight-zero and weight-two multiplicities, which is one. The invariant differential operator

\[
\Delta=\partial_h^2+\partial_e\partial_f
\]

satisfies

\[
\Delta(C^j)=2j(2j+1)C^{j-1},\qquad
\Delta^k(C^k)=(2k+1)!,\qquad
\Delta^k(h^{2k})=(2k)!.
\]

As an invariant functional on degree \(2k\), \(\Delta^k\) annihilates every nontrivial irreducible summand. Therefore \(\mathcal R(h^{2k})=C^k/(2k+1)\), which proves (3) after applying the exterior algebra homomorphism. This is an invariant-projection identity, not a positivity assertion for the middle pairing.

## Highest pair-spin correction

Put

\[
\eta_n=\epsilon_0\epsilon_1\epsilon_{n-1}\epsilon_n,
\qquad
T_n=\mathcal R(\eta_n).
\]

On a weight-zero vector, \(\mathcal R\) is the projector used in the seed construction,

\[
\Pi_0=\sum_{j\ge0}\frac{(-1)^j}{j!(j+1)!}f^je^j.
\]

The sum terminates, and the [separate projector proof](uniform-seed-projector-review.md) establishes its characteristic-zero meaning. Thus the constructed corrected four-form is exactly \(\Theta_n=\Psi_n+T_n\).

Set \(L=2n-2\), and consider the highest-weight vector

\[
w_0=\epsilon_{n-1}\epsilon_n\in\Lambda^2V^*.
\]

It generates the top irreducible summand \(W_L\simeq\operatorname{Sym}^L\). Normalize its standard basis by

\[
w_j=\frac{f^jw_0}{L(L-1)\cdots(L-j+1)},\qquad0\le j\le L.
\]

Then \(ew_j=jw_{j-1}\), \(fw_j=(L-j)w_{j+1}\). The dual action on \(V^*\) gives the explicit formula

\[
w_j=\frac{(-1)^j}{\binom Lj}
\sum_{\substack{0\le a<b\le n\\a+b=2n-1-j}}
(b-a)\epsilon_a\epsilon_b.
\tag{4}
\]

Indeed, in \(\exp(tf)(\epsilon_{n-1}\epsilon_n)\), the coefficient of \(\epsilon_a\epsilon_b\) is

\[
(-t)^{2n-1-a-b}\bigl((n-a)-(n-b)\bigr)
=(-t)^{2n-1-a-b}(b-a).
\]

This proves (4) and, at \(j=L\), gives \(w_L=\epsilon_0\epsilon_1\).

The invariant symmetric form on \(W_L\), normalized by \(\langle w_0,w_L\rangle=1\), has coefficients \(\langle w_j,w_{L-j}\rangle=(-1)^j/\binom Lj\). Its inverse tensor is

\[
\mathcal C_L=\sum_{j=0}^L(-1)^j\binom Lj\,w_j\otimes w_{L-j}.
\]

The invariant projection of \(w_L\otimes w_0\) is \(\mathcal C_L/(L+1)\): contraction with the invariant form gives one on the input and \(L+1\) on \(\mathcal C_L\). Since exterior multiplication of two-forms is equivariant, this yields the exact identity

\[
\boxed{T_n=\frac1{2n-1}
\sum_{j=0}^{2n-2}(-1)^j\binom{2n-2}{j}\,w_jw_{2n-2-j}.}
\tag{5}
\]

Thus the correction is the wedge image of the invariant quadratic tensor in the top pair-spin summand, with a fixed normalization. It is not an arbitrary four-form chosen after a determinant computation.

## Closed correction coefficient

For \(a<b<c<d\), formula (5) vanishes unless \(a+b+c+d=2n\). In the weight-zero case it gives

\[
\boxed{\begin{aligned}
(T_n)_{abcd}=\frac2{2n-1}\biggl[
&\frac{(-1)^{a+b+1}(b-a)(d-c)}{\binom{2n-2}{a+b-1}}\\
&-\frac{(-1)^{a+c+1}(c-a)(d-b)}{\binom{2n-2}{a+c-1}}\\
&+\frac{(-1)^{a+d+1}(d-a)(c-b)}{\binom{2n-2}{a+d-1}}
\biggr].
\end{aligned}}
\tag{6}
\]

All denominators are defined: the sum of two distinct indices lies between one and \(2n-1\). To obtain (6), insert (4) into (5), use binomial symmetry, and collect the three pairings. Each unordered pairing occurs twice because its two degree-two factors commute; this accounts for the factor two, including the central value \(j=n-1\).

Unlike (2), this formula need not have an antidiagonal or neighboring-antidiagonal pairing. For example,

\[
(\Psi_{20})_{0,5,17,18}=0,
\qquad
(T_{20})_{0,5,17,18}=\frac{184369}{53089541505}\ne0.
\tag{7}
\]

This proves that the corrected nonic pencil actually moves in a new invariant four-form direction. Similarly, at \(n=12,14\), the coefficients of \(T_n\) on \((0,5,n-3,n-2)\) are respectively \(1/24871\) and \(20/869193\), while the corresponding Casimir coefficient is zero.

## Complete invariant four-form family

The exterior-square decomposition is multiplicity-free:

\[
\Lambda^2V_n^*\simeq
\bigoplus_{r=0}^{n/2-1}V_{2n-2-4r}.
\tag{8}
\]

Every displayed highest weight is even, so each summand has a symmetric invariant form and contributes one invariant quadratic tensor to \(\operatorname{Sym}^2(\Lambda^2V_n^*)\). There are no mixed invariant tensors between distinct summands. Exterior multiplication

\[
\operatorname{Sym}^2(\Lambda^2V_n^*)\longrightarrow\Lambda^4V_n^*
\]

is surjective, since every exterior basis four-form is a product of two basis two-forms. Complete reducibility makes its restriction to invariant subspaces surjective as well. Hence the wedge images of the quadratic tensors from all summands of (8) span the entire invariant four-form space. The original \(\Psi_n\) uses the last, adjoint summand; (5) uses the first.

The exact dimension is

\[
\boxed{\dim(\Lambda^4V_n^*)^{\mathrm{SL}_2}=\left\lfloor\frac n6\right\rfloor.}
\tag{9}
\]

Here is a character proof, including the count. For \(n\ge4\), the Gaussian-binomial character identities give

\[
\Lambda^4V_n\simeq\operatorname{Sym}^4V_{n-3}
\simeq\operatorname{Sym}^{n-3}V_4
\]

as \(\mathrm{SL}_2\)-modules. The first equality follows by subtracting the staircase \((0,1,2,3)\) from an increasing four-index set; the highest weights on both sides are \(4(n-3)\). The second follows from symmetry of the same Gaussian binomial. These are character equalities in a semisimple category; no preferred isomorphism is needed.

The generating function for the invariant multiplicities of \(\operatorname{Sym}^mV_4\) is the weight-zero minus weight-two count

\[
\begin{aligned}
\sum_{m\ge0}\dim(\operatorname{Sym}^mV_4)^{\mathrm{SL}_2}t^m
&=\operatorname{CT}_z\frac{1-z}{(1-tz^2)(1-tz)(1-t)(1-tz^{-1})(1-tz^{-2})}\\
&=\frac1{(1-t^2)(1-t^3)}.
\end{aligned}
\tag{10}
\]

For an explicit rational evaluation of the constant term, the residue integrand is

\[
\frac{(1-z)z^2}{(1-t)(1-tz)(1-tz^2)(z-t)(z^2-t)}.
\]

The residue at \(z=t\) is \(-t/[(1-t)(1-t^2)(1-t^3)]\); the sum at \(z=\pm\sqrt t\) is \(1/[(1-t)(1-t^2)(1-t^3)]\). Their sum proves (10), formally or for sufficiently small complex \(t\).

It follows that the required dimension counts solutions \(2a+3b=n-3\). Since \(n\) is even, write \(b=2c+1\), leaving \(a+3c=(n-6)/2\). The count is \(\lfloor n/6\rfloor\); for \(n=4\) both sides are zero. This proves (9).

For \(p=2k\), both the adjacent dimension \(N=3p+1=6k+1\) and the next odd dimension \(N=3p+3=6k+3\) therefore have a \(k\)-dimensional invariant four-form space. At \(N=15\), the independent top and bottom tensors span all two dimensions. At \(N=21\), they span a two-dimensional subspace of a three-dimensional space. A general invariant correction can be organized through these pair-spin tensors without projecting arbitrary four-monomials separately.

## Adjacent Laughlin comparison

Let \(p=2k\), \(n=3p=6k\), and \(N=n+1\). Define \(C_{\mathrm{Cas}}\in\Lambda^{p+1}V_n\) by the volume duality

\[
\operatorname{vol}(C_{\mathrm{Cas}}\wedge x)=\Psi_n^k(x),
\qquad x\in\Lambda^{2p}V_n.
\]

The adjacent Laughlin vector \(D\) has alternant \(\Delta_{p+1}^3=\prod_{i<j}(z_j-z_i)^3\) in the same unscaled monomial basis. Both vectors are \(\mathrm{SL}_2\)-invariant, but that does not make them equal when the invariant multiplicity exceeds one.

At \(p=2,n=6\), the invariant subspace in \(\Lambda^3V_6\) is one-dimensional. One way to see this is that the invariant trilinear tensor on \(V_n\) is unique, and transposition acts by \((-1)^{n/2}\), from the Clebsch–Gordan decomposition of \(V_n\otimes V_n\). It is alternating exactly when \(n\equiv2\pmod4\). The coefficient at \((0,3,6)\) is \(4/15\) for \(C_{\mathrm{Cas}}\) and one for \(D\), so

\[
C_{\mathrm{Cas}}=\frac4{15}D\qquad(p=2,n=6).
\]

At \(p=4,n=12\), two explicit coefficients disprove proportionality. Using the common denominator \(D_0=1617165\), they are

| Increasing index | \(C_{\mathrm{Cas}}\) coefficient | \(\Delta_5^3\) coefficient |
| --- | ---: | ---: |
| \((0,3,6,9,12)\) | \(92/D_0\) | \(1\) |
| \((0,3,7,8,12)\) | \(-36/D_0\) | \(-3\) |

The first ratio is \(92/D_0\), while the second is \(12/D_0\). These are exact rational coefficient evaluations from (1)–(2) and two wedge multiplications; the Laughlin values follow by expanding the ten factors \((z_j-z_i)^3\) and extracting the indicated monomials. The [small standalone coefficient script](casimir-uniform-coefficient-check.py) retains these operations and their [output](casimir-uniform-coefficient-check.json). No matrix or rank computation is involved. This is a counterexample to a uniform identification with the adjacent Laughlin witness, not to nonsingularity of either construction.

## Defect and repair scope

The [reviewed dimension-fifteen obstruction](septic-sl2-invariant-obstruction.md), with its [independent review](septic-sl2-invariant-review.md), proves

\[
\dim(\Lambda^3V_{14})^{\mathrm{SL}_2}=1,
\qquad
\dim(\Lambda^5V_{14})^{\mathrm{SL}_2}=0.
\]

Thus every invariant septic \(C\) annihilates the same invariant cubic \(D\): its product lies in \((\Lambda^{10}V_{14})^{\mathrm{SL}_2}=0\). The submodule \(D\wedge V_{14}\simeq V_{14}\) is consequently in its degree-four kernel. Every invariant eight-form, including every square of an invariant four-form, has this forced defect under volume duality. Changing between the two four-form directions at \(N=15\) cannot repair it. This is a characteristic-zero representation obstruction, not an inference from sampled corrections.

The invariant cubic is absent for \(V_{20}\), consistently with the criterion \(n\equiv2\pmod4\) above. This removes that particular obstruction; absence alone does not prove invertibility. At dimension twenty-one, consider the exact rational pencil

\[
F_\lambda=(\Psi_{20}+\lambda T_{20})^3.
\]

Its two four-form directions are independent by (7). The separate nonic seed certificate proves that the weight-zero determinant at \(\lambda=1\) is nonzero modulo \(65521\), and hence in characteristic zero. Therefore the determinant polynomial is not identically zero, and all but finitely many \(\lambda\in\mathbb C\) give a nondegenerate full middle pairing. The weight-zero matrix has size \(1636\) and entries of degree at most three in \(\lambda\), so its determinant has degree at most \(4908\). This gives a genuine generic-success statement on this fixed, explicitly described pencil, using the accepted certificate rather than repeating it.

The uncorrected \(\lambda=0\) corank and proposed \(V_{20}\) radical were recorded over \(\mathbb F_{65521}\). Those data by themselves do not establish a characteristic-zero upper rank. An exact lower-channel identity would be needed to describe that radical over \(\mathbb Q\) or \(\mathbb C\). No such identity is supplied here.

There is likewise no uniform degeneracy theorem at \(N=3p+3\): even the uncorrected \((N,p)=(9,2)\) is nonsingular by [the exact degree-two spectrum](casimir-spectrum-obstruction.md). Conversely, that same spectrum has an infinite Pell family of failures at other odd dimensions, so the uncorrected Casimir form cannot be a universal degree-two seed. Neither the top-channel correction nor the full invariant four-form family has been proved uniformly successful in the remaining admissible parameter range.

## Verification boundary

The new three-pairing formula was compared over \(\mathbb Q\) with the finite projector formula at \(n=6,12\), matching all coefficients. The same small script supplies the exact adjacent Laughlin comparison. It constructs no multiplication matrix and computes no determinant or rank. The uniform claims above have algebraic proofs; these finite checks verify signs and normalizations rather than replace those proofs. The large nonic certificate, the spectrum calculation, and the dimension-fifteen obstruction retain their separate source and review boundaries.
