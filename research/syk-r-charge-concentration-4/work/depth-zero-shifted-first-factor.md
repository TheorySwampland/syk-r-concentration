# Uniform injection for the shifted depth-zero first factor

Date: 2026-11-01. Status: the injection theorem below has a complete elementary derivation by two neighboring coupling branches. It includes the fusion anchor $a=h-c$ and the actual matched map $a=0$. The artificial scalar shift is an algebraic device, not an actual alternating-net deformation.

The [entry](../ENTRY.md) was reread in full. The complete depth-zero body model is the one in [depth-zero-next-embedding.md](depth-zero-next-embedding.md). The row-coupling approach arose in the concurrent first-factor Casimir calculation. No finite physical-parameter instance, numerical rank certificate, or independent review is used.

## Complete map and range

Let $c\ge2$, $h\ge2c-1$, and $n=2h$. Use an auxiliary spinor $A=(a_0,a_1)$, old body spinor $E=(e_0,e_1)$, and new body spinor $U=(u_0,u_1)$. The shift parameter is denoted $z$ to distinguish it from the auxiliary coordinates. Put

$$
D=U\cdot\partial_E,\qquad
\Delta_{AE}=\partial_{a_0}\partial_{e_1}
-\partial_{a_1}\partial_{e_0},
\qquad p_A=[UA].
$$

The actual matched map and its scalar shift are

$$
\Omega=hD+p_A\Delta_{AE},
\qquad
\boxed{\Omega_z=\Omega-zD=(h-z)D+p_A\Delta_{AE}.}
\tag{1}
$$

The first equality is the literal differential form of $xF-yH-z_{\rm body}E$ in the established body model. In particular the sign of the determinant differential is fixed as displayed.

**Theorem.** For every real $z$ with $0\le z\le h-c$, the full critical map

$$
\boxed{
\Omega_z:
\operatorname{Sym}^{n}A\otimes
\operatorname{Sym}^{c+1}E\otimes
\operatorname{Sym}^{c-1}U
\longrightarrow
\operatorname{Sym}^{n}A\otimes
\operatorname{Sym}^{c}E\otimes
\operatorname{Sym}^{c}U
\quad\hbox{is injective}.}
\tag{2}
$$

No body spin is omitted.

## The two local coupling branches

For this subsection put $p=c+1$ and couple $A,E$ first. Their spin-$K_j$ highest vector is

$$
f_j=[AE]^j a_0^{n-j}e_0^{p-j},
\qquad
K_j=\frac{n+p}{2}-j,
\qquad0\le j\le p.
\tag{3}
$$

Regard the new $U$ factor in (1) temporarily as a separate spinor $U'$, before multiplying it into the existing $\operatorname{Sym}^{c-1}U$. Since $\Omega_z$ is equivariant, the only target intermediate spins are $K_j-\tfrac12$ and $K_j+\tfrac12$, corresponding to contraction indices $j$ and $j-1$ in $\operatorname{Sym}^nA\otimes\operatorname{Sym}^{p-1}E$.

Write $m_j=2K_j=n+p-2j$. In the lower-spin branch use the highest vector

$$
g_j=[AE]^j a_0^{n-j}e_0^{p-1-j}.
$$

In the upper-spin branch use $g_{j-1}$ and the highest vector

$$
H_j=g_{j-1}u'_1
-\frac{F_{AE}g_{j-1}}{m_j+1}u'_0,
\qquad
F_{AE}=a_1\partial_{a_0}+e_1\partial_{e_0}.
\tag{4}
$$

The absent endpoint branches are omitted. Direct determinant differentiation gives

$$
\Delta_{AE}f_j=j(n+p-j+1)
[AE]^{j-1}a_0^{n-j}e_0^{p-j}.
\tag{5}
$$

Also,

$$
p_A[AE]^{j-1}a_0^{n-j}e_0^{p-j}
=-H_j-\frac{p-j}{m_j+1}g_j u'_0.
\tag{6}
$$

Substituting (5) and (6) into (1) gives the complete two-branch formula

$$
\boxed{
\Omega_zf_j=\alpha_j g_j u'_0+\beta_jH_j,
}
\tag{7}
$$

where

$$
\boxed{
\begin{aligned}
\alpha_j&=
\frac{(p-j)(h-z-j)(n+p+1-j)}{n+p-2j+1},\\
\beta_j&=-j(h+z+p-j+1).
\end{aligned}}
\tag{8}
$$

At $j=0$ the upper branch is absent and $\beta_0=0$; at $j=p$ the lower branch is absent and $\alpha_p=0$. All denominators in (8) are positive in the stated range.

## Coupling to the existing new spinor

Let $q=c-1$ and fix the total diagonal spin

$$
t=h+c-d,\qquad0\le d\le2c.
$$

In the source, the allowed intermediate indices are

$$
\max(0,d-c+1)\le j\le\min(c+1,d),
\tag{9}
$$

and in the target they are

$$
\max(0,d-c)\le j'\le\min(c,d).
\tag{10}
$$

These are the full Clebsch--Gordan intervals. The inequality $n\ge2c$ ensures that the larger intermediate spin never truncates the indicated smaller-spin interval.

For a source index $j$, put $\ell=d-j$. Model its intermediate spin by an abstract spinor $P=(p_0,p_1)$ of degree $m_j$. Its coupling to $U$ has the highest polynomial

$$
[PU]^\ell p_0^{m_j-\ell}u_0^{q-\ell}.
\tag{11}
$$

The normalized local lower-spin branch in (7) is the polarization map

$$
f(P)\longmapsto \frac1{m_j}
(U'\cdot\partial_P)f(P).
$$

After multiplying $U'$ into the existing $U$ row, this acts on (11) with the nonzero coefficient

$$
\frac{m_j-\ell}{m_j}.
\tag{12}
$$

Indeed $U\cdot\partial_P$ kills the bracket $[PU]$ and differentiates $p_0^{m_j-\ell}$ only. The upper-spin branch is multiplication by $[PU']$. After the same row multiplication it takes (11) to

$$
[PU]^{\ell+1}p_0^{m_j-\ell}u_0^{q-\ell}
$$

with coefficient one. Thus the full fixed-$t$ matrix has only the two bands

$$
\boxed{
j\longmapsto j:
\ \alpha_j\frac{m_j-\ell}{m_j},
\qquad
j\longmapsto j-1:
\ \beta_j.
}
\tag{13}
$$

Here $m_j-\ell\ge n-2c>0$ in the physical range, so the additional polarization factor is never zero.

## A nonzero maximal minor in every spin

If $d<c$, the source and target intervals are both $0,\ldots,d$. The matrix (13) is triangular with diagonal given by its $j\mapsto j$ band. For every such index, $j\le c-1$ and

$$
h-z-j\ge c-j>0.
$$

Every factor in that diagonal is nonzero.

If $d=c$, the source indices are $1,\ldots,c$ and the target indices are $0,\ldots,c$. Retain the target rows $0,\ldots,c-1$. The resulting square matrix is triangular with diagonal given by the $j\mapsto j-1$ band.

If $d>c$, the source interval is $d-c+1,\ldots,c+1$ and the target interval is $d-c,\ldots,c$. The entire matrix is square and triangular with the same $j\mapsto j-1$ diagonal.

In both latter cases, every source index satisfies $j\ge1$ and

$$
h+z+p-j+1\ge h+z+1>0,
$$

so $\beta_j\ne0$. We have therefore exhibited a nonzero maximal minor on every total-spin multiplicity space. This proves (2).

## Consequence and limitation

The next map is surjective by the same complete transpose or row-swap adjoint argument as for the actual first factor. In particular the shifted next kernel has the constant expected dimension throughout $0\le z\le h-c$, including the anchor $z=h-c$.

This constant first-factor rank does not by itself continue a crossed-radical vector: for fixed finite auxiliary spin, the crossed roots move with $z$ while the admissible total Casimir values remain discrete. The actual product kernel can disappear between parameter values. A lift-parity continuation still requires an explicit invariant coordinate identity or a justified formal highest-weight family.
