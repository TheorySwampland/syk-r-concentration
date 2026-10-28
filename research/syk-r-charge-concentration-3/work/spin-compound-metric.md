# The full compressed adjoint and its positive-metric obstruction

Date: 2026-10-28. Status: the all-string adjoint formula, exact indefinite symmetry of the full quadratic family and its Schur remainder, and uniform obstruction to a single common positive adjoint phase are proved. No kernel bound or channelwise metric classification follows. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Keep $h\ge2$, $r=h+1$, $n=2r$, $Z=E_{2r}\otimes H$, and the actual body forms of [the all-channel map](spin-compound-all-channel.md). Write

$$
V=\Lambda^{n-2}Z,\qquad V'=\Lambda^{n+2}Z,
\qquad L=B_0,\qquad M=L^2:V\xrightarrow{\sim}V'.
$$

The present square and its adjoint statements concern the even sector. The spectator sector has a different target complement and is not identified with this square.

## The actual positive metric on every string

Use the coefficient Fock inner product and set

$$
\Lambda_0=4L^*,\qquad C_\pm=B_\pm^*.
$$

To avoid confusing a replacement operator with a compressed ratio, write $R_+$ for replacement of v by u in H, and $R_-$ for replacement of u by v. The actual oscillator relations are

$$
[\Lambda_0,L]=n-\deg,\qquad
[\Lambda_0,B_\pm]=-2R_\pm,\qquad
[C_\pm,L]=-\tfrac12R_\mp.
\tag{1}
$$

These retain the factor $1/2$ in the mixed two-form L. Define the genuine compressed ratios and a positive source metric by

$$
T_\pm=M^{-1}LB_\pm,\qquad
G=L^*L\big|_V.
\tag{2}
$$

The middle operator $P_L=LM^{-1}L$ is the Fock-orthogonal projection onto $LV$. Therefore

$$
\boxed{T_\pm=G^{-1}L^*B_\pm,\qquad
T_\pm^{\dagger_G}=G^{-1}C_\pm L.}
\tag{3}
$$

Here $\dagger_G$ is adjoint for the positive form $\langle Gu,v\rangle$. The first identity follows from $LT_\pm=P_LB_\pm$ and $L^*P_L=L^*$; the second is its literal adjoint.

This metric is explicit on every Lefschetz string. On

$$
L^aP_L^{n-2-2a}\subset V
$$

the primitive capacity is $2a+2$, and the usual lowering identity gives

$$
\boxed{G=\frac{(a+1)(a+2)}4,
\qquad M^*M=G^2.}
\tag{4}
$$

Thus (3) is not restricted to the first primitive string or to a scalar Sp4 channel. It applies to every actual $M_{a,b}$ and every string position.

The difference from a direct positive adjoint pairing is also exact. Equations (1) give

$$
\boxed{
\begin{aligned}
G\bigl(T_+^{\dagger_G}-T_-\bigr)
&=LC_+-\tfrac14B_-\Lambda_0,\\
G\bigl(T_+^{\dagger_G}+T_-\bigr)
&=LC_++\tfrac14B_-\Lambda_0-R_-.
\end{aligned}}
\tag{5}
$$

The corresponding identities with + and - exchanged hold as well. Both defects are actual oscillator operators; neither vanishes on the complete source.

## A uniform obstruction to a single positive adjoint phase

Two full body channels present for every $h\ge2$ suffice. This is a pair of symbolic representation families, not a finite physical rank computation.

First take $(a,b)=(r-2,0)$, so its Sp4 multiplicity is $V_{(2,2)}$. Its source consists of the three degree-one fields

$$
x=B_+\xi,\qquad y=L\xi,\qquad z=B_-\xi,
$$

where $\xi$ is its scalar bottom generator. The oscillator relations give
$\Lambda_0x=\Lambda_0z=0$, $\Lambda_0y=4\xi$,
$R_+y=x$, $R_+z=2y$, and the exchanged formulas. Equation (4) gives $Gx=x/2$, $Gz=z/2$, $Gy=3y/2$. Therefore (3) gives the exact table

$$
\begin{array}{c|ccc}
&x&y&z\\ \hline
T_+&0&x&-2y/3\\
T_-&-2y/3&z&0.
\end{array}
\tag{6}
$$

In particular $T_+T_-$ has the nonzero eigenvalue $-2/3$.

Next take $(a,b)=(r-2,2)$, so its Sp4 multiplicity is $V_{(2,0)}$. Its entire source is the bottom $\operatorname{Sym}^2H$, in physical degree $n-2$. There is no lower body degree in this channel. Thus $\Lambda_0$ and $C_\pm$ kill the source, $R_\pm$ preserve it, and $G=1/2$. Equations (1)–(3) now give

$$
\boxed{T_\pm=-R_\pm.}
\tag{7}
$$

Consequently $T_+T_-=R_+R_-$ has the nonzero eigenvalue 2.

Suppose some positive definite Hermitian metric on the full source, with any mixing of its summands allowed, satisfied

$$
T_-=\zeta T_+^\dagger
$$

for one nonzero scalar $\zeta$. Then $T_+T_-$ would be $\zeta$ times a positive semidefinite operator. All its nonzero eigenvalues would lie on the same ray. The two actual eigenvalues $-2/3$ and 2 contradict this. Hence

$$
\boxed{\text{No positive metric gives a single common adjoint phase for }T_+,T_-
\text{ on the full critical body.}}
\tag{8}
$$

This rules out both proposed signs and, more generally, every common phase. It does not rule out different relations on individual channels or a nontrivial involution in the adjoint formula.

## An exact indefinite relation on the entire source

There is such an involution, determined by the actual exterior pairing. Choose the standard symplectic basis $e_i,f_i$ of E and define an antiunitary involution $\tau$ on Z by

$$
\begin{aligned}
\tau(e_i u)&=i f_i v,&\quad \tau(f_i u)&=-i e_i v,\\
\tau(e_i v)&=-i f_i u,&\quad \tau(f_i v)&=i e_i u.
\end{aligned}
\tag{9}
$$

Extend it to the exterior algebra. Direct substitution in the actual forms gives

$$
\tau L=L,\qquad \tau B_+=-B_-,\qquad
\tau B_-=-B_+.
\tag{10}
$$

It fixes the normalized top form up to coefficient conjugation. For its top coefficient functional F, define

$$
\mathfrak b(u,v)=F(L^2u\wedge\tau v),\qquad u,v\in V.
\tag{11}
$$

This is a nondegenerate Hermitian form: Hermitian symmetry follows from $\tau^2=1$ and the even source degree, while nondegeneracy follows from the isomorphism M and exterior duality. It need not be positive.

Let H be its Hermitian Riesz operator relative to the Fock metric. The exterior complement map and $\tau$ are antiunitary, so H is a unitary identification composed with M. Hence $H^*H=M^*M=G^2$. Since H is Hermitian, $|H|=G$, and

$$
\boxed{J=G^{-1}H,\qquad J^2=1,\qquad J^{\dagger_G}=J.}
\tag{12}
$$

The involution is grade preserving and preserves each compact Sp(E) isotypic component, every K-weight space, and each Lefschetz-string position. For the last statement, distinct string positions a and b are orthogonal in (11): if $a<b$, the factor $L^{a+b+2}$ already exceeds the primitive capacity $2a+2$ on the first factor, and the case $a>b$ follows by symmetry. Thus J is an actual all-channel, all-string operator.

Commutativity of body multiplication and (10) give the exact adjoint identity

$$
T_+^{\dagger_{\mathfrak b}}=-T_-,
\qquad\boxed{T_+^{\dagger_G}=-JT_-J.}
\tag{13}
$$

This is consistent with (5) and the two different signs in (6)–(7). The involution cannot be discarded or replaced by a single sign on the full source.

## The whole quadratic family and every Schur remainder

Write $R_{\alpha\beta}=M^{-1}B_\alpha B_\beta$ for $\alpha,\beta\in\{+,-\}$. Equation (11) also gives

$$
R_{++}^{\dagger_{\mathfrak b}}=R_{--},\qquad
R_{+-}^{\dagger_{\mathfrak b}}=R_{+-}.
\tag{14}
$$

Use the ordinary positive spin metric with $H_0^\dagger=H_0$ and $E^\dagger=F$. Normalize the exact even compound by $M^{-1}$ on the body target. The all-channel formula then becomes

$$
\begin{aligned}
\mathcal A(\lambda)={}&\lambda^2(H_0\otimes H_0)\\
&+\lambda\bigl[(H_0\otimes E+E\otimes H_0)T_+
-(H_0\otimes F+F\otimes H_0)T_-\bigr]\\
&+(E\otimes E)R_{++}+(F\otimes F)R_{--}
-(E\otimes F+F\otimes E)R_{+-},
\end{aligned}
\tag{15}
$$

restricted to $\Lambda^2U\otimes V$. Every displayed coefficient is selfadjoint for the tensor product of the spin metric with $\mathfrak b$. In particular, with $\mathbb J=1\otimes J$ and the positive tensor metric induced by G,

$$
\boxed{\mathcal A(\lambda)^{\dagger_G}
=\mathbb J\mathcal A(\bar\lambda)\mathbb J.}
\tag{16}
$$

This concerns the full exact quadratic family, not only its second normal.

For completeness, (16) propagates to the entire formal Schur remainder at $\lambda=\infty$. After dividing by $\lambda^2$, use $\epsilon=\lambda^{-1}$ and split off the leading spin kernel $\mathcal R=\operatorname{span}\{e_0\wedge e_m:m\ne0\}$. The projection onto $\mathcal R\otimes V$ commutes with $\mathbb J$ and the positive metric G. The complementary leading block is invertible. Taking its true formal inverse in the Schur complement therefore preserves (16), giving

$$
\boxed{\mathcal S(\epsilon)^{\dagger_G}
=\mathbb J_{\mathcal R}\mathcal S(\bar\epsilon)
\mathbb J_{\mathcal R}.}
\tag{17}
$$

Thus every coefficient of the complete corrected remainder has this indefinite adjoint symmetry. No higher coefficient has been truncated, and all old-kernel controls remain in its source.

Indefinite selfadjointness supplies neither positivity nor a kernel bound. In particular, a later kernel may be isotropic for the restricted form, so one cannot automatically repeat a positive orthogonal-kernel argument at every stage. The known negative Gram factorization of the two exceptional spin weights is a separate, stronger property of that particular block; it is not extended to the entire family by (17).

The completed result is the exact all-string metric interface (3), (12)–(17), together with the precise obstruction (8). It does not resolve the noncanonical next-Tor intersection or prove the required quartic full-kernel bound.

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
