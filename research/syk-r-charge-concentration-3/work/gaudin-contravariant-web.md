# An exact contravariant Gram form for the Boolean row tensor

Date: 2026-10-28. Status: the Gram identities, finite positive amplification, and metric obstruction below are proved with the cited primary unitarity input; independent review pending. Strict positivity of the original one-step Gram form remains open.

This note uses the actual constant trilinear operators $C_\beta=\pi_p\star(\beta\,\cdot)$ throughout. It constructs a non-diagonal positive form whose kernel is exactly the actual polynomial multiplier kernel. The construction is a pullback through the Specht augmentation, not an identification of the multiplication matrix itself with a Shapovalov matrix.

## Exact operator Gram form

Put $N=3p-1$, $p\ge2$, $V=P_p(T_N)$, and $d=\dim V=\dim(T_N)_{p-1}$. Give the Boolean coefficient spaces their usual real Euclidean inner products, extended Hermitianly when needed. For each monomial $\beta=z_J$, $|J|=p-1$, define

$$
C_Ju=\pi_p\star(z_Ju).
$$

These operators are real symmetric. For real $h\in V$, the actual multiplication row is

$$
(B_hu)_J=[z_1\cdots z_N]huz_J
=\langle C_Jh,u\rangle.
$$

Consequently the exact Gram identity is

$$
\boxed{
B_h^*B_h=\Phi(hh^*),\qquad
\Phi(X)=\sum_{|J|=p-1}C_JXC_J.
}
\tag{1}
$$

For complex $h$ with the original bilinear multiplication convention, replace $hh^*$ on the right by $\overline h\,\overline h^{\,*}$. The real-parameter formulation suffices for a possible positivity proof of generic determinant nonvanishing.

The identity is independent of an orthonormal primitive basis. In a real web basis with positive Gram matrix $G_V$, one has $C_J^TG_V=G_VC_J$, the row is $h^TG_VC_J$, and

$$
G_V^{-1}B_h^TB_h
=\sum_J C_J\bigl(hh^TG_V\bigr)C_J.
\tag{2}
$$

Thus the underlying positive organization is genuinely non-diagonal in a general web basis. No row-sign or column-sign gauge is used.

## The identity component and the operator sum

The accepted Lefschetz row identity gives

$$
C_{L^{p-1}}=(-1)^p(p-1)!I.
$$

Since $L^{p-1}=(p-1)!\sum_Jz_J$,

$$
\boxed{\sum_JC_J=(-1)^pI.}
\tag{3}
$$

Permutation equivariance makes all $\operatorname{tr}C_J$ equal. There are $d$ rows, so (3) implies $\operatorname{tr}C_J=(-1)^p$ for every $J$. Likewise $\sum_JC_J^2$ commutes with the irreducible $S_N$ action on $V$, and hence

$$
\boxed{
\sum_JC_J^2=\alpha_pI,
\qquad
\alpha_p=\frac1d\sum_J\operatorname{tr}(C_J^2)>0.
}
\tag{4}
$$

In particular, $\operatorname{tr}(B_h^*B_h)=\alpha_p\lVert h\rVert^2$.

An orthogonal change of row basis can take its first vector to $d^{-1/2}\sum_Jz_J$. Its operator is $(-1)^pI/\sqrt d$. Since such a row change leaves $\Phi$ unchanged, the channel has the exact decomposition

$$
\boxed{\Phi(X)=\frac1dX+\sum_{b>0}D_bXD_b,}
\tag{5}
$$

where the remaining $D_b$ are real symmetric. Thus $\Phi(X)\succeq X/d$ whenever $X\succeq0$. The normalized map $\alpha_p^{-1}\Phi$ is unital, trace preserving, and self-adjoint for the Hilbert–Schmidt pairing. These facts alone give no lower bound for its smallest eigenvalue on a rank-one input.

## Pullback of the positive Specht form

Let $R=\mathbb C[a_1,\ldots,a_N]$. Use the accepted augmentation

$$
S:R\otimes V\longrightarrow I,
\qquad S(k)=\sum_\gamma s_\gamma(a)k_\gamma(a),
$$

where $I$ is the $2p$-equals Specht ideal and $\mathcal Z=\ker S$. This is the actual Cherednik-module homomorphism at $c=1/(2p)$, with lowest type $(2p-1,p)$.

The primary input is [Etingof–Stoica, Proposition 2.2 and Theorems 5.10 and 5.14](https://arxiv.org/pdf/0901.4595). The standard-module contravariant form is uniquely normalized by its lowest type and has the maximal proper submodule as radical. At $c=1/(2p)$, the minimal polynomial submodule is the radical $2p$-equals ideal and is unitary. Here $\lfloor N/(2p)\rfloor=1$, so this is the ideal $I$ already identified in the accepted Specht interface.

Normalize the positive contravariant form $\beta_I$ on $I$ so that its restriction to the lowest Specht generators agrees with the coefficient inner product on $V$. Because $S$ intertwines the Cherednik action, its pullback is contravariant and has that same normalization. Uniqueness therefore gives the exact identity

$$
\boxed{\beta_{c,V}(u,v)=\beta_I(Su,Sv).}
\tag{6}
$$

This is the required bridge to the contravariant form. It does not identify the ordinary Fischer Gram $S^*S$ with $\beta_{c,V}$; the target metric in (6) is specifically $\beta_I$.

In coefficient degree $m$, choose the ordinary Fischer metric on $R_m\otimes V$ as a reference, and let $H_m\succeq0$ be the matrix of $\beta_{c,V}$ relative to it. Its radical is $\mathcal Z_m$. Write $\widetilde C_J=I_{R_m}\otimes C_J$. The actual degree-$m$ multiplier has rows $p!S\widetilde C_J$, so its pullback Gram in the positive target metric $\bigoplus_J\beta_I$ is

$$
\boxed{
\mathcal G_m
=\frac1{(p!)^2}B_m^{*_{\beta_I}}B_m
=\sum_J\widetilde C_JH_m\widetilde C_J
\succeq0.
}
\tag{7}
$$

Every summand is positive. Therefore

$$
\boxed{
\ker\mathcal G_m
=\bigcap_J\widetilde C_J^{-1}\mathcal Z_m
=\mathcal K_m.
}
\tag{8}
$$

Equation (7) is an exact non-diagonal contravariant organization of the entire actual row tensor. The remaining issue is its strict positivity, not the existence of a positive semidefinite form.

## A precise self-adjointness obstruction

The ordinary symmetry of $C_J$ cannot be transferred unchanged to the contravariant metric. If every $\widetilde C_J$ were self-adjoint for $\beta_{c,V}$ in degree one, then the radical $\mathcal Z_1$ would be preserved by every $C_J$: for $z$ in the radical,

$$
\beta_{c,V}(C_Jz,w)=\beta_{c,V}(z,C_Jw)=0.
$$

The simultaneous syzygy condition would then give $\mathcal Z_1\subseteq\mathcal K_1$. This contradicts the accepted facts $\mathcal Z_1\ne0$ and $\mathcal K_1=0$ from [gaudin-specht-resolution.md](gaudin-specht-resolution.md#no-linear-polynomial-kernel-section).

Thus no positive semidefinite form with radical $\mathcal Z_1$ can make all the Boolean row operators self-adjoint. In particular, the exact sum in (7) cannot be simplified by commuting $H_m$ through every $C_J$ and replacing it with $H_m\sum_JC_J^2$. The noncommuting middle Gram matrix is essential.

## Uniform positive amplification by actual row products

The accepted constant-operator theorem gives $X_i\in\operatorname{span}\{C_J\}$ and reconstructs every transposition on $V$ by a polynomial of degree at most three in the $X_i$. Any permutation is a product of at most $N-1$ transpositions. Since the group algebra acts as $\operatorname{End}(V)$, words in the actual $C_J$ of length at most

$$
D=3(N-1)
\tag{9}
$$

span $\operatorname{End}(V)$. Identity (3) permits padding to exactly that length. This uses the already proved reconstruction in [gaudin-product-closure.md](gaudin-product-closure.md), not an assumption that the original row space itself is an algebra.

Extend $\Phi$ to $R_m\otimes V$ using the $\widetilde C_J$. Then

$$
\boxed{\Phi^D(H_m)\text{ is positive definite for every }m\ge0.}
\tag{10}
$$

To prove this, suppose a vector $k$ has zero quadratic form under $\Phi^D(H_m)$. Positivity says that every length-$D$ word applied to $k$ lies in $\mathcal Z_m$. By the spanning assertion, the same is true after every constant endomorphism of $V$. Write $k=\sum_\gamma k_\gamma(a)s_\gamma$. Applying a matrix unit that sends $s_\gamma$ to $s_\alpha$ gives

$$
S(E_{\alpha\gamma}k)=s_\alpha(a)k_\gamma(a)=0.
$$

The polynomial ring is a domain and $s_\alpha\ne0$, so every $k_\gamma=0$. This proves (10). The proof is uniform in coefficient degree and introduces no finite physical instance.

The resulting exact hierarchy is

$$
\mathcal Z_m^{(\ell)}:=\ker\Phi^\ell(H_m),
\qquad
\mathcal Z_m^{(0)}=\mathcal Z_m,\quad
\mathcal Z_m^{(1)}=\mathcal K_m,\quad
\mathcal Z_m^{(D)}=0.
\tag{11}
$$

Equation (5) makes this hierarchy decreasing, and

$$
\mathcal Z_m^{(\ell+1)}
=\bigcap_J\widetilde C_J^{-1}\mathcal Z_m^{(\ell)}.
$$

The strict positivity in (10) concerns products of actual rows. It is not strict positivity of the original one-step form (7). A proof that the first intersection is already stable under the next row action would collapse (11) to zero, but that is the missing product-closure statement.

## Why positivity uniform in an arbitrary primitive vector is false

The actual trilinear tensor has singular inputs even though its row operators generate the full endomorphism algebra. Fix a subset $A$ of $2p$ sites and embed $P_p(T_A)$ into $P_p(T_N)$. For nonzero real $h\in P_p(T_A)$, multiplication with $k\in P_p(T_A)$ has values in the one-dimensional top degree of $T_A$. The primitive space has Catalan dimension greater than one for every $p\ge2$. Hence a nonzero $k$ can be chosen with $hk=0$.

Equivalently, the central primitive pairing on $T_A$ is a nonzero scalar multiple of the coefficient pairing, so one may take a nonzero $k$ perpendicular to $h$. Thus $\Phi(hh^*)$ is singular for these legitimate inputs of the actual tensor.

This is not a claim that such $h$ belongs to the critical projected-power family $h(a)$ at distinct parameters. It rules out a uniform-in-$h$ coercive estimate based only on symmetry, the identity row, and algebra generation. A positivity proof for the original determinant must use the particular coherent family $h(a)$ or the corresponding particular forms $H_m$.

## The exact positive defect on a hypothetical kernel

The sum in (7) also isolates the remaining Dunkl obstruction without allowing cancellation between positive terms. If $k\in\mathcal K_m$, then each $C_Jk$ lies in the Cherednik submodule $\mathcal Z_m$, so $\mathsf D_i(C_Jk)$ has zero class in the unitary quotient. Therefore

$$
[C_J\mathsf D_i k]
=-[\,[\mathsf D_i,C_J]k\,]
\quad\text{in }(R\otimes V)/\mathcal Z.
$$

Taking the exact quotient norms yields

$$
\boxed{
\langle\mathsf D_i k,\mathcal G_{m-1}\mathsf D_i k\rangle
=\sum_J\bigl\|[\mathsf D_i,C_J]k\bigr\|_{\beta_{c,V}}^2
\qquad(k\in\mathcal K_m).
}
\tag{12}
$$

Here the seminorm automatically means the norm of the quotient class. Thus an estimate forcing the right side to vanish on the nullspace of $\mathcal G_m$ would prove the required Dunkl closure. Ordinary ideal unitarity does not give that estimate, and the metric obstruction above prevents treating the $C_J$ as jointly contravariant self-adjoint operators to obtain it.

The one-step Gram (7), its exact positive amplification (10), and the defect energy (12) provide a concrete non-diagonal route. No coercive bound for (7), one-step closure, or determinant nonvanishing has been proved. Universal RC remains unresolved. The result record and repository commit are untouched.
