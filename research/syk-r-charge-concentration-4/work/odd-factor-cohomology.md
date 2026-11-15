# Cohomology under an even multiplier of an odd factor

Date: 2026-11-15. Status: the exact module sequences, positive Hilbert-series identity, and structured-family exclusion below have complete derivations; independent review is pending. They do not decide generic RC.

The [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. The predecessor already excludes fixed-core Lefschetz constructions in [fixed-core-lefschetz-obstruction.md](../../syk-r-charge-concentration-2/work/fixed-core-lefschetz-obstruction.md), and disjoint tensor constructions through the [exact width identity](../../syk-r-charge-concentration-2/work/uniform-wall-bootstrap.md#exact-limit-of-disjoint-seed-transfer). Those results are retained without a new calculation. The present observation concerns an arbitrary odd factor with full, growing support on the same space as its even multiplier. It gives the complete positive cohomology comparison, including all incoming boundaries.

## Exact factor sequence

Let $E=\Lambda V$, $\dim V=N$, and take

$$
0\ne D\in E^d,\qquad B\in E^{q-d},\qquad C=BD,
\qquad 1\le d<q,\quad d,q\text{ odd}.
$$

No disjoint-support, symplectic, genericity, or rank assumption is imposed on $D$ or $B$. Put

$$
J=(D),\qquad Q=J/BJ=(D)/(C),\qquad
Z_D=\operatorname{Ann}_E(D),\qquad Z_C=\operatorname{Ann}_E(C).
$$

Since $D^2=0$ and $B$ is even,

$$
BJ\subseteq J\subseteq Z_D\subseteq Z_C.
$$

Consequently there are exact graded-module sequences

$$
0\longrightarrow Q\longrightarrow H_C
\longrightarrow Z_C/J\longrightarrow0,
\tag{1}
$$

and, in every physical degree $p$,

$$
0\longrightarrow H_D^p\longrightarrow (Z_C/J)^p
\xrightarrow{\ D\ }
\ker\!\left[B:J^{p+d}\longrightarrow J^{p+q}\right]
\longrightarrow0.
\tag{2}
$$

For (2), multiplication by $D$ is well defined modulo $J$ because $D^2=0$. Its kernel is exactly $Z_D/J$. Every $z\in J^{p+d}$ is $D\alpha$ for some $\alpha\in E^p$, and $Bz=0$ is precisely $C\alpha=0$, proving surjectivity. The degree-$d$ arrow is a graded map with the usual exterior sign; the displayed degreewise sequence is independent of that convention.

In particular the actual lower-factor cohomology survives as a subquotient of $H_C$. A canonical embedding $H_D\hookrightarrow H_C$ is not asserted: the intervening extension in (1) need not split as an exterior module.

## Positive cohomology identity

The principal ideal $J$ has a perfect pairing between degrees $a$ and $N+d-a$. For $D\alpha\in J^a$ and $D\beta\in J^{N+d-a}$, define

$$
\langle D\alpha,D\beta\rangle_D
=\operatorname{top}(D\alpha\beta).
\tag{3}
$$

It is well defined: changing either preimage by an element annihilated by $D$ leaves the product zero. It is nondegenerate because the top pairing identifies $(J^a)^*$ with $E^{N-a}/Z_D^{N-a}$, and multiplication by $D$ identifies the latter quotient with $J^{N+d-a}$. Multiplication by the even form $B$ is self-adjoint for (3).

Thus the kernel in (2) is dual to the cokernel of

$$
B:J^{N-p-q+d}\longrightarrow J^{N-p},
$$

which is exactly $Q^{N-p}$. Taking dimensions in (1) and (2) gives the pointwise identity

$$
\boxed{h_C^p=h_D^p+\dim Q^p+\dim Q^{N-p}.}
\tag{4}
$$

Equivalently, with $P_A(t)=\sum_p h_A^pt^p$ and $\operatorname{Hilb}Q(t)=\sum_p\dim Q^pt^p$,

$$
\boxed{P_C(t)=P_D(t)+\operatorname{Hilb}Q(t)
+t^N\operatorname{Hilb}Q(t^{-1}).}
\tag{5}
$$

Every coefficient on the right is nonnegative. These are identities for the same actual forms $D,B$, with their correlated ideal action retained. In particular

$$
h_C^p\ge h_D^p
$$

in every degree. Knowing concentration for $D$ does not control the two extra contributions, and replacing multiplication by $B$ on $J$ by its action on $H_D$ would omit them.

## Uniform low-degree class

For $0\le k<q-d$, the ideal $BJ=(C)$ has no component in degree $d+k<q$. Sequence (1) therefore injects

$$
J^{d+k}\hookrightarrow H_C^{d+k}.
$$

For every nonzero $d$-form $D$, one has

$$
\dim J^{d+k}\ge\binom{N-d}{k}.
$$

Indeed choose a $d$-plane $A$ on which the coefficient of $D$ is nonzero, and write $V=A\oplus W$. The composition of multiplication by $D$ on $\Lambda^kW$ with projection onto $\Lambda^dA\otimes\Lambda^kW$ is a nonzero scalar multiple of the identity. Therefore

$$
\boxed{h_C^{d+k}\ge\binom{N-d}{k}
\qquad(0\le k<q-d).}
\tag{6}
$$

In particular $h_C^d\ge1$ and $h_C^{d+1}\ge N-d$. This uses $q-d\ge2$, which follows from the odd parities and strict inequality $q>d$.

## Displayed RC exclusion

Every coefficient of the form above fails the displayed nonzero-index RC profile whenever

$$
\boxed{N>q+2d.}
\tag{7}
$$

To see this, degree $d$ lies strictly below the lower closed-window boundary $L=(N-q)/2$ and has nonzero cohomology by (6). For even $N$, every residue index is nonzero, so this already violates RC. For odd $N$, the only zero-index residue is $L\pmod q$, as recorded in the problem statement. If $d$ is not in that residue, the same conclusion holds. If it is, $L-d$ is a positive multiple of $q$, hence $d+1<L$; degree $d+1$ has nonzero cohomology by (6) and is in a nonzero-index residue. Thus the argument does not mistake a free tied-sector class for a counterexample to the displayed condition.

For every odd $q\ge5$, the proposed direct reduction

$$
C_q=\beta^{(q-3)/2}D_3
$$

therefore fails for every $N>q+6$, with arbitrary two-form $\beta$ and arbitrary nonzero cubic $D_3$ on the entire $N$-dimensional space. The cubic need not be confined to a fixed core, and its own cohomology may satisfy cubic RC. The same conclusion holds with any even $(q-3)$-form in place of the Lefschetz power.

The excluded family is a proper structured family of coefficients. It gives no generic RC counterexample, and it does not exclude a degree-raising construction with several genuinely mixed odd factors. A viable general degree-raising argument must address the extra module $Q$ in (5), or leave this common-odd-factor family altogether.
