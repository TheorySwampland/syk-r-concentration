# A definite reduced normal above the label-two spin threshold

Date: 2026-11-15. Status: the reduced self-normal theorem below follows from the exact label-two scalar signs and the retained actual source intersection, pending independent review. It determines the radical of that reduced form in the stated total-spin range. It does not delete couplings between different total spins or assert whole-channel injection.

The [entry](../ENTRY.md) was reread in full. The inputs are the full [positive-depth Ward normal](positive-depth-ward-normal.md), the [label-two scalar telescope](label-two-vector-telescope.md), and the exact [primitive canonical intersection](primitive-next-embedding.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Actual one-site definiteness

Let $M=M_{s,2}$ with $s\ge1$ and $h\ge\max\{2,s+1\}$. Put

$$
m=s+1,\qquad H=h(h+1),\qquad
j_a=h+s-2a,\quad0\le a\le s.
$$

The complete actual next first-factor kernel is

$$
N=\bigoplus_{a=0}^{s}R_{j_a}.
$$

Choose the actual polynomial embedding and spherical parameter normalization used by the scalar telescope. If $Y:N\hookrightarrow R_h\otimes M_m$ is that embedding and $Q=Y^t$, its scalar and vector contractions are

$$
QY\big|_{R_{j_a}}=\Gamma_a I,
\qquad
QJ_{A,i}Y\big|_{R_{j_a}}=\gamma_aJ_i^{(j_a)}.
$$

The complete scalar theorem gives

$$
\Gamma_a<0\quad\text{for every }a,
$$

$$
\gamma_a<0\quad\text{unless }h=m,\ a=s,
\qquad
\gamma_s=0\quad\text{when }h=m.
\tag{1}
$$

Thus the restriction of the actual middle Frobenius form to this one-site kernel, relative to its compact real structure, is negative definite. This statement is about the complete embedded $N$; the full middle body pairing still has both signs. Positive rescaling of the individual real parameter summands can normalize $QY=-I$. In those coordinates the auxiliary vector coefficients become $-\rho_a$, where

$$
\rho_a=\gamma_a/\Gamma_a>0
$$

off the canonical endpoint, and $\rho_s=0$ at that endpoint. These are consequences of the evaluated scalar signs, not a replacement of the retained Frobenius form by an unrelated positive metric.

## The complete one-site square

The same definite Gram gives an exact one-site splitting. Let $\Omega_-$ and $\Omega_+$ be the matched first factor on the complete critical-to-middle and middle-to-target degrees, respectively. The accepted first-factor theorem gives critical injection and next surjection, while Frobenius transpose gives

$$
I:=\operatorname{im}\Omega_-=N^\perp.
$$

Since (1) makes the form on $N$ nondegenerate,

$$
\boxed{R_h\otimes M_m=I\mathbin{\perp}N.}
\tag{1a}
$$

In particular the composition using the same auxiliary matrix is an isomorphism:

$$
\boxed{
\Omega_+\Omega_-:
R_h\otimes M_{m-1}\xrightarrow{\sim}
R_h^*\otimes M_{m+1}.
}
\tag{1b}
$$

Indeed its kernel would map injectively into $I\cap N=0$, and source and target dimensions agree by the complete body duality. This is a same-auxiliary square, distinct from the ordinary second compound on two separate auxiliary slots.

The exact middle projector onto $N$ along $I$ is

$$
\Pi_N=Y(QY)^{-1}Q,
$$

where $(QY)^{-1}$ is diagonal on the full parameter with the nonzero scalars $\Gamma_a^{-1}$. This supplies an actual splitting while retaining every parameter constituent; it does not remove the separate crossed image condition for the compound.

## The actual parameter subspace

Fix total spin $T\ge1$ and let $t=T(T+1)$. Tensor $N$ with the external auxiliary $R_h$. Its spin-$T$ multiplicity space has one coordinate for every $a$ satisfying

$$
|h-j_a|\le T\le h+j_a.
$$

Let $E_T$ be the actual subspace obtained from the full ordinary-compound kernel by applying its injective first factor $X\mapsto\Omega_BX$ and then the inverse of $Y$ on its image. This definition retains the crossed first-image condition and the unique antisymmetric critical lift.

The reduced self-normal in the Ward theorem is a nonzero common scalar times the restriction to $E_T$ of the real diagonal form

$$
\boxed{
G_T=\operatorname{diag}_a
\left\{\frac{\gamma_a}{2}
[t+j_a(j_a+1)-H]\right\}.
}
\tag{2}
$$

The matched polynomial equations, harmonic inclusions, and Frobenius pairings have a compatible real form. Consequently $E_T$ is the complexification of its real multiplicity subspace. A real definite form restricted to that subspace is nondegenerate, and its complexification remains nondegenerate. Merely testing a diagonal quadratic value on a complex vector would not prove this statement; the entire restricted bilinear form is being used.

## Nonprimitive range

Assume $h>s+1$. Then every $\gamma_a$ is strictly negative, and

$$
j_{\min}=h-s\ge2.
$$

If

$$
\boxed{
T(T+1)>H-(h-s)(h-s+1)
=s(2h-s+1),
}
\tag{3}
$$

then all bracket factors in (2) are strictly positive. The ambient multiplicity form $G_T$ is therefore negative definite, and its restriction to the actual $E_T$ is nondegenerate.

**Reduced normal theorem.** In the nonprimitive range $h>s+1$, every actual spin-$T$ kernel multiplicity satisfying (3) has nondegenerate reduced spin-two self-normal.

At equality in (3), all entries except the lowest-parameter coordinate remain strictly negative. The restricted radical is then exactly the actual intersection of $E_T$ with that coordinate line. No dimension or vanishing of that intersection is asserted here.

## Primitive range and the exact surviving radical

Now let $h=s+1=m$. The lowest parameter is the canonical $R_1$, with vector coefficient zero. Every other parameter has spin at least three and strictly negative vector coefficient. If

$$
\boxed{T(T+1)>H-12,}
\tag{4}
$$

then (2) is strictly negative on every noncanonical parameter coordinate and zero precisely on the canonical coordinate, when that coordinate is present.

For a real diagonal negative-semidefinite form whose radical is a coordinate subspace, restriction to any real subspace has radical exactly its intersection with the ambient radical. Therefore the actual reduced self-normal radical is

$$
\operatorname{rad}(G_T|_{E_T})
=E_T\cap(R_h\otimes R_1)_T.
\tag{5}
$$

The complete primitive canonical-intersection theorem identifies the right side, with its antisymmetric lift retained, as the multiplicity line of $R_{h+1}$ and no other total spin. Consequently

$$
\boxed{
\operatorname{rad}(G_T|_{E_T})=
\begin{cases}
\mathbb C,&T=h+1,\\
0,&T\ne h+1,
\end{cases}
\qquad T(T+1)>H-12.
}
\tag{6}
$$

The line in (6) denotes the kernel multiplicity; restoring its representation gives the full canonical $R_{h+1}$. It is already known to have an actual antisymmetric Pfaffian-gradient lift. No new full-net persistence follows from its vanishing first relative normal.

## Exact limit of the conclusion

A reduced multiplicity form is distinct from the full spin-$T$ operator. When $T\ne3$, the retained quadrupole theorem supplies an actual relative direction with invertible spin factor, so a nondegenerate reduced form above yields an invertible self block in that direction. The exceptional spin three remains explicit; a nonzero reduced coefficient alone cannot repair its full self block by a spin-two direction.

Moreover, a single actual direction acts on the entire matched kernel. Couplings between different kernel spins with separation at most two remain present unless a further gap theorem or complete joint argument controls them. Equations (3) and (6) therefore establish a precise high-spin self-normal result, not an unrestricted generic-injection theorem.

The remaining label-two normal problem is confined more sharply to the lower-spin multiplicity forms, the canonical primitive line, and the actual inter-spin blocks. The original RC statement also retains its other body labels, eta action, corrected transfers, and all-dimension propagation.
