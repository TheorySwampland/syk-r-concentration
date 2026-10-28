# Bounded divided-gradient formulation of exchange closure

Date: 2026-10-28. Status: the box-preserving row normalization, global integration theorem, and exact corrected exchange system below are proved. The final system is not proved to have only the zero solution. The unit entry was reread in full after continuation from checkpoint `28623f0`; no finite parameter enumeration or numerical rank calculation was used.

The [finite normal descent](rectangle-normal-descent.md) gives unique preimages under a polynomial differential generator and controls their constant and cubic leading modes. The normalization here changes those preimages while preserving the entire row-kernel image. Its preimages stay in the original retained-variable box. Commuting coefficient-lowering operators then integrate all source exchanges exactly, so the remaining condition can be stated without an enlarged preimage space or an implicit symmetry assumption.

## A normalization preserving the full box

Put $N=n+1$, $n\ge2$, and let $X=(X_1,\ldots,X_N)$. For each $i$, define

$$
E_iP=P|_{X_i=0},\qquad
\delta_iP=\frac{P-E_iP}{X_i}.
\tag{1}
$$

The numerator is divisible by $X_i$. These operators satisfy

$$
X_i\delta_i=1-E_i,\qquad \delta_iX_i=1,
\qquad [\delta_i,\delta_j]=0\quad(i\ne j).
\tag{2}
$$

Let $\Psi_i$ be the actual row omitting $X_i$, with moments

$$
\mu_{i,r}=\frac{e_r[X_{\widehat i}\sqcup X_{\widehat i}]}{\binom{2n}{r}},
\qquad
\Psi_iP=\sum_{r=0}^{n}\mu_{i,r}[X_i^r]P
$$

on the original source box. Define its coefficient-normalized creation map by

$$
\boxed{C_iQ=X_iQ-\Psi_i(X_iQ).}
\tag{3}
$$

The second term is independent of $X_i$. Hence

$$
\boxed{\delta_iC_i=1,\qquad \Psi_iC_i=0.}
\tag{4}
$$

Conversely, if $\Psi_iP=0$, then

$$
\boxed{P=C_i\delta_iP.}
\tag{5}
$$

Indeed, $P=E_iP+X_i\delta_iP$, and the row equation says $E_iP=-\Psi_i(X_i\delta_iP)$.

In particular every actual rectangle kernel has canonical preimages

$$
\boxed{
Q_i=\delta_iP,
\qquad
\deg_{X_i}Q_i\le n-1,
\qquad
\deg_{X_j}Q_i\le n\quad(j\ne i).}
\tag{6}
$$

These are sharper retained-variable bounds than those for the previous differential normalization. No property of the unknown kernel is used to obtain them beyond its literal source width.

The change of normalization is explicit. With $S_i=X_iM_i(\partial_i)-M_i'(\partial_i)$ from [the previous note](rectangle-normal-descent.md), the operator $\delta_iS_i$ is the identity plus an operator strictly lowering $X_i$ degree. It is therefore invertible on each bounded distinguished degree, and

$$
\boxed{C_i=S_i(\delta_iS_i)^{-1}.}
\tag{7}
$$

Both sides have image $\ker\Psi_i$ and are right inverses to $\delta_i$, which proves the identity. Thus the constant and cubic modes of the earlier normal form have not been discarded; their effect is carried by the triangular change of preimage in (7).

## Global integration of the bounded preimage

Let $\mathcal V_n=\mathbb C[X]_{\deg_{X_i}\le n}$, without imposing symmetry yet. Suppose a family $Q_i$ satisfies the bounds in (6). Call it closed when

$$
\boxed{\delta_jQ_i=\delta_iQ_j\qquad(i\ne j).}
\tag{8}
$$

**Theorem.** Every such closed family has a unique potential $P\in\mathcal V_n$ with $P(0)=0$ and $\delta_iP=Q_i$ for every $i$. One exact integration formula is

$$
\boxed{
P=\sum_{i=1}^{N}X_i\left(\prod_{j<i}E_j\right)Q_i.}
\tag{9}
$$

**Proof.** Each summand in (9) respects the box bounds and vanishes at the origin. Fix $k$. Terms with $i>k$ vanish after applying $\delta_k$, because they contain $E_k$. The term with $i=k$ contributes $(\prod_{j<k}E_j)Q_k$. For $i<k$, closedness and (2) give

$$
\delta_k\!\left(X_i\prod_{j<i}E_jQ_i\right)
=X_i\prod_{j<i}E_j\delta_iQ_k
=(1-E_i)\prod_{j<i}E_jQ_k.
$$

These contributions telescope to $Q_k$. Uniqueness follows because a polynomial killed by every $\delta_i$ is constant, and its value at the origin has been fixed. $\square$

If the family is permutation covariant,

$$
Q_{\sigma(i)}=\sigma Q_i\qquad(\sigma\in S_N),
\tag{10}
$$

the potential (9) is symmetric. A permutation produces another potential with the same divided gradient and the same value at the origin; uniqueness proves the assertion. Thus (8) and (10) impose the full simultaneous source symmetry within the original box, even though the particular integration formula uses an ordering of the variables.

## The exact row compatibility condition

Let $P$ be the potential of a closed family. Define

$$
G_i=P-C_iQ_i=E_iP+\Psi_i(X_iQ_i).
\tag{11}
$$

It is independent of $X_i$. For $j\ne i$, equations (8) and (2) imply

$$
\boxed{\delta_jG_i=E_iQ_j+\delta_j\Psi_i(X_iQ_i).}
\tag{12}
$$

For example, $\delta_j(X_iQ_i)=X_i\delta_iQ_j=Q_j-E_iQ_j$, which gives the displayed correction.

Every $\mu_{i,r}$ with $r\ge1$ vanishes when all retained variables are zero. Since $P(0)=0$, one also has $G_i(0)=0$. It follows that

$$
\boxed{
\Psi_iP=0\text{ for every }i
\quad\Longleftrightarrow\quad
E_iQ_j+\delta_j\Psi_i(X_iQ_i)=0
\text{ for every }i\ne j.}
\tag{13}
$$

Indeed, the right side says that every $G_i$, already independent of $X_i$, is killed by all remaining divided differences. It is therefore constant and must be zero. Conversely, $\Psi_iP=0$ gives $G_i=0$ by (5).

The correction in (12) is essential. Closedness of the divided gradient alone is merely integrability of a source polynomial; it does not imply any actual row equation.

## Complete coefficient form of the correction

Fix $i\ne j$, put $a=X_j$, and let $Z$ be the other $n-1$ retained variables. Set

$$
\varepsilon_r=e_r[Z\sqcup Z],
\qquad \varepsilon_r=0\text{ outside }0\le r\le2n-2.
$$

The literal quadratic dependence of the moment gives

$$
E_j\mu_{i,r}=\frac{\varepsilon_r}{\binom{2n}{r}},
\qquad
\delta_j\mu_{i,r}
=\frac{2\varepsilon_{r-1}+a\varepsilon_{r-2}}{\binom{2n}{r}}.
\tag{14}
$$

Use the exact divided product rule

$$
\delta_j(fg)=(\delta_jf)g+(E_jf)\delta_jg.
$$

Closedness further gives

$$
\delta_j[X_i^{r-1}]Q_i
=[X_i^{r-1}]\delta_iQ_j=[X_i^r]Q_j.
$$

Substitution in (13) yields the entire corrected exchange equation

$$
\boxed{
\begin{aligned}
0={}&E_iQ_j
+\sum_{r=1}^{n}\frac{\varepsilon_r}{\binom{2n}{r}}[X_i^r]Q_j\\
&+\sum_{r=1}^{n}
\frac{2\varepsilon_{r-1}+X_j\varepsilon_{r-2}}{\binom{2n}{r}}
[X_i^{r-1}]Q_i.
\end{aligned}}
\tag{15}
$$

The denominator remains $\binom{2n}{r}$, even though the displayed alphabet $Z$ has $n-1$ variables. Replacing it by a smaller-row denominator would change the equation. Both terms in the numerator of the last line, and the dependence of every coefficient of $Q_i$ on $X_j$ and $Z$, are retained.

There is a compatibility identity, rather than an additional independent vanishing statement: on closed families, the expressions $F_{ij}=E_iQ_j+\delta_j\Psi_i(X_iQ_i)$ satisfy

$$
\delta_kF_{ij}=\delta_jF_{ik}\qquad(j,k\ne i).
\tag{16}
$$

This follows directly from (12) and commutation of the divided differences. Thus one should not count all transverse derivatives of (15) as unrelated new constraints.

## Exact remaining closure

The full original rectangle kernel is now in bijection with families $Q_i$ satisfying the following finite conditions:

* the original box bounds (6), with only the distinguished degree reduced by one;
* the closedness equations (8);
* permutation covariance (10);
* every corrected row equation (15).

The bijection is the explicit integration (9). Its inverse is $Q_i=\delta_iP$. Every original kernel has $P(0)=0$, because evaluating any zero row at the zero retained alphabet gives that value.

This is a global normalization with commuting lowering operators and no enlargement of the retained box. It avoids interpreting the noncommuting cumulant creation operators as a common conjugacy. It also does not turn the corrected row equations into ordinary polynomial divisibility or erase the earlier constant/cubic resonance: those equations remain present through (7) and (15).

No argument currently forces every bounded closed covariant family satisfying (15) to vanish, and no nonzero family satisfying all four conditions has been constructed. The full finite exchange closure, rectangle injectivity, and RC remain unresolved.
