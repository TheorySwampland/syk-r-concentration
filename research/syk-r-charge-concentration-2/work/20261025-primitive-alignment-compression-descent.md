# Primitive alignment and compression descent

Date: 2026-10-25. Author: Lacia research team. Status: new actual structural reduction, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

Coherence on a decomposable multiplier family has consequences even when that family does not span the full multiplier kernel. Its missing span must carry a quantitatively large space of actual boundary primitives. For a maximal-rank symplectic power contained in the coherent span, the same normalization puts the cycle representative in an explicit primitive module. Separately, a full factored compression block forces a lower-degree annihilator; an unfactored block supported on at least $2q-2$ directions is impossible for every balanced coefficient.

## Setup

Let $q\ge5$ be odd, $n=3q-2$, $t=q-3$, and $E=\Lambda R$ with $\dim R=n$. Let $\gamma\in E_q$ be balanced, let $0\ne b\in H_\gamma^{q+1}$, and choose a cycle representative $\widetilde b$. Put

$$
J=\ker(E_t\xrightarrow{\ b\ }H_\gamma^{2q-2}),
\qquad r=\rho(b)=\operatorname{codim}J.
$$

The unique actual primitive map satisfies

$$
F\widetilde b=\gamma P(F),\qquad P:J\longrightarrow E_{t+1}.
\tag{1}
$$

Balancedness supplies injectivity of $\gamma$ in primitive degrees $t+1=q-2$ and $t+2=q-1$.

## Missing span and residual primitive

Suppose a subspace $J_0\subset J$ has a common primitive vector $u\in R$:

$$
P(F)=Fu\qquad(F\in J_0).
\tag{2}
$$

Define

$$
b_0=\widetilde b-\gamma u,
\qquad P_0(F)=P(F)-Fu.
\tag{3}
$$

Then $b_0$ is a nonzero cycle representing $b$, $J_0$ literally annihilates $b_0$, and

$$
Fb_0=\gamma P_0(F),\qquad P_0|_{J_0}=0.
\tag{4}
$$

Thus $P_0$ factors through the actual quotient $J/J_0$. Its rank is exactly the difference between literal and cohomological multiplier rank:

$$
\boxed{\qquad
\operatorname{rank}(b_0:E_t\to E_{2q-2})
=r+\operatorname{rank}P_0.
\qquad}
\tag{5}
$$

Indeed, every literal annihilator of $b_0$ belongs to $J$, and within $J$ equation (4) and the lower gap identify the literal annihilator with $\ker P_0$.

Identity (5) holds for every choice of $u$, without the alignment hypothesis (2). In particular, the lower bound on $\operatorname{rank}(P-(-\wedge u))$ below is unconditional; an aligned subspace is needed only to make that deviation factor through $J/J_0$.

Every nonzero degree-$(q+1)$ exterior form has degree-$t$ multiplication rank at least

$$
R_q:=\binom{2q-3}{q-3}.
$$

One obtains a diagonal minor of this size by choosing a nonzero coordinate coefficient and multiplying by all degree-$t$ monomials on its complement. Therefore

$$
\boxed{\qquad
\dim(J/J_0)\ge\operatorname{rank}P_0\ge R_q-r.
\qquad}
\tag{6}
$$

This concerns the actual primitive map, not only the abstract codimension of a Grassmannian span. If $r<R_q$, the part of $J$ outside every coherent span necessarily supports at least $R_q-r$ independent nonzero boundary primitives after normalization.

## Quotient anchor

The [decomposable primitive gluing theorem](20261025-decomposable-primitive-gluing.md) supplies a coefficient open, independent of $b$, on which decomposable $F,G\in J$ with support planes $L_F,L_G$ satisfy

$$
P(F)=Fu_F,\qquad P(G)=Gu_G,
\qquad u_F-u_G\in L_F+L_G.
\tag{7}
$$

The first two divisions hold for every balanced coefficient. The last compatibility uses the generic absence of decomposable $\gamma$-cycles through degree $2q-5$.

Let $Y$ be a family of decomposable multipliers in $\mathbb P(J)$, and suppose every support contains a fixed subspace $L\subset R$. Put $\ell=\dim L$. Suppose $Y$ contains three support planes $L_1,L_2,L_3$ whose images in $R/L$ satisfy

$$
(L_1/L)\oplus(L_2/L)\oplus(L_3/L)\subset R/L.
\tag{8}
$$

Apply (7) in the quotient $R/L$. The first two primitive cosets meet in one vector class $\bar u\in R/L$. For every support $M\in Y$ with

$$
(M/L)\cap\bigl((L_1+L_2)/L\bigr)=0,
\tag{9}
$$

the two pair compatibilities force $u_F-u\in M$, for any lift $u$ of $\bar u$. Consequently $P(F)=Fu$ on that open part of $Y$.

If $Y$ is irreducible, (8) makes this open part nonempty and hence dense. It follows that (2) holds on

$$
J_0=\operatorname{span}\{F:[F]\in Y\}.
\tag{10}
$$

For a reducible family, the same conclusion holds whenever the points satisfying (9) span (10); in particular it holds if every irreducible component meets that open set. Thus components meeting the same quotient-transverse region share one primitive vector. No assumption that their combined span equals $J$ is necessary for the defect estimate (6).

## Fixed symplectic power

Let $q=2s+3$ and write

$$
R=W\oplus\langle z\rangle,
\qquad \dim W=3q-3,
\qquad D=\Omega^s,
$$

where $\Omega$ is symplectic on $W$. Suppose $D\in J_0$ for an aligned subspace as in (2). Then

$$
P(D)=Du,\qquad Db_0=0
\tag{11}
$$

literally. Equivalently, the gauge-invariant primitive class $[P(D)]\in E_{q-2}/DR$ vanishes.

The ambient kernel in (11) is explicit:

$$
\boxed{\qquad
\ker\bigl(D:E_{q+1}\to E_{2q-2}\bigr)=P_W^{q+1}.
\qquad}
\tag{12}
$$

Indeed, on the $W$-only block the Lefschetz strings give kernel $P_W^{q+1}$, while on the $z$ block multiplication by $D$ identifies $\Lambda^qW$ with $\Lambda^{2q-3}W$. Thus the normalized representative satisfies

$$
b_0\in P_W^{q+1}\cap\operatorname{Ann}(\gamma).
\tag{13}
$$

Even when the coherent family is nonspanning, containing $D$ in its span therefore puts the actual class into this primitive cycle space. The remaining primitive map still factors through $J/J_0$ and obeys (6).

## Full compression block

The next statement holds for every balanced coefficient and does not require the generic compatibility in (7).

Let $T\subset R$ have dimension $h\ge t$. Suppose

$$
\Lambda^tT\subset J.
\tag{14}
$$

Then there is one $u\in R$ such that $P(F)=Fu$ on all of $\Lambda^tT$.

Here is the elementary division argument. A linear map

$$
f:\Lambda^kT\longrightarrow\Lambda^{k+1}V
$$

that sends every decomposable $F$ into $F\wedge V$ is multiplication by one vector of $V$, for $T\subset V$. Choose a basis of $T$ and extend it to $V$. Write

$$
f(e_I)=e_I\wedge\sum_{j\notin I}c_{I,j}e_j.
$$

For two $k$-sets differing by one exchange, their signed sum is decomposable. Divisibility of its image equates $c_{I,j}$ and $c_{I',j}$ for $j\notin I\cup I'$. For each fixed $j$, the graph of $k$-sets avoiding $j$ is connected whenever it has more than one vertex. The common coefficients define the required vector. The cases $k=0$ or a single source monomial are immediate.

For the map in (14), the required decomposable division follows directly from (1): if $x$ belongs to the support of $F$, then $\gamma(xP(F))=0$ in degree $q-1$, so $xP(F)=0$.

Normalize $b_0=\widetilde b-\gamma u$ and split $R=T\oplus T'$. Being annihilated by all of $\Lambda^tT$ means exactly that every nonzero $T$-degree of $b_0$ is at least $h-t+1$. In invariant form,

$$
\boxed{\qquad
\Lambda^tT\subset J
\Longrightarrow
b_0\in\Lambda^{h-t+1}T\cdot\Lambda R
\quad\text{for one boundary normalization }b_0.
\qquad}
\tag{15}
$$

For verification, a component with $T$-degree $j\le h-t$ has a nonzero coefficient on some $j$-subset of $T$. Multiplying by a disjoint $t$-subset and projecting onto the corresponding $(j+t)$-subset detects that coefficient. Distinct $T'$-coefficients are independent. Conversely, $j\ge h-t+1$ forces every degree-$t$ product on $T$ to vanish.

Since $\deg b_0=q+1=t+4$, equation (15) is impossible for $h\ge2q-2$. Thus

$$
\boxed{\qquad
\Lambda^{q-3}T\not\subset J_b
\quad\text{whenever }\dim T\ge2q-2.
\qquad}
\tag{16}
$$

This excludes an actual full compression block for every balanced $\gamma$ and every nonzero $b$. At the adjacent dimension $h=2q-3$, (15) instead says $b_0\in\Lambda^{q+1}T$; it does not by itself exclude that case.

## Factored compression descent

There is a relative version that converts a large compression block into a smaller-degree annihilator. Let

$$
L\subset S\subset R,\qquad \ell=\dim L\le t,
\qquad v_L\in\det L\setminus\{0\},
$$

and suppose the intrinsic factored block satisfies

$$
v_L\Lambda^{t-\ell}(S/L)\subset J.
\tag{17}
$$

Every primitive on this block is divisible by $v_L$. After dividing by that factor and passing to $R/L$, the preceding coordinate argument applies to $\Lambda^{t-\ell}(S/L)$. Therefore one vector $u$ aligns the primitives on the entire block.

For the resulting $b_0=\widetilde b-\gamma u$, let $\bar b_0$ denote its quotient in $\Lambda(R/L)$. Equation (17) then gives

$$
\Lambda^{t-\ell}(S/L)\,\bar b_0=0.
$$

Applying the degree argument from (15) in the quotient shows that its $S/L$-degree is at least

$$
\dim(S/L)-(t-\ell)+1=\dim S-t+1.
\tag{18}
$$

In particular, if $\dim S\ge2q-2$, this exceeds $q+1$, so $\bar b_0=0$. Hence $b_0$ belongs to the exterior ideal generated by $L$, and

$$
\boxed{\qquad
\dim S\ge2q-2,\quad
v_L\Lambda^{t-\ell}(S/L)\subset J_b
\Longrightarrow
v_Lb=0\text{ in }H_\gamma.
\qquad}
\tag{19}
$$

The normalization retains the boundary: $v_Lb_0=0$ literally, while replacing $b_0$ by $\widetilde b$ changes the product by a $\gamma$-boundary.

For $\ell=0$, equation (19) would say $b=0$, recovering (16). For $\ell=1$, a sufficiently large factored block forces a nonzero linear annihilator of $b$. Thus that branch is unavailable to a class whose cohomological linear annihilator is zero. For larger $\ell$, the conclusion is annihilation by the specific decomposable $\ell$-form, not by every individual vector of $L$.

## Remaining branch

The results retain the same actual $\gamma$, $b$, and primitive map throughout. A coherent but nonspanning decomposable family forces the residual primitive space in (6). If its span contains the fixed symplectic power, it also yields the primitive representative (13). A full compression family gives the literal degree constraint (15), and a large factored family descends to the smaller annihilator (19).

These statements do not classify all excess components of the actual Grassmannian section. They also do not bound the restricted conormal rank strongly enough for nine additional columns. In particular, an arbitrary excess component is not assumed to contain a full compression block, and a nonspanning family is not treated as if it spans $J_b$.
