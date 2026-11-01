# The higher-rank exterior-shadow gap

Date: 2026-11-01. Status: the sharp non-beta theorem and its eta-incidence consequences below have complete symbolic derivations, pending independent review. The theorem proves the proposed coefficient-rank-four improvement and extends it to every rank in the small-rank spectator range. It does not exclude coefficient rank three or prove the actual coefficient-span dimension inequality.

The unit [entry](../ENTRY.md) was reread in full. The accepted [first-shadow theorem](../../syk-r-charge-concentration-3/work/shadow-space-equality.md), [decomposability criterion](../../syk-r-charge-concentration-3/work/shadow-pencil-equality.md), and [higher-shadow numerical theorem](../../syk-r-charge-concentration-3/work/eta-fourth-shadow.md) are used as inputs. This extends the [rank-three shadow calculation](eta-rank-three-shadow.md); no finite physical-parameter enumeration or numerical rank calculation is used.

## The uniform theorem

Let $e\ge2$ and $3\le t\le e+1$. For a $t$-dimensional space

$$
L\subset\Lambda^eV,
$$

write

$$
r_j(L)=\dim\partial^jL,
\qquad M_j(e,t)=\sum_{i=0}^{t-1}\binom{e-i}j.
$$

As before, $L$ is beta if it is contained in $\Lambda^eH$ for an $(e+1)$-plane $H$. Binomial coefficients outside their natural range are zero.

**Theorem.** If $L$ is not beta, then

$$
\boxed{
r_j(L)\ge M_j(e,t)
+\binom{e-1}j-\binom{e-t+1}j
\qquad(1\le j<e).
}
\tag{1}
$$

The bound is sharp for every stated $(e,t,j)$ and can be attained simultaneously for all $j$. There is no claim that the construction below lists every equality case.

The endpoint conventions $r_0(L)=M_0(e,t)=t$ and $r_e(L)=M_e(e,t)=1$ make (1) valid at $j=0,e$ as well, with zero excess. For $t=3$, its excess is $\binom{e-2}{j-1}$, recovering the preceding note.

## The all-decomposable case

If all nonzero members of a non-beta $L$ are decomposable, the accepted alpha/beta classification gives

$$
L=\gamma\wedge U,
\qquad \deg\gamma=e-1,
\qquad \dim U=t,
$$

with $\gamma$ decomposable and its support disjoint from $U$. Its exact higher shadow is

$$
r_j(L)=t\binom{e-1}j+\binom{e-1}{j-1}.
$$

Hence

$$
r_j(L)-M_j(e,t)
=\sum_{i=2}^{t-1}
\left[\binom{e-1}j-\binom{e-i}j\right].
\tag{2}
$$

Every summand is nonnegative. The last one is exactly the excess required in (1). This proves that case, without requiring a generic contraction of an alpha space to remain non-beta.

## The endpoint in exterior degree

Fix $t$ and start the remaining induction at $e=t-1$. For $t=3,e=2$, a non-beta three-space of bivectors has collective vector support at least four; this gives the required first-shadow bound $r_1\ge4$.

Now take $t\ge4$, so $e=t-1\ge3$, and suppose $L$ contains a nondecomposable member. The accepted endpoint-contraction lemma states that a space of dimension $e+1$ on which generic contraction is noninjective consists entirely of decomposable forms. Thus for generic $v$ the space

$$
A=\iota_vL\subset\Lambda^{e-1}\ker v
$$

has dimension $e+1$. Put $d=e-1\ge2$. The actual contracted space has degree $d$ and dimension $d+2$; it need not be beta or avoid decomposable vectors.

Its canonical $d$-binomial expansion is

$$
d+2=\binom{d+1}d+\binom{d-1}{d-1}.
$$

The accepted numerical exterior-shadow inequality therefore gives, simultaneously for $0\le k\le d$,

$$
r_k(A)\ge\binom{d+1}{k+1}+\binom{d-1}k.
\tag{3}
$$

At $k=0,d$, these are the exact values $d+2$ and one. For $k=d+1$, both sides can be taken as zero.

Contraction by $v$ on the full $j$th shadow of $L$ has image $\partial^jA$ and kernel containing $\partial^{j-1}A$. Consequently

$$
r_j(L)\ge r_j(A)+r_{j-1}(A).
\tag{4}
$$

Combining (3) and (4) gives

$$
r_j(L)\ge\binom{d+2}{j+1}+\binom dj
=M_j(e,e+1)+\binom{e-1}j.
\tag{5}
$$

For $1\le j<e$, this is precisely (1) at $e=t-1$, because $\binom{e-t+1}j=\binom0j=0$. In particular, the rank-four base is

$$
e=3,\quad t=4:\qquad r_1(L)\ge8,\qquad r_2(L)\ge5.
\tag{6}
$$

These are structural bounds in exterior degree, not computations at physical $(q,N)$ values. The endpoint proof retains the entire contracted space rather than discarding it because its dimension exceeds its exterior degree.

## The induction above the endpoint

Assume $e\ge t$. If $L$ contains a fixed nondecomposable member $\omega$, generic contraction is injective on $L$ because $t\le e$. The accepted first-contraction criterion also implies that $\iota_v\omega$ is nondecomposable for generic $v$: otherwise closedness would make every first contraction decomposable or zero, forcing $\omega$ itself to be decomposable.

Thus the actual contracted space $A=\iota_vL$ has dimension $t$, exterior degree $e-1$, and is not beta. Apply the induction hypothesis to (4). Both the numerical minimum and its excess satisfy Pascal recursion:

$$
\begin{aligned}
M_j(e-1,t)+M_{j-1}(e-1,t)&=M_j(e,t),\\
\left[\binom{e-2}j-\binom{e-t}j\right]
+\left[\binom{e-2}{j-1}-\binom{e-t}{j-1}\right]
&=\binom{e-1}j-\binom{e-t+1}j.
\end{aligned}
$$

This proves (1). The all-decomposable possibility was handled separately in (2), so no assertion about preservation of non-beta spaces under arbitrary degeneration or contraction is needed.

## Simultaneous sharpness

Let $H$ have basis $u_1,\ldots,u_{e+1}$ and choose $z\notin H$. Take $L$ spanned by the $t-1$ coordinate $e$-forms whose supports are

$$
H\setminus\{u_i\},\qquad 1\le i\le t-1,
$$

and the additional coordinate $e$-form supported on

$$
(H\setminus\{u_1,u_2\})\cup\{z\}.
$$

The first $t-1$ forms have shadow dimension $M_j(e,t-1)$. Derivatives of the last form that remove $z$ already belong to the first two old shadows. Its derivatives retaining $z$ supply exactly $\binom{e-1}j$ new independent monomials. Therefore

$$
r_j(L)=M_j(e,t-1)+\binom{e-1}j
=M_j(e,t)+\binom{e-1}j-\binom{e-t+1}j.
\tag{7}
$$

Its total support has dimension $e+2$, so it is not beta. This proves simultaneous sharpness of (1) in an ambient space of the smallest possible non-beta support dimension. The exhibited space contains decomposable vectors; its role is to prove unrestricted sharpness, not to exhibit an eta-closed source.

## The coefficient-rank-four consequence

For $t=4$, the excess in (1) becomes

$$
\boxed{
\binom{e-1}j-\binom{e-3}j
=2\binom{e-3}{j-1}+\binom{e-3}{j-2}.
}
\tag{8}
$$

Thus the proposed rank-four formula holds for every $e\ge3$, with its initial case (6) fully retained.

Return to the physical eta setting

$$
q\ge9\text{ odd},\qquad e=q+3,\qquad
S\subset\Lambda^{q-1}Z,\qquad \dim Z=2q+2.
$$

On the accepted generic eta open, every nonzero vector in an eta-closed $S$ is nondecomposable. Its Hodge image $L\subset\Lambda^eZ^*$ is therefore not beta. The actual full eta rank is

$$
R(S)=r_3(L)+r_4(L),
$$

including both spectator summands. For coefficient rank four, (8) gives

$$
\boxed{
R(S)\ge F_q(4)
:=B_q(4)+\binom{q+3}4-\binom{q+1}4.
}
\tag{9}
$$

The gain over the unrestricted rank-four minimum is

$$
F_q(4)-B_q(4)
=2\binom{q+1}3+\binom{q+1}2>0.
\tag{10}
$$

Compared with the preceding rank-three budget $D_q$, the exact improvement is

$$
\boxed{F_q(4)-D_q=\binom{q+2}4>0.}
\tag{11}
$$

No assertion that every remaining raw source has rank at least four is used. Rank-three strata still use $D_q$.

## The all-rank eta budget

For the whole small-rank spectator range, summing (1) at $j=3,4$ gives

$$
\boxed{
F_q(t):=B_q(t)+\binom{q+3}4-\binom{q+5-t}4
=B_q(t-1)+\binom{q+3}4,
\qquad 3\le t\le q+4.
}
\tag{12}
$$

The second identity uses

$$
B_q(t)=\sum_{i=0}^{t-1}\binom{q+4-i}4
\qquad(t\le q+4).
$$

The budgets are nondecreasing, with exact increments

$$
F_q(t+1)-F_q(t)=\binom{q+5-t}4\ge0.
\tag{13}
$$

For an actual coefficient rank $t\ge3$, put $k=\min(t,q+4)$. Every $k$-subspace of an eta-closed coefficient span is eta-closed. Taking one such subspace and retaining the original unrestricted all-rank bound yields

$$
\boxed{
R(S)\ge\max\{B_q(t),F_q(k)\}.
}
\tag{14}
$$

At the endpoint,

$$
F_q(q+4)=\binom{q+5}5+\binom{q+3}4.
\tag{15}
$$

This supplies a higher budget for large coefficient-rank strata without replacing the actual span image by the full Grassmannian. The generic actual-net rank floor remains three, as proved in [the raw rank-two theorem](positive-label-rank-two.md).

## The remaining requirement

For the actual coefficient-span image $\Sigma_{t,r}(\Omega)$ of the full raw second-compound kernel, after the predecessor's uniform eta pruning, equations (12)–(14) impose a stronger lower bound on $r=R(S)$. Generic eta injection still requires

$$
\dim\Sigma_{t,r}(\Omega)<r
$$

for every remaining actual stratum. No such complete dimension estimate is proved here. The theorem also does not classify every equality case of (1); removing the displayed decomposable minimizer does not justify adding one to (12).

The complete incoming quotient, eta boundary, spectator contribution, and primitive repair remain those of the established actual incidence. These exterior-shadow inequalities do not substitute the quadratic body shadow for $R(S)$ and do not establish a first-wall or RC conclusion by themselves.
