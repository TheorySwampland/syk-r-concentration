# Secondary kernel second variation

Date: 2026-10-25. Author: Lacia research team. Status: structural deduction, awaiting independent review. The generic minimal-secondary-kernel assertion remains open.

The unit [entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. This note strengthens the first-variation identities in [the secondary-kernel note](secondary-kernel-incidence.md). The [output factor theorem](shifted-odd-row-factor-exclusion.md) can be imposed on the same generic open for $q\ge15$.

## Actual symmetric linearization

Let $q\ge7$ be odd, let $N=3q-3$, put $E=\Lambda W$ with $\dim W=N$, and fix a volume functional $\int:E^N\to\mathbb C$. Use the actual spaces

$$
\begin{aligned}
C&=E^{q-4},& D&=E^{q+1},& V&=C\oplus D,\\
\mathcal P&=E^q\oplus E^{q-5}.&&&&
\end{aligned}
\tag{1}
$$

A coefficient $p=(\eta,H)\in\mathcal P$ defines a symmetric bilinear form on $V$ by

$$
S_p\bigl((c,d),(c',d')\bigr)
=\int\bigl(Hdd'-\eta cd'-\eta c'd\bigr).
\tag{2}
$$

The assignment $p\mapsto S_p$ is linear in the actual exterior coefficients. Its radical consists exactly of pairs satisfying

$$
Hd=\eta c,\qquad \eta d=0.
\tag{3}
$$

On the nonempty open where $H:D\to E^{2q-4}$ is an isomorphism, this radical is the graph of $H^{-1}\eta$ on $\ker(\eta H^{-1}\eta)$. Put

$$
\begin{aligned}
A&=\dim D=\binom N{q+1},&
B&=\dim C=\binom N{q-4},\\
U&=\binom Nq,&
P&=\binom N{q-5}.
\end{aligned}
\tag{4}
$$

If the generic secondary corank is $r$, then

$$
\rho:=\operatorname{rank}S_p=A+B-r.
\tag{5}
$$

The actual forced pairs $(Hv,\eta v)$ give $r\ge N$. All conclusions below concern a point $p_0$ on the maximum-rank open of this full actual family. That open meets the middle-isomorphism open because both are nonempty opens in the same irreducible coefficient space.

## Schur identity

Let $R=\ker S_{p_0}$, and choose $V=Q\oplus R$ so that $S_{p_0}$ restricts to a nondegenerate symmetric form $G$ on $Q$. Thus $\dim Q=\rho$. For a coefficient direction $a\in\mathcal P$, maximality of the rank forces the block decomposition

$$
S_{p_0}=\begin{pmatrix}G&0\\0&0\end{pmatrix},
\qquad
S_a=\begin{pmatrix}C_a&B_a\\B_a^t&0\end{pmatrix}.
\tag{6}
$$

The zero lower-right block is the first variation. For a formal coefficient displacement $x$, let $B(x)$ and $C(x)$ denote the corresponding linear combinations of these blocks. Since $G+C(x)$ is formally invertible and the rank never exceeds $\rho$, its Schur complement vanishes identically:

$$
\boxed{B(x)^t\bigl(G+C(x)\bigr)^{-1}B(x)=0.}
\tag{7}
$$

In particular, every homogeneous term in its formal expansion is zero. For one fixed direction $a$ this gives

$$
\boxed{
B_a^tG^{-1}(C_aG^{-1})^jB_a=0
\qquad(j\ge0).
}
\tag{8}
$$

These are actual coefficient identities, not identities for an independently chosen matrix model. The general bounded-rank normal form behind (8) is also described in Lemma 4.4 of [Huang and Landsberg, *On linear spaces of matrices of bounded rank*](https://people.tamu.edu/~jml/HLLbnddrk5-22-25.pdf); the argument above proves the needed symmetric specialization directly.

## Alternating mixed tensor

The degree-two term of (7), polarized in coefficient directions $a,b$, is

$$
B_a^tG^{-1}B_b+B_b^tG^{-1}B_a=0.
\tag{9}
$$

For $z,w\in R$, define

$$
\mathcal F(a,b;z,w)
=(B_az)^tG^{-1}(B_bw).
\tag{10}
$$

Equation (9) makes $\mathcal F$ alternating in $a,b$. Symmetry of $G^{-1}$ then makes it alternating in $z,w$ as well. In particular,

$$
\mathcal F\in\Lambda^2\mathcal P^*\otimes\Lambda^2R^*.
\tag{11}
$$

Consequently, for each fixed $z\in R$, the whole subspace

$$
I_z=\operatorname{span}\{G^{-1}B_az:a\in\mathcal P\}\subseteq Q
\tag{12}
$$

is totally isotropic for $G$. This gives the rank constraint

$$
\boxed{\dim I_z\le\left\lfloor\frac\rho2\right\rfloor.}
\tag{13}
$$

For different radical vectors one has the alternating relation (9), not unrestricted orthogonality of $I_z$ and $I_w$. Replacing (9) by that stronger assertion would be invalid.

## Coefficient syzygy bound

For a fixed radical pair $z=(c,d)$, consider the actual coefficient slice

$$
L_z:\mathcal P\longrightarrow V^*,\qquad a\longmapsto S_az.
\tag{14}
$$

Its kernel is precisely the vector space of actual coefficient pairs $(\theta,\Phi)$ satisfying

$$
\boxed{\theta d=0,\qquad \theta c=\Phi d.}
\tag{15}
$$

Since $S_az$ vanishes on $R$, its image identifies with $B_az\in Q^*$. Hence (13) is the following uniform necessary condition on every generic radical pair:

$$
\boxed{
\operatorname{rank}L_z\le
\left\lfloor\frac{A+B-r}{2}\right\rfloor.
}
\tag{16}
$$

Equivalently,

$$
\boxed{
\dim\ker L_z\ge
\left\lceil U+P-\frac{A+B-r}{2}\right\rceil.
}
\tag{17}
$$

The right side is large. The adjacent-binomial identities

$$
A=\frac{2q-3}{q+1}U,
\qquad
B=\frac{2q+2}{q-4}P,
\qquad
\frac PU=
\frac{(q-2)(q-3)(q-4)}{8(q+1)(4q^2-1)}
\tag{18}
$$

give the exact expression

$$
\boxed{
\dim\ker L_z\ge
\left\lceil
\frac{25(3q-2)}{8(4q^2-1)}\binom Nq+\frac r2
\right\rceil.
}
\tag{19}
$$

Its leading size is $75\binom Nq/(32q)+r/2$. Thus persistence of an extra radical requires far more than the given pair $(\eta,H)$ solving (15): it requires an exponentially large coefficient-syzygy space for the fixed source-output pair $(c,d)$.

The natural subspace $(cE^4,0)$ of (15) has dimension at most $\binom N4$, using $c^2=cd=0$. Another family comes from contraction. For every $v\in W^*$,

$$
(\theta,\Phi)=(\iota_vd,-\iota_vc)
\tag{20}
$$

satisfies (15): contraction of $d^2=0$ gives $(\iota_vd)d=0$, and contraction of $cd=0$ gives $(\iota_vc)d=c\iota_vd$. These explicit families alone do not account for the lower bound (19). No upper bound on all solutions of (15) is proved here.

## Jacobian formulation

The preceding rank condition has an intrinsic interpretation that avoids a choice of complement. Define the quadratic exterior map

$$
F:V\longrightarrow E^{2q-3}\oplus E^{2q+2},
\qquad
F(c,d)=(-cd,d^2/2).
\tag{21}
$$

The target is naturally $\mathcal P^*$ by exterior duality. Its differential is

$$
dF_{(c,d)}(a,b)=(-ad-cb,db).
\tag{22}
$$

Equations (2) and (22) give

$$
\langle(\theta,\Phi),dF_z(a,b)\rangle
=S_{(\theta,\Phi)}(z,(a,b)).
\tag{23}
$$

Thus $L_z=(dF_z)^*$, and (16) becomes

$$
\boxed{
\operatorname{rank}dF_z\le
\left\lfloor\frac{\dim V-r}{2}\right\rfloor
\quad\text{for every generic radical pair }z.
}
\tag{24}
$$

The first-variation equations place $z$ in the quadratic base locus $F^{-1}(0)$. The second variation places it in the further Jacobian rank locus (24). A square-zero extension of $\eta W$ need not satisfy this stronger condition. Large families of square-zero cycles therefore do not by themselves settle the secondary problem.

In particular, generic extra corank would imply a nonboundary pair in the rank locus

$$
\operatorname{rank}dF_z\le
\left\lfloor\frac{A+B-N-1}{2}\right\rfloor.
\tag{25}
$$

Excluding that actual incidence, while retaining (3), would prove minimality. This note does not provide the required lower bound on $\operatorname{rank}dF_z$ for every surviving factorless pair.

## Higher-order consequence

For one fixed coefficient direction $a$, set

$$
M_a=G^{-1}C_a,
\qquad
U_a=G^{-1}B_a.
\tag{26}
$$

The operator $M_a$ is self-adjoint for $G$. Equation (8) implies that the entire invariant span

$$
\mathcal W_a=
\operatorname{span}\{M_a^jU_a z:j\ge0,\ z\in R\}
\tag{27}
$$

is totally isotropic: the pairing of $M_a^iU_az$ with $M_a^jU_aw$ is the expression in (8) with exponent $i+j$. Hence

$$
\boxed{\dim\mathcal W_a\le\lfloor\rho/2\rfloor.}
\tag{28}
$$

Cayley--Hamilton makes powers through $\rho-1$ sufficient to generate this span. This all-order constraint is stronger than the $j=0$ condition for a single direction, but the moving forced radical already imposes nontrivial such constraints. No assertion that the compressed operators $M_a$ are generic self-adjoint matrices is justified by the actual coefficient family.

## Remaining target

The useful new obstruction is the large actual coefficient-syzygy space (19), equivalently the Jacobian rank condition (24). The first-variation product equations and factor exclusion remain necessary but do not bound this space. A next step must control the low-Jacobian-rank incidence of (21) together with $Hd=\eta c$ and $\eta d=0$, or bound the projection of (15) to the actual $\Phi$ coefficient slot. Replacing these exterior maps by freely chosen matrices would discard the problem's essential constraints.
