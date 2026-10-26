# Universal free-row kernel in the second Wick block

Date: 2026-10-27. Author: Lacia research team. Status: an exact uniform common-kernel theorem for the full quadratic residual, awaiting independent review. It identifies the vectors killed by every free row; it does not identify the kernel for a generic individual free row.

The [unit entry](../ENTRY.md) was reread in full. This note continues the accepted [full second-block residual](20261027-second-wick-symplectic-incidence.md), without repeating its derivation. No finite instance, enumeration, numerical rank calculation, or review of an unchanged rank statement is used.

Let $q=2m+1\ge5$, let $\dim B=2q$, put $R_j=\Lambda^jB$, and retain the actual split core
\[
\beta=\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix},
\qquad
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m),
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
Assume that the $\omega_i$ are symplectic and that each product wedge map
\[
\omega_i\omega_j:R_{q-2}\longrightarrow R_{q+2}
\]
is an isomorphism. This is the nonempty core open used in the split-core construction. The free row $v$ ranges over all $(\Lambda^2B)^{2m}$.

For $x\in A'\otimes R_{q-2}$, the accepted exact residual is
\[
KU_xK=vx^{\mathsf T}K+Kxv^{\mathsf T},
\qquad
\mathcal S_{K,v}(x)=KU_xv-v(x^{\mathsf T}v),
\tag{1}
\]
where the first equation determines $U_x$ uniquely. Its kernel is the full $M_2$ kernel after core elimination.

## Common-kernel theorem

Define the simultaneous divisibility space
\[
\mathcal I_K=\bigcap_{i=1}^m\omega_i R_{q-4}
\subset R_{q-2}.
\tag{2}
\]
Then
\[
\boxed{\qquad
\bigcap_{v\in(\Lambda^2B)^{2m}}\ker\mathcal S_{K,v}
=A'\otimes\mathcal I_K.
\qquad}
\tag{3}
\]
In particular, every actual free row obeys the full-block lower bound
\[
\operatorname{corank}M_2(\beta)\ge(q-1)\dim\mathcal I_K.
\tag{4}
\]
If $\mathcal I_K=0$, equation (3) proves that the quadratic residual family has no fixed nonzero kernel vector. It does not prove that any individual member is nonsingular: its kernels may depend on $v$.

## Primitive projection test

For each ordered pair of core labels define
\[
D_i^{\,j}=(\omega_i\omega_j)^{-1}\omega_j:
R_q\longrightarrow R_{q-2},
\qquad
P_i^{\,j}=I-\omega_iD_i^{\,j}:R_q\longrightarrow R_q.
\tag{5}
\]
These are inverses only between the displayed body degrees. The operator $P_i^{\,j}$ is the projection with
\[
\ker P_i^{\,j}=\omega_iR_{q-2},
\qquad
\operatorname{im}P_i^{\,j}=\ker(\omega_j:R_q\to R_{q+2}).
\tag{6}
\]
Indeed $D_i^{\,j}\omega_i=I$ and $\omega_jP_i^{\,j}=0$. Write $P_i=P_i^{\,i}$ for the usual middle primitive projection.

We need the following two elementary symplectic tests. For a symplectic form $\omega$ and its middle primitive projection $P$, both spaces
\[
\begin{aligned}
K_1&=\{x\in R_{q-2}:P(fx)=0\text{ for every }f\in R_2\},\\
K_2&=\{x\in R_{q-2}:fP(fx)=0\text{ for every }f\in R_2\}
\end{aligned}
\]
are exactly
\[
K_1=K_2=\omega R_{q-4}.
\tag{7}
\]

For completeness, both conditions contain the displayed image because $P$ kills $\omega R_{q-2}$. On the quotient $R_{q-2}/\omega R_{q-4}$, each common kernel is invariant under $\operatorname{Sp}(B,\omega)$. This quotient is the irreducible primitive exterior representation of highest weight $\varpi_{q-2}$, by the standard symplectic exterior decomposition. Thus it is enough to show that neither condition holds identically on that quotient.

Choose a Darboux basis $e_1,f_1,\ldots,e_q,f_q$, put $z_i=e_if_i$, and take
\[
x=e_1\cdots e_{q-2},\qquad f=z_{q-1}-z_q.
\]
The vector $x$ is primitive. The product $fx$ is also primitive in degree $q$: contraction of its two displayed pair terms cancels, and no other contraction is possible. Therefore
\[
P(fx)=fx\ne0,
\qquad
fP(fx)=f^2x=-2z_{q-1}z_qx\ne0.
\]
This proves (7) for the whole parameter range, without selecting finite exterior instances. The same proof of the first equality applies to any projection whose kernel is $\omega R_{q-2}$, since that condition depends only on the kernel of the projection.

## One or two nonzero free-row entries

Label the carrier coordinates in pairs, and let $i(a)$ denote the pair containing $a$.

First set $v_a=f$ and all other free-row entries to zero. Substitution into (1) gives a residual supported on that single carrier coordinate:
\[
\bigl(\mathcal S_{K,v}(x)\bigr)_a
=-fP_{i(a)}(fx_a),
\qquad
\bigl(\mathcal S_{K,v}(x)\bigr)_b=0\quad(b\ne a).
\tag{8}
\]
In particular, if $x$ belongs to the left side of (3), the second test in (7) gives
\[
x_a\in\omega_{i(a)}R_{q-4}
\quad\text{for every }a.
\tag{9}
\]

Next choose carriers $a,b$ in distinct core pairs $i,j$, and set $v_a=f$, $v_b=g$, with all other entries zero. The part of the $a$th output bilinear in $f,g$ is exactly
\[
-gP_i^{\,j}(fx_b).
\tag{10}
\]
The corresponding part of the $b$th output is $-fP_j^{\,i}(gx_a)$. There are no other mixed carrier outputs. One may isolate these coefficients by replacing $f,g$ by $sf,tg$ and taking the coefficient of $st$.

Here (8)--(10) follow directly from the core inverse in (1). Explicitly, write $\bar a$ for the pairmate and $\epsilon_a=\pm1$ for the sign satisfying $K_{a\bar a}=\epsilon_a\omega_{i(a)}$. The core equation yields
\[
(U_x)_{ab}
=-D_{i(a)}^{\,i(b)}(\epsilon_av_{\bar a}x_b)
+D_{i(b)}^{\,i(a)}(\epsilon_bv_{\bar b}x_a).
\tag{11}
\]
Substitution into $KU_xv-v(x^{\mathsf T}v)$ gives (8) and (10). For the two-entry test the carriers are not pairmates, so every term involving both entries from one core pair is absent.

If $x$ lies in the common kernel, (10) vanishes for all $f,g$. A degree-$q$ exterior form killed by every two-form is zero: choose a nonzero monomial coefficient and wedge by two complementary basis vectors. Hence
\[
P_i^{\,j}(fx_b)=0\quad\text{for every }f\in R_2.
\]
By (6) and the first test in (7), this implies $x_b\in\omega_iR_{q-4}$. For a fixed carrier $b$, every other core pair can be used for $i$. Combining this with (9) proves that every component $x_b$ lies in (2). This establishes the inclusion from left to right in (3).

## Cancellation under simultaneous divisibility

Conversely, suppose every $x_b$ belongs to $\mathcal I_K$. For each pair label $i$, write uniquely
\[
x_b=\omega_i y_b^{(i)},\qquad y_b^{(i)}\in R_{q-4}.
\tag{12}
\]
Uniqueness holds because multiplication by a symplectic form is injective below the middle degree.

Define an actual skew source matrix by
\[
U_{ab}
=-\epsilon_av_{\bar a}y_b^{(i(a))}
+\epsilon_bv_{\bar b}y_a^{(i(b))}.
\tag{13}
\]
Multiplication by $K$ on both sides, using (12), verifies
\[
KUK=vx^{\mathsf T}K+Kxv^{\mathsf T}.
\]
Thus (13) is the unique correction $U_x$ in (1). Its $a$th residual entry is
\[
\begin{split}
(KU_xv)_a-v_a\sum_bx_bv_b
&=\epsilon_a\omega_{i(a)}
\sum_b\epsilon_bv_{\bar b}v_b
y_{\bar a}^{(i(b))}\\
&=0.
\end{split}
\tag{14}
\]
The last equality groups the two carrier coordinates in each core pair. Their $y$ factor is identical, their $\epsilon$ signs are opposite, and the two-form entries of $v$ commute. This proves the reverse inclusion in (3).

## Consequence and remaining rank question

The simultaneous divisibility space is therefore an exact obstruction for the fixed-kernel question, rather than merely a sufficient source of cycles. When all core forms coincide with $\omega$, it gives the stronger uniform estimate
\[
\operatorname{corank}M_2(\beta)
\ge(q-1)\binom{2q}{q-4},
\]
since multiplication by $\omega$ is injective on $R_{q-4}$. This is a consequence of the new common-kernel identification, not a claim that it is the entire kernel of that specialization.

For distinct core forms, (3) isolates the precise role of their simultaneous divisibility. Even a proof that $\mathcal I_K=0$ would leave the individual quadratic rank problem open. The exact symplectic-incidence model still requires
\[
\operatorname{im}N_{K,v}\cap
(\operatorname{im}N_{K,v})^\perp
\]
to be small for one actual free row. Equation (3) controls only the intersection of these kernels over all free rows. No step identifies absence of a common kernel with nonsingularity of one member.
