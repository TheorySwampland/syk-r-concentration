# Actual row separation and compressed number closure

Date: 2026-10-28. Status: complete derivations of the two structural results below; independent review pending. Neither result proves full rank of the critical projected-power square or settles RC.

The first actual adjoint rows already generate the entire generic Bethe coordinate algebra under multiplication. An explicit polynomial formula reconstructs every Gaudin eigenvalue from those rows, including at the apparent exceptional spectral denominators. Separately, the fixed compressed number operators generate the full endomorphism algebra of a noncentral Boolean primitive space. Thus invariance of the actual row space under these fixed operators would suffice for full rank. Their invariance, and the corresponding product closure of actual rows, remain open.

## Actual row notation

Retain the [Gaudin setup](gaudin-mechanism.md) and [actual first-row calculation](bethe-span-bridge.md). Thus $N=3p-1$, $p\ge2$,

$$
h=\pi_p\left(\left(\sum_i a_i z_i\right)^p\right),\quad
A_h(\beta)=\pi_p\star(h\beta),\quad
\mathcal W_h=\operatorname{im}A_h\subseteq P_p,
$$

and $X_i=\pi_pN_i|_{P_p}$, where $N_i=z_if_i$. The existing exact row identities give $h,X_i h\in\mathcal W_h$.

On a regular Bethe eigenvector $v(t)$, use

$$
c=\langle h,v(t)\rangle=(-1)^p(2p)!,\quad
\rho_i(t)=\frac{\langle X_i h,v(t)\rangle}{c},\quad
U_i(t)=\sum_\alpha\frac1{t_\alpha-a_i},\quad x(t)=T_1=\sum_\alpha t_\alpha.
$$

The companion proof establishes

$$
x=\sum_i a_i\rho_i,\qquad \sum_i U_i=0,
$$

$$
2p^2-d_p\rho_i=K_i(x)U_i,
\qquad d_p=2p(p+1)(2p-1),
\tag{1}
$$

where

$$
K_i(x)=(p+1)x+b_i,\qquad
b_i=2p(p-1)a_i-p\sum_j a_j.
$$

These are identities for the actual row vectors; no replacement by arbitrary Gaudin functions is made.

## Polynomial reconstruction without a spectral denominator

The constants $b_i$ are pairwise distinct. Put $\theta_i=-b_i/(p+1)$ and define

$$
\ell_i(x)=\frac{\prod_{j\ne i}K_j(x)}{\prod_{j\ne i}K_j(\theta_i)}.
\tag{2}
$$

The denominator is a nonzero scalar depending only on the distinct sites. One has $\ell_i(\theta_i)=1$, and $K_j$ divides $\ell_i$ for every $j\ne i$. Consequently each expression

$$
P_{ij}(x)=
\begin{cases}
(1-\ell_i(x))/K_i(x),&j=i,\\
-\ell_i(x)/K_j(x),&j\ne i
\end{cases}
\tag{3}
$$

is a polynomial of degree at most $N-2$. In particular, the displayed divisions create no pole in $x$.

For any collection $U_1,\ldots,U_N$ satisfying $\sum_jU_j=0$, one has the exact identity

$$
\sum_jP_{ij}(x)K_j(x)U_j
=(1-\ell_i(x))U_i-\ell_i(x)\sum_{j\ne i}U_j
=U_i.
$$

Applying it to (1) proves

$$
\boxed{
U_i(t)=\sum_{j=1}^NP_{ij}\bigl(x(t)\bigr)
\bigl(2p^2-d_p\rho_j(t)\bigr).}
\tag{4}
$$

Together with $x=\sum_i a_i\rho_i$, this is a polynomial reconstruction of every $U_i$ from the first actual row functions. Its coefficients are rational in the sites, with only the fixed distinct-site denominators in (2). It is valid even when one $K_i(T_1)$ vanishes.

## Separation of the generic Bethe spectrum

On the nonempty regular simple-spectrum open used in the parent note, the joint Gaudin eigenvalues are $c_i+U_i$, with $c_i=\sum_{j\ne i}(a_i-a_j)^{-1}$. Formula (4) therefore proves that the actual first rows $\rho_i$ separate all Bethe eigenpoints.

There is also a short direct argument. Equal values of all $\rho_i$ force equal $T_1$. At that common value, at most one $K_i$ can vanish because the $K_i$ differ by nonzero constants. Equation (1) gives equality of all the other $U_i$, and $\sum_iU_i=0$ gives equality of the remaining one. Simplicity of the joint spectrum then identifies the eigenpoints.

For a finite reduced set, functions separating its points generate its entire function algebra: choose a linear combination of the separating functions with pairwise distinct values and interpolate the individual point indicators. Hence

$$
\boxed{\mathbb C[\rho_1,\ldots,\rho_N]
=\operatorname{Fun}(\text{generic Bethe spectrum}).}
\tag{5}
$$

The constant function is already an actual row. Equation (5) is an algebra-generation theorem, not a statement that the linear span of the first rows, or of all actual rows, has the required dimension. The missing operation is multiplication while remaining in the actual row space.

Let $\Theta=\sum_i a_iX_i$ be the actual Gaudin operator whose eigenvalue is $T_1$. The vector form of (4) is

$$
\boxed{
(G_i-c_iI)h
=\sum_jP_{ij}(\Theta)\bigl(2p^2h-d_pX_jh\bigr).}
\tag{6}
$$

It follows from the checked first-row identity and the simultaneous eigenbasis. Formula (6) makes a finite sufficient test for the first Gaudin step: it is enough to place $\Theta^r h$ and $\Theta^rX_jh$, $0\le r\le N-2$, in $\mathcal W_h$. This alone would not establish invariance of the whole row space under every $G_i$; the distinction is retained.

## Full algebra from compressed number operators

The next result holds more generally for $N>2p$, not only at the critical size. Set

$$
m=N-2p>0,\qquad X_i=\pi_pN_i|_{P_p},\qquad
S_i=\sum_{j\ne i}\sigma_{ij}.
$$

The existing compressed-number identity gives

$$
X_i=\frac{(N-p-1)I-S_i}{m+2}.
\tag{7}
$$

For $i\ne j$, expansion of the three-transposition terms yields

$$
[S_i,S_j]=(S_i-S_j)\sigma_{ij}.
$$

Thus, with $D_{ij}=X_i-X_j$,

$$
\boxed{D_{ij}\sigma_{ij}=-(m+2)[X_i,X_j].}
\tag{8}
$$

The operator $D_{ij}$ anticommutes with $\sigma_{ij}$. Its action on the negative eigenspace can be calculated explicitly. Every negative primitive vector is

$$
k=(z_i-z_j)\alpha,\qquad
\alpha\in P_{p-1}(T_{[N]\setminus\{i,j\}}).
$$

Write $L_R=\sum_{r\notin\{i,j\}}z_r$. The vector $(N_i-N_j)k=(z_i+z_j)\alpha$ has first lowering $2\alpha$ and second lowering zero. Its primitive projection is therefore

$$
D_{ij}k
=\frac{m}{m+2}(z_i+z_j)\alpha
-\frac2{m+2}L_R\alpha.
\tag{9}
$$

Applying $N_i-N_j$ to the right side gives $mk/(m+2)$, which is already primitive. Hence

$$
D_{ij}^2k=\frac{m}{m+2}k
\quad\text{on the negative eigenspace.}
\tag{10}
$$

In particular $D_{ij}$ is injective there. Since it exchanges the positive and negative eigenspaces, its kernel is entirely positive and

$$
D_{ij}^3=\frac{m}{m+2}D_{ij}
\quad\text{on all of }P_p.
$$

On its image $D_{ij}^2=m/(m+2)$, and on its kernel $\sigma_{ij}=I$. Combining this with (8) reconstructs the actual transposition:

$$
\boxed{
\sigma_{ij}
=I-\frac{m+2}{m}D_{ij}^2
-\frac{(m+2)^2}{m}D_{ij}[X_i,X_j].}
\tag{11}
$$

Thus every transposition is a cubic polynomial in the compressed number operators. The primitive space $P_p$ is the irreducible two-row Specht module $S^{(N-p,p)}$. The image of $\mathbb C[S_N]$ on it is its full endomorphism algebra. Consequently

$$
\boxed{\mathbb C\langle X_1,\ldots,X_N\rangle
=\operatorname{End}(P_p)\qquad(N>2p).}
\tag{12}
$$

The strict inequality is necessary for this proof and statement. At $N=2p$, all $X_i=I/2$ on the central primitive space, and (11) has a zero denominator.

## A fixed operator closure criterion

At $N=3p-1$, the actual row space contains $h\ne0$ and every $X_i h$. Equation (12) shows that

$$
X_i\mathcal W_h\subseteq\mathcal W_h\quad\text{for all }i
\quad\Longrightarrow\quad \mathcal W_h=P_p.
\tag{13}
$$

This gives a sufficient closure criterion using fixed operators with no site denominators. Since the $X_i$ are symmetric, it is equivalent to invariance of the actual kernel under all $X_i$.

There is an explicit kernel-side form of this criterion. For a primitive $k$,

$$
X_i k=N_i k-\frac{L}{m+2}f_i k,
$$

because $fN_i k=f_i k$ and $f^2N_i k=0$. The number operator $N_i$ is a derivation of Boolean multiplication, even though $f_i$ is not. Therefore, whenever $hk=0$,

$$
\boxed{
hX_i k=-(N_i h)k-\frac{L}{m+2}h f_i k.}
\tag{14}
$$

Proving the right side zero for every actual kernel vector and every site would establish (13), and hence full rank. This vanishing is not presently proved. Ordinary differentiation of a varying kernel section does not establish it: the second term retains the weighted deletion of the same kernel vector.

The existing first-row identities establish only $X_i h\in\mathcal W_h$. They do not establish $X_iX_j h\in\mathcal W_h$, and the second-row formula retains a transposition correction. Equation (11) does not remove that correction for free; it expresses it through additional noncommuting products.

## Continuation boundary

The actual row functions lose no information about a generic Bethe eigenpoint: they already generate its whole coordinate algebra, with the polynomial reconstruction (4). The unresolved full-rank statement is linear-span or product closure, not separation of individual eigenpoints.

The compressed number operators likewise have no proper invariant subspace on the relevant primitive source. This reduces a possible full-rank argument to the concrete same-coefficient identity (14), or to closure (13). Neither identity follows merely from the singular-polynomial connection of $h$, from Gaudin cyclicity, or from algebra generation (5).

All new calculations are uniform operator and polynomial identities. No finite $(q,N)$ enumeration or numerical rank computation was performed. The critical determinant scalar and RC remain open.
