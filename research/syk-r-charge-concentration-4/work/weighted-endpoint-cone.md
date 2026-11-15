# A concentrated weighted cone for the endpoint response

Date: 2026-11-15. Status: the weighted cone, its body-only generation theorem, the faithful endpoint embedding, and the primitive-shadow constraint below have complete derivations, pending independent review. They identify the corrected response with an actual multiplication family on a concentrated module. They do not prove that this family is collectively faithful in every dimension.

The [entry](../ENTRY.md) was reread in full. Inputs are the actual [endpoint response](endpoint-power-response.md) and the accepted initial-layer factor argument. The generation theorem below is derived directly in the weighted algebra; no ordinary full-coefficient generator theorem is applied to this restricted weighted family. No finite physical instance or numerical rank is used.

## Weighted differential and lower injections

Let $q=2h+1\ge7$, $\ell\ge1$, $u=\ell+q$, and $\dim U=\ell+u$. Let $c_0\in\Lambda^qU$ have cohomology $T$ supported in $[\ell,u]$. Fix an actual quadratic $B\in\Lambda^2U$ satisfying

$$
B^{h-2}:T^{\ell+2}\longrightarrow T^{u-3},\qquad
B^{h-1}:T^{\ell+1}\longrightarrow T^{u-2}
\quad\text{injective}.
\tag{1}
$$

Put $A=B^{h-2}$. The second injection in (1) implies injection of every power $B^j$, $0\le j\le h-1$, on $T^{\ell+1}$. It also implies these injections on $T^\ell$. Indeed, if $B^{h-1}w=0$, then every $v\in U$ satisfies $B^{h-1}(vw)=0$, so $vw=0$ by (1). The lowest-degree factor theorem gives $\dim\operatorname{Ann}_U(w)\le\ell<\dim U$ for nonzero $w$, a contradiction. Lower powers factor into $B^{h-1}$.

In particular $A$ is injective in degrees $\ell,\ell+1,\ell+2$, and $B^2$ is injective on $T^\ell$ because $h\ge3$.

Adjoin an odd exterior generator $\xi$ of weight five, keeping weight one on $U$. On the finite weighted exterior algebra

$$
\mathscr E=\Lambda U\otimes\Lambda(\xi)
$$

use the homogeneous odd differential given by multiplication by

$$
\mathcal D=c_0+\xi A,
\qquad\deg\mathcal D=q.
$$

Here $\deg A=q-5$. Write $M=H_{\mathcal D}(\mathscr E)$. The weighted top degree is

$$
N'=\dim U+5=\ell+u+5,
$$

which is even. The original exterior parity agrees with weighted degree modulo two.

## Concentration and its explicit boundary groups

The actual cone sequence is

$$
0\longrightarrow\xi\operatorname{coker}
[A:T^{j-q}\to T^{j-5}]
\longrightarrow M^j
\longrightarrow\ker[A:T^j\to T^{j+q-5}]
\longrightarrow0.
\tag{2}
$$

The cokernel term vanishes below degree $\ell+5$. The three lower injections above remove the other term through degree $\ell+2$. Weighted top-wedge duality then gives

$$
\boxed{\operatorname{supp}M\subseteq[a,a+q-1],
\qquad a=\ell+3,
\qquad a+q-1=u+2.}
\tag{3}
$$

The extremal groups have canonical descriptions

$$
\begin{aligned}
M^a&\cong\ker[A:T^{\ell+3}\to T^{u-2}]=:K_3,\\
M^{a+1}&\cong\ker[A:T^{\ell+4}\to T^{u-1}]=:K_4,\\
M^{u+1}&\cong\xi\bigl(T^{u-4}/A T^{\ell+1}\bigr),\\
M^{u+2}&\cong\xi\bigl(T^{u-3}/A T^{\ell+2}\bigr).
\end{aligned}
\tag{4}
$$

Projection onto the non-$\xi$ component gives the first two identifications, and it preserves the actual $U$-action between them. The last two follow from the same cone sequence with no remaining kernel term.

These first two dimensions are exact. Top duality on $T$ makes the assumed injection $A:T^{\ell+2}\to T^{u-3}$ dual to a surjection $A:T^{\ell+3}\to T^{u-2}$. The proved injection on $T^{\ell+1}$ similarly makes the next map in (4) surjective. Therefore

$$
\boxed{\dim M^a=\dim T^{\ell+3}-\dim T^{\ell+2},
\qquad
\dim M^{a+1}=\dim T^{\ell+4}-\dim T^{\ell+1}.}
\tag{4a}
$$

No primitive-generator dimension is inferred from these two vector-space dimensions alone.

There is also the literal homotopy identity

$$
\iota_\xi\,m_{\mathcal D}+m_{\mathcal D}\,\iota_\xi=m_A,
$$

so $A=B^{h-2}$ annihilates all of $M$ in cohomology.

## Generation over the body exterior algebra

The weighted module is generated in its first two degrees over $\Lambda U$ alone:

$$
\boxed{M=(\Lambda U)\bigl(M^a+M^{a+1}\bigr).}
\tag{5}
$$

Here is a direct proof. The initial-layer factor argument still applies to any weight-one subspace $L\subseteq U$ in this weighted algebra. For one vector, the mapping-cone formula and the lower gap make the quotient lower cohomology vanish one degree earlier: its lower groups equal images under a positive-degree even multiplier, whose iteration reaches negative degree. The two required inclusion maps are injective through degree $a+q-3$. Iterating along a flag in $L$ therefore gives

$$
\operatorname{Ann}_{M^d}(L)
\cong\det L\otimes H_{\mathcal D\bmod L}^{d-\dim L}
\qquad(a\le d\le a+q-3=u).
\tag{6}
$$

All weights in the quotient remain positive; no ordinary coefficient-genericity assumption is needed. Taking $L=U$ makes the degree on the right negative, because $d\le u<\ell+u=\dim U$. Thus the $U$-socle vanishes in every degree at most $u$.

Top-wedge duality on $M$ is a perfect $\Lambda U$-compatible pairing with total degree $N'$. Hence the degree-$d$ minimal-generator quotient over $\Lambda U$ is dual to the $U$-socle in degree $N'-d$. By (3) and (6), this socle can occur only in degrees $u+1,u+2$. Its dual generator degrees are precisely $a+1,a$. Graded Nakayama proves (5).

This argument proves body-only generation even though $\xi$ has weight five. It does not assert that its degree-five action is multiplication by one fixed body five-form.

Put

$$
G_1=M^{a+1}/(U M^a)
=K_4/(U K_3).
$$

The same duality identifies

$$
\boxed{\operatorname{Soc}_U(M)^{u+1}=G_1^*.}
\tag{7}
$$

Using (4), this is the explicit actual quotient

$$
\boxed{G_1^*\cong
\left\{[r]\in T^{u-4}/A T^{\ell+1}:
Ur\subseteq A T^{\ell+2}\right\}.}
\tag{8}
$$

The condition is independent of representatives because $A$ is an even actual multiplier.

## Faithful endpoint placement and corrected product

Let

$$
J=\ker(B^h:T^\ell\to T^{u-1}).
$$

For a representative $w$ of a class in $J$, choose $z$ with $c_0z=B^hw$. Then

$$
\alpha(w)=B^2w+\xi z
$$

is a $\mathcal D$-cycle of degree $a+1$. Under (4), its class projects to $B^2[w]\in K_4$. Since $B^2:T^\ell\to T^{\ell+4}$ is injective, this gives a canonical faithful map

$$
\boxed{\alpha:J\hookrightarrow M^{a+1}.}
\tag{9}
$$

Likewise, for $t\in K_3$, choose $\tau$ with $c_0\tau=A t$. The corresponding bottom cycle is $t+\xi\tau$. Their literal product is

$$
\alpha(w)(t+\xi\tau)
=B^2wt+\xi\left[zt+(-1)^\ell B^2w\tau\right].
\tag{10}
$$

Thus its $\xi$ coefficient is exactly the corrected tensor $\mathcal P_B(w,t)$ from [the endpoint response](endpoint-power-response.md). The cohomology class of the product is independent of boundary representatives. The actual quotient in the response identification below retains the corresponding primitive and old-image ambiguities; no literal representative-independence of a general product is assumed.

For an actual $E\in\Lambda^{q-2}U$, the multiplication

$$
E:\alpha(J)\longrightarrow M^{u+2}
$$

is the complete response family, up to the fixed sign and scalar normalization in the edge normal. Explicitly, use the endpoint variation primitive $w'$ with $c_0w'=-BEw$. Then $c_0(-Bw')=EB^2w$, and

$$
E\alpha(w)-\mathcal D(-Bw')
=-\xi\left(Ez-B^{h-1}w'\right).
\tag{11}
$$

The quotient in the last line of (4) retains exactly the old-image repair $A T^{\ell+2}$. Its pairing with $K_3$ gives $-\operatorname{top}_U(E\mathcal P_B(w,t))$. Consequently

$$
\boxed{\mathcal P_B(w,t)=0\text{ for every }t\in K_3
\quad\Longleftrightarrow\quad
(\Lambda^{q-2}U)\alpha(w)=0\text{ in }M^{u+2}.}
\tag{12}
$$

The equivalence uses the perfect pairing between the last and first groups in (4), followed by the perfect ambient pairing of $\Lambda^{q-2}U$ with $\Lambda^{2\ell+2}U$. It is a statement about the actual cone module, not an independent formal product model.

## A necessary primitive shadow for an invisible endpoint

Suppose $0\ne w\in J$ satisfies (12). Then

$$
\boxed{0\ne(\Lambda^{q-3}U)\alpha(w)
\subseteq\operatorname{Soc}_U(M)^{u+1}=G_1^*.}
\tag{13}
$$

The containment follows because any further vector multiplication is a degree-$(q-2)$ body action, which vanishes by (12). For nonvanishing, start with the nonzero class (9) in degree $a+1$. If all products of $q-3$ vectors vanished, a nonzero product of maximal smaller length would be a $U$-socle class in degree at most $u$, contradicting (6). Thus the shadow is nonzero.

It has a concrete body formula. For $F\in\Lambda^{q-3}U$, choose $\sigma_F$ satisfying

$$
c_0\sigma_F=FB^2w,
\qquad\deg\sigma_F=\ell+1.
$$

Such a primitive exists because $FB^2w$ has body degree $u+1$, above the support of $T$. Since $F$ has even degree,

$$
F\alpha(w)-\mathcal D\sigma_F
=\xi(Fz-A\sigma_F).
$$

Accordingly the primitive shadow in (13) consists exactly of the classes

$$
\boxed{[Fz-A\sigma_F]\in
T^{u-4}/A T^{\ell+1},}
\tag{14}
$$

and invisibility forces every such class to satisfy the condition in (8). Changes of $\sigma_F$ alter (14) by its stated denominator. At least one class (14) is nonzero when $w$ is invisible and nonzero.

Thus $G_1=0$ would make the normal family collectively faithful on $J$. More generally it suffices to exclude these particular nonzero shadows from $G_1^*$. Neither conclusion follows merely from the proved two-degree generation: a next-degree class can still have all its terminal body action in the first socle component (7), rather than the top component. The exact remaining task is therefore an actual primitive-shadow exclusion in (8), (14), with the original coefficient $c_0$ and power $B^{h-2}$ correlated throughout.
