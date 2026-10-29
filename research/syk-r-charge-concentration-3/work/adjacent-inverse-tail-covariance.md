# The coupled tail extension and its endpoint obstruction

Date: 2026-10-28. Status: the complete coupled covariance recurrence, uniqueness of a polynomial covariant extension, and the faithful endpoint obstruction below are proved. The all-$\Theta$ condition has not been shown to annihilate this obstruction. The unit entry was reread in full; no finite parameter enumeration or numerical rank certificate was used.

The source and inverse maps are the fixed maps in [source-origin-defect.md](source-origin-defect.md). The [adjacent restriction sequence](adjacent-square-restriction.md) and [normalization comparison](adjacent-normalization-defect.md) are accepted inputs. Their proofs are not repeated. The genuine highest-source criterion and collision-boundary injectivity are accepted from [highest-vector-pairing.md](highest-vector-pairing.md).

## The actual coefficient family

Fix $n\ge2$, put $N=n+1$, and let $Q\in(R_G)_n$ satisfy $L_GQ=0$. Write

$$
f=Q|_{g_N=0},\qquad
K_H=(\alpha_n^F)^{-1}(f h),\qquad h=H|_{g_N=0},
\qquad H\in(R_G)_n.
\tag{1}
$$

The upper critical inverse is

$$
U_H(C)=(\alpha_N^G)^{-1}(g_0^2QH)\in(S_C)_N.
$$

Use distinct notation for its two omitted square coordinates:

$$
\eta=C_{2n+1},\qquad\zeta=C_{2n+2}.
$$

Expand the actual polynomial in both coordinates,

$$
\boxed{U_H(C)=\sum_{p,q\ge0}\eta^p\zeta^q U_{p,q}(H)(B),
\qquad U_{p,q}(H)\in(S_B)_{N-p-q}.}
\tag{2}
$$

Coefficients with $p<0$, $q<0$, or $p+q>N$ are zero. Every $U_{p,q}$ is one fixed linear map of the full multiplier space. In particular,

$$
U_{0,0}(H)=B_0K_H+\Xi_Q(H).
\tag{3}
$$

This expansion distinguishes the actual vanishing orders $\alpha^G(\eta)=2g_Ng_n$ and $\alpha^G(\zeta)=g_N^2$.

## The complete coupled recurrence

The upper translation vector field decomposes literally as

$$
L_C=M_B+2B_{2n}\partial_\eta+\eta\partial_\zeta,
\qquad
M_B=\sum_{r=1}^{2n}(2n-r+3)B_{r-1}\partial_{B_r}.
\tag{4}
$$

Since $L_G(g_0^2Q)=0$, upper critical injectivity gives $L_CU_H=U_{L_GH}$. Taking every coefficient in (2) yields

$$
\boxed{
2B_{2n}(p+1)U_{p+1,q}(H)+(q+1)U_{p-1,q+1}(H)
=U_{p,q}(L_GH)-M_BU_{p,q}(H).}
\tag{5}
$$

The term with $p-1$ is zero when $p=0$. The recurrence includes every multiplier derivative and both square-tail directions. Its total-degree cutoff is the one in (2); independent solutions of isolated one-coordinate recurrences are not substituted for this family.

For $p=q=0$, (5) is the exact origin identity

$$
2B_{2n}U_{1,0}(H)
=B_0(K_{L_GH}-M_BK_H)+\Xi_Q(L_GH)-M_B\Xi_Q(H).
\tag{6}
$$

Thus (5) extends the already proved first ambient identity to all tail coefficients. It is an identity in the independent square-coordinate ring, with no quotient by a square-equation ideal.

## A polynomial extension is unique

Consider a proposed family of degree-$n$ polynomials $V_H(C)$, linear in $H\in(R_G)_n$, with the specified two properties

$$
\boxed{\rho_SV_H=K_H,\qquad L_CV_H=V_{L_GH}.}
\tag{7}
$$

Here $\rho_S$ sets $\eta=\zeta=0$. If such a family exists, it is the required adjacent extension:

$$
\boxed{\alpha_n^G(V_H)=QH\quad\text{for every }H.}
\tag{8}
$$

In particular it is unique, because $\alpha_n^G$ is injective.

To prove (8), define $D_H=\alpha_n^G(V_H)-QH$. Equivariance, (7), and $L_GQ=0$ give

$$
L_GD_H=D_{L_GH},\qquad D_H|_{g_N=0}=0.
$$

Iterating shows $(L_G^kD_H)|_{g_N=0}=0$ for every $k$. Exponentiation therefore gives $D_H(\tau_tG)=0$ for every $t$ whenever $G$ has constant coefficient zero. Every polynomial with nonzero leading coefficient has a finite root over $\mathbb C$, so a translation moves it to that hyperplane. These translates cover a dense subset of the coefficient space. Thus $D_H$ is the zero polynomial, proving (8).

This proof uses the complete multiplier family. Vanishing only for one multiplier does not give the iterated relations $D_{L_G^kH}$ needed in the argument.

Equivalently, a family satisfying (7) is a polynomial family

$$
V_H=\sum_{p,q\ge0}\eta^p\zeta^qV_{p,q}(H),\qquad
V_{p,q}(H)\in(S_B)_{n-p-q},\qquad V_{0,0}(H)=K_H,
$$

satisfying the full finite recurrence

$$
\boxed{
2B_{2n}(p+1)V_{p+1,q}(H)+(q+1)V_{p-1,q+1}(H)
=V_{p,q}(L_GH)-M_BV_{p,q}(H).}
\tag{9}
$$

Coefficients beyond $p+q=n$ are zero. If it exists, upper injectivity gives $U_H=C_0V_H$. Conversely a $C_0$-divisible upper family supplies (7)--(9). The recurrence is therefore an actual polynomial-extension test with uniqueness, not an assumption of functoriality for adjacent inverses.

## The first tail coefficient is already obstructed

Take the fixed full source multiplier

$$
H_*=g_Ng_0^{n-1},\qquad L_GH_*=g_ng_0^{n-1},
\qquad h_*=a_na_0^{n-1}.
$$

Its lower restriction is zero, whereas the restriction of $L_GH_*$ is $h_*$. Define the actual lower critical polynomial

$$
\boxed{A_f=(\alpha_n^F)^{-1}(a_0^{n-1}a_nf)\in(S_B)_n.}
\tag{10}
$$

The first equation of a proposed extension (9) forces

$$
\boxed{2B_{2n}V_{1,0}(H_*)=A_f.}
\tag{11}
$$

No derivative of the source multiplier was discarded: the nonzero right side is exactly the contribution of $L_GH_*$. There is no second-tail correction at this first coefficient because its index would be negative.

**Faithful endpoint obstruction.** The map

$$
\boxed{f\longmapsto\overline A_f\in (S_B/(B_{2n}))_n}
\tag{12}
$$

is injective on the entire genuine highest-source space. In particular $A_f\notin B_{2n}(S_B)_{n-1}$ whenever $Q\ne0$.

Indeed, if $A_f=B_{2n}T$, applying $\alpha_n^F$ gives

$$
a_0^{n-1}a_nf=a_n^2\alpha_{n-1}^F(T).
$$

Cancellation of $a_n$ and coprimality of $a_0,a_n$ force $a_n\mid f$. The accepted collision-boundary theorem for a genuine highest source then gives $f=Q=0$. This proves (12) without any assertion about a generic coefficient vector or a selected low-width family.

Thus the first equation (11), rather than only the terminal equation of the coupled recurrence, already fails for every nonzero highest source. Proving that all rectangle pairings provide the extension would have to force this precise endpoint residue to vanish.

For the actual upper family, equation (6) specializes instead to

$$
\boxed{2B_{2n}U_{1,0}(H_*)
=B_0A_f+\Xi_Q(L_GH_*)-M_B\Xi_Q(H_*).}
\tag{13}
$$

Reducing modulo $B_{2n}$ gives the exact comparison with the source defect:

$$
\boxed{B_0\overline A_f
=\overline{M_B\Xi_Q(H_*)-\Xi_Q(L_GH_*)}.}
\tag{14}
$$

The bars in (14) mean only reduction modulo $B_{2n}$. They do not discard the minimal-equation correction. Since $B_0$ remains a nonzerodivisor in this quotient, its right side is nonzero for every nonzero highest source.

## The surviving source class

The accepted restriction sequence identifies the fixed origin defect with

$$
\Xi_Q(H_*)\longleftrightarrow
[g_0^{n+1}Q]\in
\frac{(R_G)_{2n+1}}{g_nA_n^G+g_NA_n^G}.
\tag{15}
$$

Its first normal quotient is $g_0^{n+1}Q|_{g_N=g_n=0}$, which is nonzero for every nonzero genuine highest source. The full denominator in (15), and the primitive-tail distinction from [adjacent-normalization-defect.md](adjacent-normalization-defect.md), are retained.

The normalized lower primitive family supplies the tail of its specified square-coordinate section. The literal linear syzygies among the odd normalization commutators supply their canonical connecting class, as recorded in [tail-syzygy-connecting-map.md](tail-syzygy-connecting-map.md). Neither construction has identified that class with (15). Setting the canonical commutator class to zero therefore does not set (15) to zero.

## The exact missing cancellation

For the same genuine highest f, the premise remains the complete family

$$
\Phi_f(h)=\sum_{r=0}^{n}
\frac{(-1)^rB_r}{(2n)_{\underline r}}
(\alpha_n^F)^{-1}(hL_F^rf)=0
\qquad\text{for every }h\in(R_F)_n.
\tag{16}
$$

No binomial normalization is absorbed into an unspecified map. A concrete sufficient cancellation, using only a lower critical inverse, is now

$$
\boxed{\bigl[\Phi_f(h)=0\text{ for every }h\in(R_F)_n\bigr]
\quad\Longrightarrow\quad
(\alpha_n^F)^{-1}(a_0^{n-1}a_nf)\in B_{2n}(S_B)_{n-1}.}
\tag{17}
$$

By (12), proving (17) would force $Q=0$ and hence every origin defect to vanish. Alternatively, a compatible solution of the full coupled polynomial system (9) would imply (17) through (11). Neither implication is proved here.

The new results are the full recurrence (5), uniqueness and correctness of a polynomial covariant extension (7)--(9), the full-source endpoint detector (12), and the exact adjacent comparison (14). The source-Euler/normalization class (15) remains nonzero absent the missing all-$\Theta$ cancellation. No product-convolution closure, rectangle injection, or RC conclusion is claimed.
