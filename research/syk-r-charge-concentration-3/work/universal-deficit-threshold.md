# A uniform first-row deficit threshold

Date: 2026-10-28. Status: the following consequence of the established buffer theorem and the exact one-site mapping cone has a complete derivation. It strengthens the earlier determinant-depth exclusion, but does not prove first-wall vanishing or RC.

## Statement

Let $q\ge3$ be odd, $N=3q+3$, and $p=q+1$. Let $h_{m,\lambda}$ denote the matching multiplicity in the actual universal cohomology, with

$$
|\lambda|=qm+2q+2,\qquad\lambda_1\le N,
\qquad \nu=\lambda'.
$$

Every nonzero constituent satisfies

$$
\boxed{m+1-\nu_1\ge q+2,
\qquad\ell(\lambda)=\nu_1\le m-q-1.}
\tag{1}
$$

For odd $q\ge5$, the [tail theorem](matching-ray-threshold.md) supplies the simultaneous restriction

$$
\boxed{\ell(\lambda)\le m-q-1,
\qquad \tau_q(\lambda)\ge7q+2.}
\tag{2}
$$

The deficit $m+1-\nu_1$ is unchanged by inserting a length-$q$ matching row and increasing $m$ by one. Thus (1) excludes whole infinite row-insertion rays, including every coefficient channel in the relevant total isotypic component. It is not merely a bound on the original coefficient degree $m$.

## The endpoint coefficient input

The [buffer division theorem](../../syk-r-charge-concentration-2/work/buffer-universal-cycle-division.md) proves universal exactness at physical degree $q+r$ and coefficient degree $k\ge1$ whenever

$$
0\le r<q,
\qquad
n\ge\max(2q+r+k,\ q+r+2k-2).
\tag{3}
$$

Apply it with $n=3q+2$ and $r=1$. For $1\le k\le q+1$,

$$
2q+1+k\le3q+2,
\qquad q+2k-1\le3q+1<3q+2.
$$

Consequently, for the universal odd form $Y$ on a $(3q+2)$-space,

$$
\boxed{\mathcal H_Y^{k,q+1}=0
\qquad(0\le k\le q+1).}
\tag{4}
$$

The coefficient-degree-zero case follows directly: a constant form killed by multiplication by every $q$-form is zero, since $3q+2\ge(q+1)+q$. This endpoint application does not invoke the strict-lower coefficient theorem, whose dimension hypothesis would fail here.

## Transfer to every coefficient degree

Write $V=\mathbb Cu\oplus W$, where $\dim W=3q+2$, and decompose the full universal coefficient as

$$
C=Y+u\wedge B,
\qquad Y\in\Lambda^qW,
\quad B\in\Lambda^{q-1}W.
$$

Let $P$ be the polynomial ring in the independent even-form coefficients of $B$. The exact [all-deficit mapping cone](universal-capelli-threshold.md) gives, for $s,k\ge0$,

$$
\mathcal H_C^{s+k,q+1}[-s]
\cong
\ker\left[
B:P_s\otimes\mathcal H_Y^{k,q+1}
\longrightarrow P_{s+1}\otimes\mathcal H_Y^{k,2q}
\right].
\tag{5}
$$

Here $[-s]$ denotes original $u$ weight $-s$. The vanishing of the left cokernel in the mapping cone uses the already established all-degree universal $\mathcal H_Y^q=0$ on this dimension, exactly as in that source. No additional assertion about the even action is introduced.

The determinant-dual $u$ exponent of (5) is $s+1$. A highest vector of a total partition $\nu$ in degree $m$ therefore lies in this block with

$$
s=\nu_1-1,\qquad k=m+1-\nu_1.
$$

Every nonzero polynomial total partition has $\nu_1\ge1$, while the chain space has $\nu_1\le m+1$, so $s,k\ge0$. If $k\le q+1$, (4) makes the source on the right of (5) zero. Hence no highest cohomology vector of that type exists. This excludes every multiplicity of the entire total type and proves (1).

## Remaining range

The same argument retains a uniform range beyond the first wall. For physical degree $p=q+1$ and every $N\ge3q+3$, put

$$
L(N,q)=\min\left(N-2q-2,\left\lfloor\frac{N-q}{2}\right\rfloor\right).
\tag{6}
$$

Buffer division on the $(N-1)$-dimensional one-site complement gives $\mathcal H_Y^{k,q+1}=0$ for $0\le k\le L(N,q)$. The inherited universal degree-$q$ vanishing still removes the left cokernel. Thus every surviving total constituent in physical degree $q+1$ satisfies

$$
\boxed{m+1-\nu_1\ge L(N,q)+1,
\qquad\ell(\lambda)\le m-L(N,q).}
\tag{7}
$$

For odd $q\ge5$, its simultaneous tail restriction is $\tau_q(\lambda)\ge N+4q-1$. This is the earlier tail theorem with $r=N-q-1$. Equation (1) is the specialization $L(3q+3,q)=q+1$.

The earlier [normalized-slice proof](universal-normal-slice.md) remains valid and supplies an independent finite-transfer mechanism, the exact induced normal pairing, and a common-annihilator theorem. Its numerical deficit bound $m+1-\nu_1\ge4$ is sharpened by (1).

For $k\ge q+2$, the endpoint module in (5) need not be covered by buffer division. The required universal even-action injection is still unproved in those degrees. Neither (1) nor (2) bounds all possible deficits or tails. No nonzero matching class, generic counterexample, or complete RC range follows.

This deduction uses the existing all-parameter buffer proof without a new finite-instance check, enumeration, or independent audit. Current-unit files alone were written; no result file or commit was changed.
