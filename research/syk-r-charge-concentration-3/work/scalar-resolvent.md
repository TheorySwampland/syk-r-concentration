# Full resolvent of the first rectangle scalar

Date: 2026-10-28. Status: the identities and method obstructions below are proved by the linked derivations and the arguments given here; independent review remains pending. The actual diagonal scalar is still not proved nonzero. No finite parameter probe or numerical rank certificate is used.

The [first scalar reduction](stable-scalar.md) asks whether

$$
\gamma_n=(T_n^{-1}e_{n+1})[1]\ne0,
\qquad
T_n=\sum_{r=0}^{n}\binom{2n}{r}^{-1}M_{e_r[2X]}h_r^\perp.
\tag{1}
$$

All formulas in this continuation retain the entire actual sum in (1). They give a convergent full resolvent integral, a creation-operator orbit criterion, and a finite elimination of all elementary products without an $e_1$ factor. Uniform obstructions exclude positivity of the creation operator on the usual symmetric-function cones and total nonnegativity of the elementary matrix under any simultaneous ordering. The possible remaining sign mechanisms are narrower than those excluded methods.

## Convergent integral with every coefficient retained

Put $d=n+1$, $T=T_n|_{\Lambda_d}$, and $B=T-I$. Use the inherited positive Fock norm

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
$$

The pinned [stable accretivity result](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-stable-accretivity.md) gives, for $n\ge2$,

$$
\operatorname{Re}\langle F,TF\rangle_{1/2}
\ge\delta_n\|F\|_{1/2}^2,
\qquad
\delta_n=
\frac{(n-1)(n-2)}{4n(2n-1)}
+\frac{n+2}{2\binom{2n}{n+1}}>0.
\tag{2}
$$

For a finite-dimensional accretive operator, differentiating the squared norm of $e^{-tT}F$ gives

$$
\|e^{-tT}\|\le e^{-\delta_n t}.
$$

Integration of $-\partial_t e^{-tT}=Te^{-tT}$ therefore proves the norm-convergent identity

$$
\boxed{
\gamma_n=\int_0^\infty (e^{-tT}e_d)[1],dt
=\int_0^\infty e^{-t}H_n(t),dt,
\qquad
H_n(t)=(e^{-tB}e_d)[1].
}
\tag{3}
$$

The one-variable evaluation functional is represented in this norm by $q_d=h_d[2X]$. The elementary generating functions give

$$
\|q_d\|_{1/2}^2=d+1,
\qquad
\|e_d\|_{1/2}^2=4^{-d}\binom{2d}{d}.
$$

Thus the integrand in the first expression in (3) has the explicit absolute bound

$$
\left|(e^{-tT}e_d)[1]\right|
\le\sqrt{(d+1)4^{-d}\binom{2d}{d}}\,e^{-\delta_n t}.
\tag{4}
$$

This controls convergence; it gives no sign for the integrand.

The [full vertex formula](scalar-beta-resolvent.md) supplies every Taylor coefficient of the entire function $H_n$. Define

$$
\mathscr L_n(u^a v^b)=
\begin{cases}
\binom{2n}{a}^{-1},&a=b\text{ and }1\le a\le n,\\
0,&\text{otherwise}.
\end{cases}
$$

For $k\ge0$, put

$$
\begin{aligned}
W_{n,k,d}=[z^d]\mathscr L_n^{\otimes k}\Bigl[
&(1+z)\prod_{i=1}^{k}(1+u_i)^2(1+zv_i)\\
&\times\prod_{1\le i<j\le k}(1+v_i u_j)^2
\Bigr].
\end{aligned}
\tag{5}
$$

Then

$$
\boxed{
W_{n,k,d}=(B^ke_d)[1]\ge0,
\qquad
H_n(t)=\sum_{k=0}^{\infty}\frac{(-t)^k}{k!}W_{n,k,d}.
}
\tag{6}
$$

The series in (6) converges for every complex $t$, since it is a matrix-exponential coefficient. The signs in (3) remain encoded in the sum over the number of vertices in (5). Termwise integration of (6) over the infinite interval is not asserted: the resulting ordinary Neumann series need not converge at the actual operator. Equations (3)-(6), taken in this order, provide a genuine full inverse representation without that interchange.

A sufficient remaining theorem would be $(-1)^nH_n(t)>0$ for all $t>0$, or a weaker positive weighted-integral statement in (3). Neither follows from $W_{n,k,d}\ge0$ or from accretivity. The elementary matrix obstructions below do not exclude a sign theorem for this one matrix-exponential coefficient.

## Exact creation orbit

The [creation-operator derivation](scalar-beta-resolvent.md) uses

$$
\mathcal E(z)=\sum_{j\ge0}e_jz^j,
\qquad
A_n=[T_n,M_{p_1}]
=\sum_{r=1}^{n}\binom{2n}{r}^{-1}M_{e_r[2X]}h_{r-1}^\perp.
$$

The appended-variable identity gives the exact gauge relation

$$
T_nM_{\mathcal E(z)}=M_{\mathcal E(z)}(T_n+zA_n).
\tag{7}
$$

Define $K_n=T_n^{-1}A_n$ degree by degree through degree $n+1$. Then

$$
T_n^{-1}\mathcal E(z)
=\mathcal E(z)\sum_{j=0}^{n+1}(-z)^jK_n^j1
\pmod{z^{n+2}},
$$

and hence

$$
\boxed{
\gamma_n=(-1)^n(a_{n,n}-a_{n,n+1}),
\qquad a_{n,j}=(K_n^j1)[1].
}
\tag{8}
$$

This suggests an orbit-specific inequality $a_{n,n}>a_{n,n+1}$. Positivity of the whole operator on standard coefficient cones cannot prove it. The same note proves the uniform identities

$$
K_np_1=\frac{(2n-1)p_1^2-p_2}{2n^2+n-2}
\qquad(n\ge2),
$$

$$
\boxed{
(K_ne_2)[1]
=-\frac{2n-1}{(2n+3)(2n^2+n-2)}<0
\qquad(n\ge3).
}
\tag{9}
$$

These exclude preservation of the power-sum, complete-homogeneous, elementary, monomial and Schur coefficient cones. Since $e_2$ is nonnegative on nonnegative real alphabets, (9) also excludes a positive evaluation-kernel representation for the full $K_n$ on that domain. A smaller cone containing only the actual orbit of $1$ is not excluded.

## Finite elimination throughout the resolvent segment

The [boundary-cofactor derivation](scalar-boundary-minor.md) gives the decomposition

$$
\Lambda_d=U\oplus W,
\qquad
U=\operatorname{span}\{e_\lambda:m_1(\lambda)=0\},
\qquad W=e_1\Lambda_{d-1},
$$

and writes

$$
T=\begin{pmatrix}I+N&B_0\\ C_0&D_0\end{pmatrix}.
$$

The map $N$ strictly increases elementary factor count and is nilpotent. Consequently, the entire block $I+sN$ has determinant one and the exact finite inverse

$$
(I+sN)^{-1}
=\sum_{j=0}^{\lfloor d/2\rfloor-1}(-sN)^j.
\tag{10}
$$

For the full resolvent segment $T(s)=I+s(T-I)$, its Schur complement on $W$ is

$$
\boxed{
\mathcal A(s)
=(1-s)I_W+sD_0-s^2C_0(I+sN)^{-1}B_0.
}
\tag{11}
$$

For $0\le s\le1$, $T(s)$ is strictly accretive by (2), so $\mathcal A(s)$ is invertible and

$$
\det\mathcal A(s)=\det T(s)>0.
$$

Since $Ne_d=0$ and $C_0e_d=n^{-1}e_1e_n$, solving the block system yields

$$
\boxed{
\bigl(T(s)^{-1}e_d\bigr)[1]
=-\frac{s}{n}\left(\mathcal A(s)^{-1}(e_1e_n)\right)[1].
}
\tag{12}
$$

Thus the whole scalar resolvent reduces from dimension $\operatorname{part}(n+1)$ to $\operatorname{part}(n)$ by a finite exact polynomial elimination. At $s=1$, equation (12) is the actual scalar. Positivity of the determinant does not determine the displayed inverse coefficient, and this nonorthogonal Schur complement is not automatically accretive in the inherited norm.

## Boundary of elementary positivity

For every $n\ge4$, the principal elementary submatrix indexed by

$$
(n,1),\qquad(n-1,2),\qquad(n-1,1,1)
$$

has a negative two-by-two minor under every simultaneous ordering of its rows and columns. Positive diagonal row or column scaling preserves the minor signs. The [complete argument](scalar-boundary-minor.md) also excludes every real diagonal sign conjugation to a matrix with nonpositive off-diagonal entries, using the positive triangle in this same submatrix.

This excludes those elementary-basis total-positivity and M-matrix routes for the full operator. It does not exclude another basis or a positive boundary cofactor.

There is a limited positive cancellation with the actual coefficients. Pair the shortest elementary chain from $e_{n+1}$ to $e_1^{n+1}$ with the path that inserts $e_{n-1}e_2$ between $e_ne_1$ and $e_{n-1}e_1^2$. The two complementary determinants coincide. Their local combined weight is

$$
\left(2c_1+c_2\right)-(2c_2)(2c_1)
=\frac{2(n^2-1)}{n^2(2n-1)}>0,
\qquad c_r=\binom{2n}{r}^{-1}.
\tag{13}
$$

The remaining complementary determinant and other path families are still uncontrolled. Equation (13) shows that opposite path parities can cancel with the desired sign locally; it is not a sign theorem for the complete cofactor.

## Remaining scalar condition

The new work retains every actual coefficient in three exact forms: the convergent integral (3), the orbit difference (8), and the reduced inverse (12). It also proves concrete restrictions on proposed positivity methods. The decisive missing result is still one of the following equivalent nonvanishing conditions:

* The integral in (3) is nonzero.
* The two specific orbit values in (8) differ.
* The actual reduced inverse coefficient in (12) at $s=1$ is nonzero.

A useful next step would control the specific orbit or resum further elementary path families while retaining the complementary determinants. Stable accretivity, positive individual flow weights, and the solved drift comparison alone do not establish any of these conditions. No additional RC parameter range, full rectangle injection, or primitive determinant nonvanishing is claimed.
