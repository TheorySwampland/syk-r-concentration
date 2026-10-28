# A codimension bound for the actual quadratic Cartan obstruction

Date: 2026-10-28. Status: the fixed-source codimension bound, the simultaneous evaluated-rank consequence, and generic global-section vanishing for $\dim K_1\le2s$ are proved below. These are new derivations and have not received a separate independent review. The full unrestricted pencil case and universal RC remain unresolved.

The unit [entry](../ENTRY.md) was reread in full. The proof uses the actual omitted-coefficient exterior multiplication, the fixed shared base, and the unique actual transport. No finite $(q,N)$ enumeration or numerical rank certificate is used. Previously completed proofs are used as inputs, without re-review.

## Fixed actual source and differential

Put $p=2s\ge4$, $\dim W=3p+2$, and

$$
\mathcal E=\Lambda^{p-1}W\oplus(\Lambda^pW)^{\oplus2}
\oplus\Lambda^{p+1}W.
$$

Fix the actual generic base and two first layers on the common nonempty open supporting the results cited below. Let $K=K_1$, and let

$$
Z_{\mathrm{inv}}=
\bigcap_{\sigma\in\mathcal E}\ker E_\sigma\subseteq K
$$

be the fixed subspace invisible to every corrected first free response. The coefficient field of the fixed base and first layers is denoted by $\mathbf k$. All linear maps below are over this field, and all statements remain valid after extending it.

For $k=xu_0+yu_1\in Z_{\mathrm{inv}}$, let $T_k:\mathcal A\to P$ be its unique actual coefficient transport. In one consistent sign convention,

$$
J T_k(\theta)=(F_\theta u_0,F_\theta u_1).
$$

Write

$$
R_0=\Lambda W/(D,a_0,b_0,c_0,d_0),
\qquad
\mathcal C=
\frac{W^*\otimes(R_0)_{2p-1}}
{v(R_0)_{2p-2}}.
$$

Its quadratic Cartan potential is

$$
\mathcal P_k(\tau)
=\left[\sum_g\tau_gT_{k,g}(v\tau)\right]\in\mathcal C.
\tag{1}
$$

The map is quadratic in the actual omitted tuple $\tau$ and linear in the one fixed source $k$. The harmless global sign relating (1) to the exact second-obstruction convention does not affect its zero locus.

Multiplication by the universal vector gives a well-defined linear map

$$
\delta:\mathcal C\longrightarrow
\operatorname{Sym}^2W^*\otimes(R_0)_{2p},
\qquad [Y(v)]\longmapsto vY(v),
$$

because $v(v\beta)=0$. Define the vector-valued quadratic polynomial

$$
Q_{k,v}(\tau)
=(\delta\mathcal P_k(\tau))(v)
=F_{v\tau}T_k(v\tau).
\tag{2}
$$

The key actual constraint is that, for each fixed $v$, (2) depends on $\tau$ only through

$$
\rho_v:\mathcal E\longrightarrow\mathcal A,
\qquad \rho_v(\tau)=v\tau.
\tag{3}
$$

This dependence is retained after the actual base quotient, since the right side of (2) is literally the multiplication response of $\rho_v(\tau)$ and its same fixed linear transport.

The completed combination of [Cartan product factorization](cartan-product-factorization.md), [critical product derivation classification](critical-product-derivation.md), and [actual derivation closure](global-section-derivation-closure.md) supplies the uniform fixed-cycle exclusion

$$
\boxed{
Q_{k,v}(\tau)=0\text{ for every }v,\tau
\quad\Longrightarrow\quad k=0
\quad(k\in Z_{\mathrm{inv}}).
}
\tag{4}
$$

The product-factorization argument uses this weaker cycle identity already; it does not require that the Cartan potential itself vanish. This distinction is essential for the proof below.

## A small conormal space cannot annihilate a generic vector

For $0\ne v\in W$,

$$
\ker\rho_v=\bigoplus_g v\Lambda^{a_g-2}W,
\qquad (a_g)=(p,p+1,p+1,p+2).
$$

Under the natural exterior dualities, its annihilator is

$$
\operatorname{ann}(\ker\rho_v)
=\{\ell=(\ell_g)\in\mathcal E^*: \iota_v\ell_g=0
\text{ for every }g\}.
\tag{5}
$$

**Lemma.** If $N_0\subseteq\mathcal E^*$ is a linear subspace with $\dim N_0\le p-1$, then

$$
\boxed{N_0\cap\operatorname{ann}(\ker\rho_v)=0
\quad\text{for generic }v\in W.}
\tag{6}
$$

**Proof.** A nonzero exterior $j$-form has contraction rank at least $j$: after quotienting by its contraction kernel it is still a nonzero $j$-form, so that quotient has dimension at least $j$. Every nonzero $\ell\in\mathcal E^*$ has a nonzero component of degree at least $p-1$. Thus

$$
\dim\{v:\iota_v\ell_g=0\text{ for every }g\}
\le\dim W-(p-1).
$$

Incidence over $\mathbb P(N_0)$ bounds the union of these vector annihilators by dimension

$$
(\dim N_0-1)+\dim W-(p-1)
=\dim W+\dim N_0-p
\le\dim W-1.
$$

Its projective incidence projection is closed, so a generic vector lies outside it. The assertion is trivial when $N_0=0$. $\square$

## Uniform zero-locus codimension

**Theorem.** For every nonzero fixed $k\in Z_{\mathrm{inv}}$, on the same actual coefficient open,

$$
\boxed{
\operatorname{codim}_{\mathcal E}
\{\tau:\mathcal P_k(\tau)=0\}\ge p=2s.
}
\tag{7}
$$

This is a codimension statement for the evaluated actual quadratic potential, not merely collective nonvanishing of its coefficients.

**Proof.** Work over an algebraic closure of the fixed coefficient field. Suppose an irreducible component $X$ of the zero locus has codimension $c\le p-1$. At a smooth point $\tau\in X$, its conormal space $N^*_{\tau}X\subseteq\mathcal E^*$ has dimension $c$.

For every fixed $v$, all scalar coordinates of $Q_{k,v}$ vanish on $X$, because $\mathcal P_k$ vanishes there. Their differentials at $\tau$ therefore lie in $N^*_{\tau}X$. By (2)--(3), those same differentials annihilate $\ker\rho_v$. The lemma gives

$$
dQ_{k,v}|_{\tau}=0
\quad\text{for generic }v.
$$

The differential is polynomial in $v$, so it is zero for every $v$. This holds at every smooth point of $X$, hence on a dense subset of $X$.

Each $Q_{k,v}$ is homogeneous quadratic in $\tau$, so its differential is linear in $\tau$. Let $R\subseteq\mathcal E$ be the intersection of the kernels of all these linear differential maps, over every $v$ and every scalar target coordinate. The previous paragraph gives

$$
X\subseteq R,
\qquad \operatorname{codim}R\le c.
\tag{8}
$$

Equivalently, $R$ is a common radical for the symmetric bilinear forms associated with all $Q_{k,v}$. Consequently, at every point of $\mathcal E$, every scalar differential of $Q_{k,v}$ lies in $R^{\perp}$. It also lies in $\operatorname{ann}(\ker\rho_v)$ by the same factorization (3).

Apply the lemma again, now to the fixed space $R^{\perp}$ of dimension at most $c\le p-1$. For generic $v$, these two spaces have zero intersection. Thus $dQ_{k,v}$ vanishes identically as a linear map in $\tau$. Homogeneous quadraticity then gives $Q_{k,v}=0$. Polynomial dependence on $v$ gives this identity for every $v$.

This contradicts the fixed-cycle exclusion (4) for $k\ne0$. Therefore no component $X$ of codimension at most $p-1$ exists, proving (7). $\square$

The argument uses the actual fiber invariance $\tau\mapsto v\tau$ twice. A general quadratic matrix family has no such constraint, and neither collective faithfulness nor a generic-matrix dimension count would give (7).

## Simultaneous evaluation on a fixed invisible subspace

Let $Z\subseteq Z_{\mathrm{inv}}$ be any fixed subspace, of dimension $z$. Consider the actual evaluated linear map

$$
\mathcal P_{\tau}:Z\longrightarrow\mathcal C,
\qquad k\longmapsto\mathcal P_k(\tau).
$$

**Corollary.** For generic actual omitted coefficients,

$$
\boxed{\operatorname{rank}(\mathcal P_{\tau}|_Z)
\ge\min\{z,p\}.}
\tag{9}
$$

In particular it is injective whenever $z\le p$.

**Proof.** The projective source incidence

$$
\mathfrak I=
\{([k],\tau)\in\mathbb P(Z)\times\mathcal E:
\mathcal P_k(\tau)=0\}
$$

has dimension at most $z-1+\dim\mathcal E-p$ by (7). If it does not dominate $\mathcal E$, the generic evaluated map is injective. If it dominates and has generic rank $r$, its generic fiber has dimension $z-r-1$, so

$$
\dim\mathcal E+z-r-1
\le\dim\mathcal E+z-p-1,
$$

and $r\ge p$. The source projectivization also makes its projection closed. These alternatives prove (9). $\square$

The same bound applies to the full second obstruction on a fixed first-compatible subspace. Its homogeneous quadratic part is (1), while its other terms have smaller degree. A nonzero maximal minor of (1) is the highest homogeneous part of the corresponding minor of the full matrix, so it cannot be canceled by those lower-degree terms.

As a weaker consequence, every nonzero column $\mathcal P_k$ has no nonconstant common scalar polynomial factor: such a factor would produce a codimension-one component, contrary to (7). This also rules out a generically rank-one quadratic family on any fixed invisible subspace of dimension at least two.

## Global vanishing through $2s$ linear generators

Let

$$
h=\dim K_1,
\qquad
\Phi_\tau=c+E_\tau:K_1\longrightarrow V,
\qquad
r=\operatorname{rank}_{\mathrm{gen}}\Phi_\tau.
$$

The [constant-first-kernel lemma](global-section-two-generator.md) states that if $r<p$, then on the maximal-rank open

$$
\ker\Phi_\tau=Z_c
=\ker c\cap\bigcap_{\sigma}\ker E_\sigma,
\qquad \dim Z_c=h-r.
\tag{10}
$$

This uses the actual positive first-response rank floor $p$ from [joint-column separation](joint-column-separation.md). In particular $Z_c$ is fixed and lies in $Z_{\mathrm{inv}}$; the second-compatible kernel is still allowed to move inside it.

**Theorem.** If the generic actual pencil satisfies

$$
\boxed{\dim K_1\le p=2s,}
\tag{11}
$$

then generic actual omitted coefficients have

$$
\boxed{H^0(\mathbb P(U),\mathcal K(1))=0.}
\tag{12}
$$

**Proof.** If $r=h$, the first obstruction is already injective. Otherwise $r\le h-1<p$, so (10) identifies the complete first-compatible kernel with the fixed $Z_c$. Its dimension is at most $h\le p$. By (9), the quadratic part of the second obstruction is generically injective on $Z_c$. The highest-minor argument just given makes the full second obstruction generically injective there as well.

The exact [second-jet criterion](second-jet-compatibility.md) identifies its remaining kernel with the global section space and retains the unique common source corrections. This proves (12). All maps used here are the actual ones with the fixed shared base, and the resulting injectivity conditions are nonempty Zariski opens in the full actual coefficient family. $\square$

More generally, if $r<p$ then generic global sections have dimension at most

$$
\boxed{\max\{0,h-r-p\}.}
\tag{13}
$$

Indeed, (9) removes at least $\min\{h-r,p\}$ dimensions from the fixed first-compatible space, and restriction to the reference line is injective.

There is also an unconditional generic bound, without a restriction on the first-obstruction rank:

$$
\boxed{
\dim H^0(\mathbb P(U),\mathcal K(1))
\le\max\{0,h-p\}.
}
\tag{14}
$$

If $r\ge p$, first compatibility alone bounds the global dimension by $h-r\le h-p$. If $r<p$, (13) is at least as strong as (14). Thus the two actual obstruction stages together remove at least $p$ dimensions whenever the line-kernel dimension is at least $p$.

## Remaining branch

A surviving generic global-section branch must therefore have $h\ge p+1=2s+1$. When $h=p+1$, its first rank must be $r=p$: if $r<p$, then $h-r\le p$ whenever $r\ge1$, and (9)--(10) exclude it; rank zero is excluded by the [coefficient-plane theorem](global-section-pencil-bundle.md) for $K_1\ne0$.

Thus the first remaining size is a pencil with $p+1$ linear generators whose first obstruction has generic rank $p$ and a moving one-dimensional kernel. The present conormal argument controls the quadratic obstruction on fixed invisible source subspaces; it does not make that new first-compatible line fixed. No unrestricted global-section or RC theorem is claimed.
