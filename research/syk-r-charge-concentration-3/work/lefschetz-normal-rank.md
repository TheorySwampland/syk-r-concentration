# Rank gain in every positive Lefschetz normal direction

Date: 2026-10-28. Status: the uniform normal-rank inequality below is proved for every $s\ge2$. It supplies the quantitative part for all positive Lefschetz types in the proposed normal-cone argument. The classification of normal types and the geometric passage from these types to an arbitrary nondecomposable source are separate obligations.

The unit [entry](../ENTRY.md) was reread in full. This proof uses the exact all-level extraction and monotonicity from [base extraction rank](base-extraction-rank.md), preserves the quotient by $D$, and uses no finite exterior matrix or instance enumeration.

## Actual normal map

Put

$$
p=2s,\qquad N=6s+2,\qquad D=L^s,\qquad
T=(\Lambda W/(D))_{4s},\qquad
H=\binom{4s+2}{2s},
$$

and let

$$
\mu_z:E_{2s+1}\longrightarrow T,\qquad a\longmapsto[az].
$$

At the isotropic decomposable source $z_0=e_1\cdots e_{2s-1}$, its rank is

$$
R_{\min}=\binom{4s+3}{2s+1}-(4s+3)
=\left(2+\frac1{2s+1}\right)H-(4s+3).
\tag{1}
$$

For a source direction $h$, the actual first normal is

$$
B_h:\ker\mu_{z_0}\longrightarrow T/\operatorname{im}\mu_{z_0},
\qquad a\longmapsto[ah].
\tag{2}
$$

The rank estimate

$$
\boxed{\operatorname{rank}B_h\ge r_D(h)-2R_{\min}}
\tag{3}
$$

is purely linear algebra: restricting $\mu_h$ to a subspace of codimension $R_{\min}$ loses at most $R_{\min}$ rank, and then quotienting its target by a space of dimension $R_{\min}$ loses at most that much again. Both losses concern the actual quotient target $T$.

Let

$$
h_j=L^j e_1\cdots e_{2s-1-2j},\qquad 1\le j\le s-1,
$$

and write $R_j=r_D(h_j)$. The accepted all-level formula gives $R_j\ge R_1$, with strict inequality for $j>1$.

**Theorem.** For every $s\ge2$ and $1\le j\le s-1$,

$$
\boxed{\operatorname{rank}B_{h_j}>\frac{66}{25}H-R_{\min}.}
\tag{4}
$$

For $s\ge3$, it suffices by (3) and monotonicity to prove

$$
R_1>R_{\min}+\frac{66}{25}H.
\tag{5}
$$

## Exact majority identity

The first-slot extraction formula at $j=1$ is

$$
R_1=F_s-\binom{4s+5}{3},\qquad
F_s=\sum_{h=0}^{s-2}\binom{2s-3}{h}\binom{2s+9}{5+h}.
\tag{6}
$$

Take disjoint sets $A,B$ with $|A|=2s-3$ and $|B|=2s+9$. Replacing $h$ by $|A|-h$ in the sum shows that $F_s$ counts subsets of $A\sqcup B$ of size $2s+2$ containing a strict majority of $A$.

A uniformly chosen subset of size $2s+3$, exactly half of $|A\sqcup B|$, contains a strict majority of $A$ with probability $1/2$. This follows by complementing the subset, since $|A|$ is odd. Remove one uniformly chosen element from this subset. The result is uniform among subsets of size $2s+2$. A strict majority is lost precisely when the original subset contains $s-1$ elements of $A$ and the removed element belongs to $A$.

Consequently, with

$$
P_s=
\frac{\binom{2s-3}{s-1}\binom{2s+9}{s+4}}
{\binom{4s+6}{2s+3}},
$$

one has the exact identity

$$
\boxed{
F_s=\binom{4s+6}{2s+2}
\left(\frac12-\frac{s-1}{2s+3}P_s\right).}
\tag{7}
$$

The ratio of consecutive boundary probabilities is

$$
\frac{P_{s+1}}{P_s}
=\frac{(2s-1)(2s+11)(2s+5)(2s+4)}
{s(s+6)(4s+9)(4s+7)}.
$$

Subtracting this ratio from one gives

$$
\frac{8s^3+51s^2+176s+220}
{s(s+6)(4s+7)(4s+9)}>0.
$$

Thus $P_s$ strictly decreases. Since $P_3=27/68<2/5$, equation (7) gives the uniform strict lower bound

$$
F_s>
\binom{4s+6}{2s+2}\frac{6s+19}{10(2s+3)}
\qquad(s\ge3).
\tag{8}
$$

## Uniform scalar margin

The exact ratio

$$
\frac{\binom{4s+6}{2s+2}}{H}
=\frac{4(4s+5)(4s+3)}{(2s+1)(2s+4)}
$$

turns (6)--(8), together with (1), into

$$
R_1-R_{\min}-\frac{66}{25}H
>
c_sH-\binom{4s+5}{3}+(4s+3),
\tag{9}
$$

where

$$
c_s=
\frac{16s^3+574s^2+1111s+579}
{25(s+2)(2s+1)(2s+3)}>0.
$$

For $s\ge3$, unimodality gives $H\ge\binom{4s+2}{4}$. The resulting lower bound on the right side of (9) is

$$
\frac{256s^6+7584s^5+7360s^4-17010s^3-30911s^2-16554s-3150}
{75(s+2)(2s+3)}.
\tag{10}
$$

Writing $s=t+3$, the numerator of (10) becomes

$$
256t^6+12192t^5+155680t^4+892110t^3
+2572159t^2+3578358t+1835415.
$$

Every coefficient is positive. Thus (10) is strictly positive for $s\ge3$, proving (5), and hence (4).

## A uniform trace block

The following block, supplied by the geometry branch, gives a second lower bound without the two independent losses in (3). It is enough to resolve $s=2$ and holds for every $s\ge2$.

Write

$$
z_0=\sigma ab,\qquad \deg\sigma=p-3,\qquad h_1=\sigma L,
$$

where $\sigma,a,b$ are mutually independent isotropic factors. After stripping the common factor $\sigma$, the remaining space is

$$
F\oplus U\oplus V,\qquad
\dim F=p-3,\quad
U=\langle a,b,f_a,f_b\rangle,\quad
\dim V=p+4.
$$

Here $F$ is the radical part formed by the partners of the factors in $\sigma$, $V$ is symplectic, and the induced two-form is $L_U+L_V$, with $L_U=af_a+bf_b$. Quotient further by $ab$ to kill the old image of $z_0$.

In $\Lambda^2U/(ab)$ let

$$
J_2=\langle af_a,af_b,bf_a,bf_b\rangle
=\mathbb C L_U\oplus J_2^0,
\qquad \dim J_2^0=3.
$$

Every vector of $J_2^0$ contains $a$ or $b$. Thus the coefficient space

$$
J_2^0\otimes E_{p-1}V\subset E_{p+1}W
$$

is contained in $\ker\mu_{z_0}$. Project its response under $h_1$ to $F$-degree zero and $U$-degree two, and then to $J_2^0$. Multiplication by $L_U$ contributes zero, so the numerator of this response block is

$$
J_2^0\otimes L_VE_{p-1}V.
$$

The actual $D$-denominator has an exact projection onto this block. Indeed, if a response divisible by $\sigma$ lies in the old image plus $Dq$, then wedging by any factor $v$ of $\sigma$ gives $D(vq)=0$. The central Lefschetz isomorphism $D:E_{p+1}W\to E_{2p+1}W$ forces $vq=0$. Hence $q=\sigma q'$ with $\deg q'=3$.

After stripping $\sigma$ and retaining $F$-degree zero, the denominator becomes $(L_U+L_V)^s q'$. Its $U$-degree-two part comes from $L_V^s$ applied to the $U$-degree-two component of $q'$, or from $sL_UL_V^{s-1}$ applied to the $U$-degree-zero component. The second term belongs to the line $\mathbb C L_U$ and disappears under projection to $J_2^0$. The first term gives exactly

$$
J_2^0\otimes L_V^sE_1V.
$$

Thus the image of the actual first normal has a quotient isomorphic to

$$
J_2^0\otimes
\frac{L_VE_{p-1}V}{L_V^sE_1V}.
\tag{11}
$$

On the symplectic $(p+4)$-dimensional space $V$, the first multiplication is surjective onto $E_{p+1}V$, while $L_V^s:E_1V\to E_{p+1}V$ is injective. Their dimensions yield the uniform bound

$$
\boxed{
\operatorname{rank}B_{h_1}\ge
3\left[\binom{p+4}{3}-(p+4)\right].}
\tag{12}
$$

At $s=2$, the only positive Lefschetz type is $h_1=Le_1$. Equation (12) gives $144$, which is strictly larger than the required $66H/25-R_{\min}=517/5$. This closes the endpoint analytically. The weaker two-loss estimate would give $99$ and is not used there.

## Scope of the normal gain

Every positive Lefschetz type now has the quantitative gain required by the proposed source normal-cone argument, uniformly for $s\ge2$. This note does not assert that these types exhaust a relevant normal cone or that checking them alone proves a whole-space source rank gap. Those geometric steps, and the primitive normal type, must be supplied separately.

## Subsequent result

The normal-type classification and passage through arbitrary arcs that were left separate here are supplied in [grassmannian-normal-gap.md](grassmannian-normal-gap.md), giving the full projected source-rank gap in the stated research range and its actual universal-response consequence. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the full coefficient-linear response vanishing without that rank-gap theorem. Both new derivations await separate independent review. The quantitative proof above is unchanged; general pencil/global-section descent and universal RC remain open.
