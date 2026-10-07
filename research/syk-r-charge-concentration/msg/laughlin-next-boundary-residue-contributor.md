# Laughlin next-boundary residue

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy`. The five-point cluster route was proposed by `/root`, and `/root/linear_u_koszul_construction` independently checked the occupancy, angular injection, and residue scope. Status: complete analytic derivation, awaiting complete contributor read and separate whole-source review. No parameter scan, rank experiment, certificate replay, aggregate edit, or commit was used. The Markdown style skill is applied.

Let \(q\ge3\) be odd, let \(m\ge9\) be odd and nontriangular, and put
\[
d=m(q-1),\qquad V=\operatorname{Sym}^d\mathbb C^2,
\qquad C=\Delta_q^m\in\Lambda^qV.
\tag{1}
\]
Here nontriangular means \(2m\ne c(c+1)\) for every integer \(c\ge0\). Use increasing Slater alternants and \(\Delta_n(z)=\prod_{i<j}(z_j-z_i)\). For \(\alpha\in\Lambda^{q+1}V\), write
\[
F_\alpha(U,t)=\frac{j_t\alpha(U)}{C(U,t)},\qquad
j_t\alpha(U)=\lim_{\eta\to0}
\frac{\alpha(U,t+\eta,t-\eta)}{-2\eta},
\qquad |U|=q-1.
\tag{2}
\]

**Conditional theorem.** Suppose \(C\wedge\alpha=0\), and suppose the source \(\alpha\) has total order at least \(m\) at every generic triple collision. Then there is one polynomial \(v\in\mathbb C[t]_{\le d}\) such that, for every uncontracted source coordinate \(u_i\),
\[
\boxed{\quad
\operatorname*{Res}_{t=u_i}F_\alpha(U,t)=-m\,v(u_i).
\quad}
\tag{3}
\]
The residue is independent of the other variables in \(U\). The same polynomial \(v\) works for every \(i\), and it is unique.

**Unconditional case.** The triple-order hypothesis holds for every actual cycle at \(m=9\), by the simple-pole theorem and the degree of \(\Delta_3^3\). Thus (3) holds unconditionally at \(m=9\), for every odd \(q\ge3\).

Consequently, in this conditional range, or unconditionally at \(m=9\), the cycle \(\alpha-C\wedge v\) has no distinguished-point poles in its normalized first jet. This does not remove poles on diagonals within \(U\), prove that the remaining jet vanishes, or establish next-boundary exactness.

## Dependency and a pole-removal lemma

We use the matching operators
\[
I_S(g)=\sum_M g^{|M|}
\prod_{\{i,j\}\in M}(w_i-w_j)^{-2}
\prod_{i\in S\setminus\bigcup M}\partial_i,
\qquad I_\varnothing=1,
\tag{4}
\]
with every derivative acting on the input, and put \(g=2m\). The [higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md) proves that \(I_{2a}(g)\) is injective on the full rational field, over any characteristic-zero constant field, when \(g\ne c(c+1)\) for \(c\ge0\).

The accepted [uniform first-boundary source](laughlin-uniform-first-boundary-exactness.md) proves that, in an odd number \(k\) of variables, the common kernel of \(I_k(g)\) and all its first transverse operators \(J_i\) on
\[
\mathscr R_k=\mathbb C[w_1,\ldots,w_k,\Delta_k^{-1}]^{S_k}
\]
consists of constants when \(g\notin\{0,10\}\cup\{c(c+1):c\ge1\}\). Its operators are
\[
J_iR=(-1)^k\Delta_k^{-2m}
[\epsilon_i^3\prod_{j\ne i}\epsilon_j]
\Delta_k(W+\epsilon)^m\Delta_k(W-\epsilon)^mR(W-\epsilon).
\tag{5}
\]
The range (1) satisfies these parameter exclusions. We will remove the additional poles before applying this theorem; no extension of its rational domain is assumed.

**Pole-removal lemma.** Let \(|W|\) be odd, and suppose \(I_W(g)R=0\). At a divisor \(w_i=s\), with the other coordinates generic and \(s\) held constant, \(R\) cannot have a pole if even rational-field injectivity holds at \(g\).

Indeed, a negative valuation would give
\[
R=(w_i-s)^r h+O((w_i-s)^{r+1}),\qquad r<0,
\]
and the matching coefficients are regular at this divisor. Only the terms leaving \(i\) unmatched reach order \(r-1\), with coefficient
\[
r I_{W\setminus i}(g)h.
\tag{6}
\]
The remaining operator has an even number of variables. Its rational injectivity, over the constant field containing \(s\), contradicts \(h\ne0\). The lemma applies coefficientwise to a finite polynomial in auxiliary parameters as well.

The [simple-pole contributor source](laughlin-next-boundary-simple-pole-contributor.md), frozen at SHA-256 `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`, proves
\[
\prod_{u\in U}(t-u)^{m-1}\mid j_t\alpha(U)
\tag{7}
\]
for every actual cycle in (1). Its complete author, supervisor, and contributor reads passed. This source uses (7) to identify the residues as the only distinguished-point principal parts, and to justify the unconditional \(m=9\) case. The five-point extraction under the stated triple-order hypothesis is proved separately below.

## Angular wedge injection

Let
\[
\Omega_m(a,b)=(b-a)^m\in\Lambda^2\mathbb C[z]_{\le m}.
\tag{8}
\]
This is a nondegenerate alternating two-form in the exterior sense: in the monomial basis it pairs degree \(i\) with degree \(m-i\), with nonzero coefficient \((-1)^i\binom mi\), for \(0\le i\le(m-1)/2\). Thus its support has dimension \(m+1=2h\), where \(h=(m+1)/2\ge5\).

Exterior multiplication by \(\Omega_m\) is injective on \(\Lambda^3\), including any additional polynomial directions beyond degree \(m\). Here is an elementary verification. Choose a basis of its support in which \(\Omega_m=\sum_{a=1}^h e_a\wedge f_a\), and let \(L\) be its wedge operator. With the corresponding basis orthonormal, its adjoint \(\Lambda\) satisfies
\[
[\Lambda,L]|_{\Lambda^j\operatorname{supp}\Omega_m}=(h-j)\,\mathrm{id}.
\]
This follows by checking the four occupation states of each pair \(e_a,f_a\). If \(j<h\) and \(L\gamma=0\), taking the inner product with \(\gamma\) gives
\[
0=\|\Lambda\gamma\|^2+(h-j)\|\gamma\|^2,
\]
so \(\gamma=0\). After splitting off spectator directions, each component of a three-form has support degree at most three, still less than \(h\). Therefore
\[
\Omega_m\wedge-:\Lambda^3\mathbb C[z]\longrightarrow\Lambda^5\mathbb C[z]
\quad\text{is injective}.
\tag{9}
\]
Every polynomial under consideration lies in a finite-dimensional subspace, so no completion is involved.

## Five-point cluster

Put \(k=q-2\), which is odd, and write \(W=(w_1,\ldots,w_k)\). Under the triple-order hypothesis, let
\[
\alpha(W,s+\eta_1,s+\eta_2,s+\eta_3)
=\beta_m(W,s;\eta_1,\eta_2,\eta_3)
+O(\eta^{m+1}),
\tag{10}
\]
where \(\beta_m\) is homogeneous of total degree \(m\) in its last three variables and is alternating in them. The notation \(O(\eta^{m+1})\) means total displacement degree at least \(m+1\). Define
\[
f(W,s)=\Delta_W^m\prod_{w\in W}(s-w)^{2m},\qquad
R_m(W,s;\eta)=\beta_m(W,s;\eta)/f(W,s).
\tag{11}
\]
It is symmetric in \(W\), with possible poles only at diagonals within \(W\) and at \(s=w_i\).

Specialize the actual \(2q+1\)-variable output to
\[
(w_1+\epsilon_1,w_1-\epsilon_1,\ldots,
w_k+\epsilon_k,w_k-\epsilon_k,
s+\eta_1,\ldots,s+\eta_5).
\tag{12}
\]
Extract homogeneous total degree \(2m\) in the five \(\eta\)'s, together with degree one in every \(\epsilon_i\), or degree three in one \(\epsilon_i\) and one in the others.

No ordinary pair can lie wholly in \(C\), because its factor \(\epsilon_i^m\) exceeds each requested exponent. If \(\ell\) ordinary pairs are omitted from \(C\), then the \(C\)-block must contain \(2+\ell\) points from the five-point cluster. For \(\ell=1\), its internal Vandermonde contributes degree \(3m\), and the two remaining source cluster points contribute at least one more degree. This exceeds \(2m\). For \(\ell=2,3\), the \(C\)-factor alone contributes at least \(6m\) or \(10m\). No larger \(\ell\) is possible. Therefore every ordinary pair splits, \(C\) takes exactly two cluster points, and \(\alpha\) takes the other three.

At homogeneous degree \(2m\), only the leading degree-\(m\) source term in (10) can occur. Every displacement derivative of a cross-cluster \(C\)-factor raises the degree. Before ordinary-pair extraction, the surviving angular shuffle is thus
\[
f(W+\epsilon,s)f(W-\epsilon,s)
\bigl(\Omega_m\wedge R_m(W-\epsilon,s)\bigr).
\tag{13}
\]
The wedge in (13) is the literal signed shuffle on the five angular variables.

Let \(\sigma_q=(-1)^{q(q-1)/2}\). The increasing-Slater sign of the ordinary pair choices, relative to the two-plus-three angular shuffle, is \(-\sigma_q\prod_i s_i\), with \(s_i=\pm1\). Since \(k=q-2\) is odd, the unmatched Taylor derivatives in the leading coefficient contribute a further minus sign. Thus the actual leading coefficient is
\[
2^k\sigma_q f(W,s)^2\,
\Omega_m\wedge I_W(2m)R_m.
\tag{14}
\]
For the transverse coefficient, the factors involving the cluster center are
\[
\prod_i\left(1-\frac{\epsilon_i^2}{(s-w_i)^2}\right)^{2m}.
\]
The remaining factor is the usual product of two \(\Delta_W^m\)'s. Consequently the actual first transverse coefficient has the same nonzero factor \(2^k\sigma_qf^2\) and angular wedge, with input
\[
\left(J_i-\frac{2m}{(s-w_i)^2}I_W\right)R_m.
\tag{15}
\]
All coefficient extractions here concern the actual exterior shuffle; no target Vandermonde has been divided out.

Because the output vanishes and (9) is injective, (14)--(15) give
\[
I_WR_m=0,\qquad J_iR_m=0\quad(i\in W).
\tag{16}
\]
Apply the pole-removal lemma to every divisor \(w_i=s\). The coefficients of \(R_m\) then have only diagonals within \(W\) as possible poles. They are polynomial in \(s\) and in the angular variables, with denominators powers of \(\Delta_W\). Apply the accepted odd common-kernel theorem coefficientwise in those polynomial parameters. It follows that
\[
R_m(W,s;\eta)=\rho_m(s;\eta),
\tag{17}
\]
independent of \(W\).

For completeness, polynomial dependence on \(s\) also follows directly from (11) and (17): a nonconstant denominator depending only on \(s\) could not divide \(f(W,s)\), viewed as a polynomial in all independent variables \(W,s\). Hence every angular coefficient of \(\rho_m\) is a polynomial in \(s\).

## Common residue and physical degree

Define the polynomial
\[
\lambda(s)=\lim_{\varepsilon\to0}
\frac{\rho_m(s;0,1+\varepsilon,1-\varepsilon)}{-2\varepsilon}.
\tag{18}
\]
The numerator is alternating in its last three variables, so the limit is polynomial. Homogeneity makes the first normal jet of (10), with the uncontracted triple coordinate at \(z=s\) and the contracted center at \(t=s+\tau\), proportional to \(\tau^{m-1}\lambda(s)\).

The two orientation signs cancel. Moving \(z\) past \(W\), whose length is odd, gives
\(j_t\alpha(z,W)=-j_t\alpha(W,z)\).
Also
\[
C(z,W,t)=(t-z)^m Q(z,t),\qquad Q(s,s)=-f(W,s).
\]
Using (10)--(11), one obtains
\[
j_{s+\tau}\alpha(s,W)
=-f(W,s)\tau^{m-1}\lambda(s)+O(\tau^m),
\qquad
F_\alpha(s,W;s+\tau)=\frac{\lambda(s)}{\tau}+O(1).
\tag{19}
\]
Thus the residue is \(\lambda(s)\), independent of \(W\). Symmetry of the normalized jet in its uncontracted variables gives the same \(\lambda\) for every position. The simple-pole dependency (7) ensures these are the complete distinguished-point principal parts.

The physical bound is \(\deg\lambda\le d\). An explicit inversion check avoids an unproved degree estimate on the raw Taylor coefficients. Define
\[
(\iota\alpha)(z_1,\ldots,z_{q+1})
=\prod_i z_i^d\,\alpha(z_1^{-1},\ldots,z_{q+1}^{-1}).
\]
This remains a polynomial in the physical rectangle. Moreover, \(\iota C=\sigma_q C\), so \(\iota\alpha\) is a cycle. The full triple-order hypothesis is preserved at generic nonzero centers by the invertible change of local coordinates. Direct first-jet transformation gives
\[
j_t(\iota\alpha)(U)
=-t^{2d-2}\prod_{u\in U}u^d\,
j_{1/t}\alpha(U^{-1}),
\qquad
F_{\iota\alpha}(U,t)
=-\sigma_q t^{d-2}F_\alpha(U^{-1},t^{-1}).
\tag{20}
\]
Taking a residue at \(t=u_i\) yields
\[
\lambda_{\iota\alpha}(s)=\sigma_q s^d\lambda_\alpha(s^{-1}).
\tag{21}
\]
Both residue functions are polynomials by (17)--(18). Therefore \(\deg\lambda_\alpha\le d\). Set \(v=-\lambda/m\); this is the unique physical polynomial satisfying (3).

For the incoming vector \(C\wedge v\), the normalized jet is
\[
F_{C\wedge v}(U,t)
=v'(t)-m\sum_{u\in U}(t-u)^{-1}v(t).
\tag{22}
\]
Its residue at \(t=u_i\) is \(-mv(u_i)\). Subtracting this boundary therefore removes every distinguished-point pole of the cycle jet, as claimed. The proof does not identify the remaining regular-in-\(t-u_i\) part with zero.

## Why the case \(m=9\) is unconditional

Expand an arbitrary actual source at a generic triple collision into alternating homogeneous angular polynomials \(\beta_r\). Equation (7), applied to any of the three positions as the uncontracted coordinate, says that its first normal jet vanishes to order at least eight when \(m=9\). Hence every \(\beta_r\) with \(r<9\) has identically zero first normal jet at a pair diagonal.

For an alternating polynomial in three variables, zero first normal jet implies order at least three along that pair divisor. Permutations propagate this to all three divisors, so
\[
\Delta_3^3\mid\beta_r.
\tag{23}
\]
But \(\deg\Delta_3^3=9>r\), hence \(\beta_r=0\). Therefore every actual cycle at \(m=9\) has full triple order at least nine, and the conditional theorem applies.

For \(m\ge11\), the same argument only says that angular terms of degree below \(m\) are divisible by \(\Delta_3^3\). Such hidden terms may begin in degree nine, so the simple-pole theorem alone does not establish the needed full triple order. These lower terms can interact with higher Taylor coefficients of the cross-cluster factors in the five-point extraction. They cannot be silently omitted at total degree \(2m\). No unconditional statement for those exponents is made here.

Finally, even under the full triple-order hypothesis, (17) need not force the entire angular polynomial \(\rho_m\) to be the incoming polynomial \(((\eta_3-\eta_2)^m-(\eta_3-\eta_1)^m+(\eta_2-\eta_1)^m)v(s)\). An angular term divisible by \(\Delta_3^3\) is invisible to its first jet. The proved conclusion is precisely the common physical residue in (3), not full angular-image or exterior-image equality.
