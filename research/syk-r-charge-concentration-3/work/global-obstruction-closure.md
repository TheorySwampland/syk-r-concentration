# Full universal syzygy faithfulness before base division

Date: 2026-10-28. Status: the full coefficient-linear universal syzygy vanishes modulo $D$ for every $s\ge2$. Division by the actual base remains a distinct unresolved transversality problem. The exact second-obstruction injectivity and universal RC are not proved.

This theorem classifies arbitrary linear maps, including non-equivariant maps and unrestricted mixing of the four coefficient slots. It strengthens the operator-family exclusions in [universal-coefficient-syzygy.md](universal-coefficient-syzygy.md). The proof uses every isotropic quotient of a specified dimension. A separate incidence calculation shows that a generic actual base removes every decomposable dual test used by this proof; therefore the result cannot simply be asserted after that division.

## Universal multiplication map

Let $W$ be symplectic of dimension $6s+2=2n$, with $n=3s+1$, and let $D=L_W^s$. Set

$$
T=(\Lambda W/(D))_{4s},
$$

$$
\mathcal A=(E_{2s}/\mathbb CD)
\oplus(E_{2s+1}/DW)^2
\oplus(E_{2s+2}/DE_2),\qquad E=\Lambda W,
$$

$$
P=(E_{2s}/\mathbb CD)\oplus E_{2s-1}^2\oplus E_{2s-2}.
$$

Write $a_i$ for the coefficient degrees $(2s,2s+1,2s+1,2s+2)$ and $r_i=4s-a_i$ for the corresponding source degrees. Multiplication before the base quotient is

$$
m:\mathcal A\otimes P\longrightarrow T,
\qquad m(\theta,p)=\left[\sum_i\theta_ip_i\right].
$$

**Theorem.** Every linear map $L:\mathcal A\to P$ satisfying

$$
\boxed{m(\theta,L\theta)=0\quad\text{for every }\theta\in\mathcal A}
\tag{1}
$$

is zero. Equivalently, the linear quadratic-response map

$$
\Psi:\operatorname{Hom}(\mathcal A,P)
\longrightarrow\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,T),
$$

$$
\Psi(L)(\theta,\eta)
=m(\theta,L\eta)+m(\eta,L\theta)
\tag{2}
$$

is injective. No equivariance of $L$ is assumed.

## Common kernel of isotropic quotient restrictions

**Lemma.** Let $V$ be symplectic of dimension $2b$, and let $1\le d\le b$. For all isotropic subspaces $A\subset V$ of dimension $b-d+1$, the common restriction kernel is

$$
\boxed{
\bigcap_A\ker\left[\Lambda^rV\longrightarrow\Lambda^r(V/A)\right]
=(L_V^d)_r.}
\tag{3}
$$

The image of $L_V$ in $V/A$ has rank $2(d-1)$, so the right side is contained in the common kernel. To prove the reverse inclusion, use the multiplicity-free Lefschetz decomposition

$$
\Lambda^rV=\bigoplus_{j\ge0}L_V^jP^{r-2j},
$$

over its ordinary nonzero string range. The common kernel is symplectic-invariant. It suffices to show that every summand $L_V^jP^e$ with $j<d$ survives some restriction.

Choose a Darboux basis and take $A=\langle e_1,\ldots,e_k\rangle$, where $k=b-d+1$. A primitive singleton monomial of degree $e$ can use $\min(e,k)$ of the surviving $f_1,\ldots,f_k$ and, if necessary, $e-k$ singleton vectors on the remaining pair planes. If $e\le k$, there are $d-1\ge j$ unused surviving pair planes. If $e>k$, their number is $b-e\ge j$, the latter inequality being precisely the nonzero Lefschetz-string condition. Hence multiplying the singleton monomial by $L_V^j$ gives a nonzero quotient class. This proves (3).

For the present $W$, take isotropic $A$ of dimension $2s+2=n-s+1$. The quotient $W/A$ has dimension $4s$, and $D$ vanishes there.

Fix a nonzero vector $y\in W$. Applying (3) to the symplectic space $y^\perp/\mathbb Cy$, of dimension $6s$, gives the more precise formula needed below:

$$
\boxed{
\bigcap_{\substack{A\text{ isotropic},\ \dim A=2s+2\\y\in A}}
\ker[ E_r\to\Lambda^r(W/A)]
=yE_{r-1}+(D)_r
\qquad(r\le2s).}
\tag{4}
$$

Indeed write $W=\langle y,z\rangle\oplus V_0$ symplectically. Modulo $y$, every such $A$ is an isotropic $(2s+1)$-plane in $V_0$, and the quotient also retains $z$. Formula (3) applies separately to the $z$-free and $z$-containing components. In the indicated degree range, the former has common kernel $\mathbb C L_{V_0}^s$ only at $r=2s$, and the latter has zero common kernel. Lifting back gives (4).

## Descent forced by the polarized identity

For each isotropic $A$ of dimension $2s+2$, let $\lambda_A$ be a nonzero decomposable top form on $A$. It is primitive and satisfies $D\lambda_A=0$. Top exterior pairing therefore evaluates (2) against $\lambda_A$.

Write $L_{ij}$ for a block from coefficient slot $j$ to source slot $i$. If a coefficient $\theta_j$ restricts to zero in $\Lambda^{a_j}(W/A)$, polarization against an arbitrary coefficient $\eta_i$ gives

$$
\operatorname{top}(\lambda_A\eta_iL_{ij}\theta_j)=0.
$$

The other polarized term vanishes because $\lambda_A\theta_j=0$. The pairing on the $4s$-dimensional quotient is perfect between degrees $a_i$ and $r_i$. Consequently

$$
\boxed{
L_{ij}\left(\ker[E_{a_j}\to\Lambda^{a_j}(W/A)]\right)
\subseteq\ker[E_{r_i}\to\Lambda^{r_i}(W/A)],}
\tag{5}
$$

with the target interpreted modulo $\mathbb CD$ when $r_i=2s$. The input $D$ quotients cause no ambiguity, since $D$ restricts to zero for every such $A$.

Thus every block simultaneously descends through every isotropic quotient. Formula (4) turns this family of descent conditions into a divisibility statement.

## Removal of every block of negative degree

Take a decomposable input $\theta=y_1\cdots y_{a_j}$, with independent factors. For each $y_l$, it vanishes in every quotient with $y_l\in A$. Equations (4)--(5) therefore place a representative $z=L_{ij}\theta$ in

$$
z\in y_lE_{r_i-1}+(D)_{r_i}\qquad\text{for every }l.
\tag{6}
$$

If $r_i<2s$, the $D$ term is absent. A form divisible by all $a_j$ independent vectors is zero in degree $r_i<a_j$. This removes every noncritical output row.

For $r_i=2s$, write $z=y_lz_l+c_lD$. Wedging by $y_l$ gives $y_lz=c_ly_lD$. For two distinct factors, these identities imply

$$
(c_l-c_h)y_ly_hD=0.
$$

The Lefschetz map $D:E_2\to E_{2s+2}$ is injective, so all $c_l$ coincide. After subtracting their common multiple of $D$, the output is divisible by every factor of $\theta$. Therefore it is zero if $a_j>2s$, and is a scalar multiple of $\theta$ if $a_j=2s$.

Since decomposable forms span the coefficient spaces, all blocks vanish except the critical diagonal

$$
L_{aa}:E_{2s}/\mathbb CD\longrightarrow E_{2s}/\mathbb CD.
$$

This argument does not use an assumption that the operator preserves a symplectic weight or primitive component.

## Removal of the critical diagonal

The preceding argument shows that $L_{aa}$ preserves every projected decomposable line $\mathbb C[\theta]$. None of these lines is zero: a nonzero decomposable $2s$-form has a nonzero vector annihilator, whereas $D:E_1\to E_{2s+1}$ is injective.

The Grassmannian of decomposable $2s$-forms is irreducible, and its projection to $\mathbb P(E_{2s}/\mathbb CD)$ spans that projective space. Every projected point is an eigenline of $L_{aa}$. A complex linear operator has finitely many eigenspaces, so irreducibility puts the entire projected Grassmannian in a single eigenspace. Spanning then gives $L_{aa}=c\operatorname{id}$.

Equation (1) now says $c[\theta^2]=0$ for every even $2s$-form. Squares span $T$ by polarization of exterior products, and $T\ne0$. Hence $c=0$. This completes the proof of the full theorem.

## The exact new obstruction after base division

Let $C_\gamma:Z\hookrightarrow T$ be the actual base and $\bar T=T/C_\gamma Z$. A universal syzygy after this division is precisely a nonzero element of

$$
\boxed{
\operatorname{im}\Psi
\ \cap\
\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,C_\gamma Z).}
\tag{7}
$$

The theorem makes $\Psi$ injective, so (7) has no pre-existing ambiguity from a universal syzygy modulo $D$. Its vanishing for a generic actual $C_\gamma$ is the remaining full universal-$L$ problem. One must control the entire quadratic response space, rather than infer the answer from the classification of a bounded operator family or from an arbitrary-subspace model for $C_\gamma Z$.

This condition is exactly the rank-one-pencil obligation supplied by [pencil-generator-constraint.md](pencil-generator-constraint.md) when the generic linear pencil kernel has dimension one and its first free coefficient action vanishes. It does not address higher-dimensional linear-kernel spaces by itself.

## The generic base removes every decomposable dual test

The dual of $\bar T$ is

$$
J=\operatorname{Ann}_E(D,a_0,b_0,c_0,d_0)_{2s+2}.
$$

**Theorem.** On a nonempty actual base open, $J$ contains no nonzero decomposable primitive form of degree $2s+2$.

Fix such a form $\lambda_A$. The coefficient evaluation $\gamma\mapsto C_\gamma^*\lambda_A$ has exact rank

$$
\begin{aligned}
t_s
&=\binom{4s}{2s-1}+2\binom{4s}{2s-2}
+\binom{4s}{2s-3}\\
&=\binom{4s+2}{2s-1}.
\end{aligned}
\tag{8}
$$

For each independent base slot this follows from the perfect complementary-degree pairing on $W/A$, whose dimension is $4s$. The signs in $C$ do not affect the rank. The projective family of these $\lambda_A$ is the isotropic Grassmannian of dimension

$$
d_s=6s^2+5s-1.
$$

Moreover $2s-1$ lies between $3$ and the middle degree of $4s+2$, so

$$
t_s\ge\binom{4s+2}{3}>d_s\qquad(s\ge2).
$$

For an explicit polynomial margin,

$$
3\left(\binom{4s+2}{3}-d_s\right)
=32s^3+6s^2-11s+3>0.
$$

The incidence $C_\gamma^*\lambda_A=0$ has coefficient codimension $t_s$ at every projective test. Its projection therefore has codimension at least $t_s-d_s>0$. The test variety is projective, so the projection is closed. Intersect its open complement with the inherited base-injection open.

Thus the proof using (5) has a precise limitation after the actual quotient: **none of its decomposable primitive dual tests survives generically**. This does not refute (7), but it prevents the full modulo-$D$ argument from being silently reused with $J$ in place of the whole primitive dual space. A replacement must use actual higher-complexity dual tests, their coupled derivatives, or a direct incidence estimate on the complete response space in (7).

## Research boundary

The full theorem settles the universal coefficient-linear identity before actual base division, without an equivariance, derivation, bounded-contraction-order, or low-transfer-rank restriction. The accompanying incidence theorem identifies exactly which detecting family the generic base removes.

The actual universal-$L$ intersection (7), the exact second Cartan obstruction on a surviving first-compatible kernel, and universal RC remain unresolved. No finite exterior instance, numerical rank certificate, or independent re-audit of the inherited results is used.
