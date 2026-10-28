# Finite remainder control and the projected transfer recurrence

Date: 2026-10-28. Status: the explicit remainder factorization, finite pairing, and full-domain recurrence below are proved; independent review pending. The remaining closure terms have not been eliminated, so no all-block rank theorem is claimed.

This note uses the accepted full remainder determinant in [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md) and the exact finite projector in [gaudin-screening-projection.md](gaudin-screening-projection.md). Every remainder modulo $F_S$ is retained. The formulas apply to the full test space $\ker\mathcal D_p$, including degrees beyond the bounded rectangle.

## The complete overflow matrix

Put $n=p-1$, $N=3p-1$, and work over

$$
G=\mathcal G_n
=\mathbb C[Y]^{S_n}/(h_{2p+1}(Y),\ldots,h_N(Y)).
$$

Retain the actual complementary characteristic polynomial

$$
F_S(v)=\sum_{j=0}^{2p}h_j(Y)v^{2p-j},
\qquad F_Y(v)=\sum_{j=0}^{n}(-1)^je_j(Y)v^{n-j},
\qquad F_YF_S=v^N.
\tag{1}
$$

All $h_j,e_j$ below are evaluated in $Y$, with negative indices interpreted as zero. For $0\le s\le n-1$, the quotient in monic division of $v^{2p+s}$ by $F_S$ is

$$
Q_s(v)=\sum_{j=0}^{s}(-1)^je_jv^{s-j}.
$$

Consequently its full remainder is

$$
\boxed{
v^{2p+s}\bmod F_S
=\sum_{r=0}^{2p-1}\left(
\sum_{j=s+1}^{n}(-1)^je_jh_{2p+s-j-r}
\right)v^r.
}
\tag{2}
$$

Indeed, the coefficient of $v^r$ in $v^{2p+s}-F_SQ_s$ is $-\sum_{j=0}^{s}(-1)^je_jh_{2p+s-j-r}$. The full elementary/complete convolution is zero at the positive index in question, leaving (2). Also $v^N\bmod F_S=0$ by (1).

Define the $2p\times n$ matrix $\mathsf H$ by the coefficients in (2). It has the exact factorization

$$
\boxed{
\mathsf H_{r,s}
=\sum_{\ell=0}^{n-1}
h_{2p-1-r-\ell}\,\mathsf E_{\ell,s},
\qquad
\mathsf E_{\ell,s}=
\begin{cases}
(-1)^{s+\ell+1}e_{s+\ell+1},&s+\ell+1\le n,\\
0,&s+\ell+1>n.
\end{cases}
}
\tag{3}
$$

Thus the $s$-th overflow column belongs coefficientwise to the ideal $(e_{s+1},\ldots,e_n)$. At the final nonzero overflow,

$$
v^{N-1}\bmod F_S
=(-1)^ne_n\sum_{r=0}^{2p-1}h_{2p-1-r}v^r.
\tag{4}
$$

These are explicit all-width correction formulas, not just a Cayley–Hamilton existence statement.

In the actual determinant, $A(v)=F_Y(v)(1+uv)$ has degree $p$, so its columns $v^jA$, $0\le j<p$, have degree at most $2p-1$ and never overflow. If $B(v)=Q(v)(1-cuv)$ and $b_m=[v^m]B$, define

$$
(\mathsf B_{\mathrm{low}})_{r,j}=b_{r-j},
\qquad
(\mathsf B_{\mathrm{high}})_{s,j}=b_{2p+s-j},
$$

for $0\le r<2p$, $0\le s<n$, $0\le j<p$. Then the full reduced second block is exactly

$$
\boxed{\mathsf B_{\mathrm{red}}
=\mathsf B_{\mathrm{low}}+\mathsf H\mathsf B_{\mathrm{high}}.}
\tag{5}
$$

The possible coefficient of $v^N$ contributes zero. Equations (2)--(5) retain every correction in the accepted beta-integral determinant for every pure symmetric tensor $P_Q(X)=\prod_iQ(x_i)$, $\deg Q\le2p-1$, and hence for the whole source after polarization.

## A finite companion pairing

Let

$$
\mathscr A_Y=G[v]/(F_S(v)),
\qquad T:\mathscr A_Y\to\mathscr A_Y,
\quad T(f)=vf.
$$

This is free of rank $2p$ over $G$, and $T^N=0$. The actual determinant is the top exterior coefficient of the two $p$-vectors

$$
\bigwedge_{j=0}^{p-1}T^jF_Y(T)(1+uT)1,
\qquad
\bigwedge_{j=0}^{p-1}T^jQ(T)(1-cuT)1.
\tag{6}
$$

Thus the remainder problem is represented by fixed finite matrices over the actual Grassmannian ring, rather than by extending scalar moments beyond their range.

There is a perfect Frobenius pairing on this companion algebra:

$$
(f,g)_Y=\ell_Y(fg),\qquad
\ell_Y(f)=[v^{2p-1}](f\bmod F_S).
$$

Its moments are particularly short:

$$
\boxed{
\ell_Y(v^m)=
\begin{cases}
(-1)^{m-2p+1}e_{m-2p+1}(Y),&2p-1\le m\le N-1,\\
0,&m<2p-1\text{ or }m\ge N.
\end{cases}
}
\tag{7}
$$

For a monic characteristic polynomial, the coefficient functional has generating moments $h_j(S)$. Here $\sum_jh_j(S)t^j=1/\sum_{j=0}^{2p}h_j(Y)t^j=\sum_{j=0}^n(-1)^je_j(Y)t^j$ in $G$, which proves (7). In the basis $1,v,\ldots,v^{2p-1}$ the Gram matrix has antidiagonal entries one and entries below that antidiagonal zero, so its determinant is a nonzero constant. Multiplication by $T$ is self-adjoint for this form.

This pairing is non-diagonal and perfect, but is not a positive Hermitian form. At $Y=0$ it is the antidiagonal pairing, with isotropic basis vectors. Its role here is to retain the exact finite remainders and adjoints; perfection alone does not decide the compressed determinant.

## The full transfer identity

Let $\mathfrak B_h$ denote the actual full operator $\mathfrak B_p$ from the accepted remainder formula. More generally, let $\mathfrak B_{\varphi h}$ denote the same full divided symmetrization with the inserted coefficient on the $p$-subset $I$ changed from $h_I$ to $\varphi(a_I)h_I$. This defines an auxiliary coupled family; the original map is always $\varphi=1$.

Before taking coinvariants the split complement is $S=I\sqcup K$, where $P$ is evaluated on $K$ and the inserted coefficient on $I$. After taking coinvariants,

$$
p_m(K)=-p_m(Y)-p_m(I)\qquad(m\ge1).
$$

Multiplying the exact divided-symmetrization summand by this identity proves

$$
\boxed{
\mathfrak B_h(p_mP)
=-p_m(Y)\mathfrak B_hP
-\mathfrak B_{p_mh}P.
}
\tag{8}
$$

All mod-$F_S$ corrections remain present in both operators. A full Schur version follows from the symmetric-function antipode and the addition formula:

$$
\boxed{
\mathfrak B_h(s_\lambda P)
=(-1)^{|\lambda|}
\sum_{\mu\subseteq\lambda'}
s_{\lambda'/\mu}(Y)\,
\mathfrak B_{s_\mu h}P.
}
\tag{9}
$$

The inserted power-sum coefficient has a literal current interpretation. In coinvariants the positive total power sums vanish, so $H_mh=-2p_m(a_I)h_I$ on the selected-subset coefficient. Hence $\mathfrak B_{p_mh}=-\mathfrak B_{H_mh}/2$. The extra channel in (8) is part of the actual current orbit of $h$, not a free replacement coefficient.

The companion model realizes these insertions by commuting operators on $\Lambda^p\mathscr A_Y$:

$$
\mathsf P_m(T)=\sum_{a=1}^{p}
I\wedge\cdots\wedge T^m\wedge\cdots\wedge I.
$$

Their adjoint for the top-exterior pairing is $\operatorname{tr}(T^m)I-\mathsf P_m(T)$. Newton's identities in (1) give $\operatorname{tr}(T^m)=-p_m(Y)$. This recovers (8) directly from (6). The matrices have the fixed size $\binom{2p}{p}$, and $T^m=0$ for $m\ge N$. Thus the coupled transfer identity has a finite coefficient-dependent realization in every degree.

## Keeping the screening correction

Use the actual finite operators

$$
\mathcal D=\mathcal D_p,\qquad
\mathcal V=\mathcal V_p,\qquad
\mathcal Q=\mathcal D\mathcal V,
\qquad
\Pi=I-\mathcal V\mathcal Q^{-1}\mathcal D.
$$

The inverse $\mathcal Q^{-1}$ is the explicit polynomial in $\mathcal Q$ from the accepted screening note, with its nonzero eigenvalues $(p-j)(2p-j)$. Thus this step introduces no rank assumption about $\mathfrak B_h$.

For a selected-root polynomial $P$ define the shifted coefficient operation

$$
\mathcal D_{[p-m]}P(Y)
=\sum_{j\ge0}(-1)^je_j(Y^{[2]})
[x^{p-m+j}]P(Y,x).
$$

Plethystic addition of the last root gives the exact commutator

$$
\mathcal D(p_mP)
=p_m(Y)\mathcal DP+\mathcal D_{[p-m]}P.
\tag{10}
$$

In particular, on the full test space $P\in\ker\mathcal D$, define the projected multiplication $\mathcal L_mP=\Pi(p_mP)$. Combining (8) and (10) gives the actual projected recurrence

$$
\boxed{
\mathfrak B_h\mathcal L_mP
=-p_m(Y)\mathfrak B_hP
-\mathfrak B_{p_mh}P
-\mathfrak B_h\mathcal V\mathcal Q^{-1}
\mathcal D_{[p-m]}P,
\qquad P\in\ker\mathcal D.
}
\tag{11}
$$

This formula retains the full source, every remainder in (5), and the canonical screening correction. For finite quotient classes, the shifted mode in (10) is interpreted through the displayed commutator; it is therefore independent of a representative wherever (10) is used.

Equation (11) is a coupled operator recurrence, not an ordinary multiplication intertwiner. On a hypothetical kernel element of the actual map, its precise remaining term is

$$
\boxed{
\mathfrak B_h\mathcal L_mP
=-\left(
\mathfrak B_{p_mh}
+\mathfrak B_h\mathcal V\mathcal Q^{-1}\mathcal D_{[p-m]}
\right)P
\qquad(P\in\ker\mathcal D\cap\ker\mathfrak B_h).
}
\tag{12}
$$

Thus kernel preservation under the projected power-sum action would require cancellation of these two specified terms. Neither term can be dropped because the other arises from the finite primitive projection.

## Remaining rank boundary

The full remainder matrix has been reduced to the explicit update (5), and the actual map satisfies the full-domain recurrences (8)--(12). These give a finite operator system retaining all constant blocks; they do not establish the cancellation in (12), nor an irreducibility property that would turn it into a rank theorem.

The natural companion pairing (7) controls the exact algebraic adjoints but supplies no positivity by itself. A successful signed-form argument would still have to incorporate the inserted coefficient $h$, the beta integration, and the projection $\Pi$ without discarding their correlated terms.

No nonzero kernel or all-degree injectivity theorem has been obtained. The determinant scalar and universal RC remain unresolved. No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit was used.
