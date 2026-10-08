# Type obstruction for a symplectic cone

This note independently derives the residual kernel and a type obstruction for the special family below. The upstream [symplectic Schur note](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and [its independent review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) were read for conventions and comparison. Their dimensions differ from the present setup; their numerical certificates were not replayed. No accepted file was changed.

## Setup

Let \(q=2k+1\ge3\), let \(m=3k+2\), and let

\[
V=W\oplus\mathbb Cz,\qquad \dim W=2m=3q+1,\qquad \dim V=3q+2.
\]

Fix a symplectic two-form \(\omega\in\Lambda^2W\), write \(L=\omega\wedge-\), and set

\[
C=\eta+z\wedge\omega^k,\qquad \eta\in\Lambda^qW.
\]

We study degree \(p=q+1\). This is the lower endpoint \((N-q)/2\), belonging to the zero-index residue at this odd \(N\). Therefore an obstruction here excludes the proposed minimal endpoint-kernel witness; it does not refute fixed-\(N\) RC or GCW.

The Lefschetz map

\[
L^k:\Lambda^{q+1}W\longrightarrow\Lambda^{2q}W
\]

is an isomorphism, since \(m-(q+1)=k\). Define

\[
B_\eta(v)=\eta\wedge v,\qquad
F_\eta=(L^k)^{-1}B_\eta,\qquad
R_\eta(v)=\eta\wedge F_\eta(v),
\qquad v\in\Lambda^qW.
\]

Under the top-wedge pairings, \(R_\eta\) is the residual symmetric form, up to the common sign used for the Schur complement.

## Exact kernel and incoming boundary

For \(u\in\Lambda^{q+1}W\) and \(v\in\Lambda^qW\),

\[
C\wedge(u+z\wedge v)
=\eta\wedge u+z\wedge(L^ku-\eta\wedge v).
\]

Thus

\[
\ker(d_C|_{\Lambda^{q+1}V})
\cong\ker R_\eta,\qquad
v\longmapsto F_\eta(v)+z\wedge v.
\]

For every \(w\in W\),

\[
F_\eta(L^kw)=\eta\wedge w,\qquad F_\eta(\eta)=0.
\]

The first equality uses the invertibility of \(L^k\); the second uses \(\eta^2=0\). Hence the forced residual kernel is

\[
K_\eta=L^kW+\mathbb C\eta\subseteq\ker R_\eta.
\]

It is exactly the image of the incoming boundaries under the displayed kernel identification: \(C\wedge w\) corresponds to \(L^kw\), and \(C\wedge z\) corresponds to \(-\eta\). Consequently

\[
H_C^{q+1}\cong\ker R_\eta/K_\eta.
\]

The map \(L^k:W\to\Lambda^qW\) is injective. Therefore

\[
\dim K_\eta=
\begin{cases}
2m+1,&\eta\notin L^kW,\\
2m,&\eta\in L^kW.
\end{cases}
\]

In particular, if \(\eta\notin L^kW\), the incoming map \(C\wedge-:V\to\Lambda^{q+1}V\) is injective. This also follows directly: \(C\wedge(w+az)=0\) implies \(L^kw=a\eta\), forcing \(a=w=0\).

## Exact invariance under a linear shift

For \(\ell\in W\), put \(\eta'=\eta+L^k\ell\). Then

\[
F_{\eta'}(v)=F_\eta(v)+\ell\wedge v.
\]

Expanding the residual operator gives

\[
\begin{aligned}
R_{\eta'}(v)
&=\eta\wedge F_\eta(v)
  +\eta\wedge\ell\wedge v
  +L^k\ell\wedge F_\eta(v)
  +L^k\ell\wedge\ell\wedge v\\
&=R_\eta(v).
\end{aligned}
\]

Indeed the last term is zero and the middle terms cancel because \(\eta\wedge\ell=-\ell\wedge\eta\) and \(L^kF_\eta(v)=\eta\wedge v\). Moreover \(K_{\eta'}=K_\eta\). Thus both the residual operator and its quotient by the incoming boundary depend only on \(\eta\bmod L^kW\).

This is also consistent with the linear change \(z\mapsto z+\ell\) in the full cone.

## Pure type obstruction

Choose a decomposition \(W=X\oplus Y\), with \(\dim X=\dim Y=m\), for which \(\omega\) has bidegree \((1,1)\). Suppose

\[
\eta=\eta_X+\eta_Y,\qquad
0\ne\eta_X\in\Lambda^qX,\qquad
0\ne\eta_Y\in\Lambda^qY.
\]

No conjugation or positivity hypothesis is required. In particular, the result applies when the two summands are a nonzero holomorphic form and its antiholomorphic conjugate.

Consider the source bidegree \((k,k+1)\). Its two images under \(B_\eta\) have distinct bidegrees \((m-1,k+1)\) and \((k,m)\). Therefore its kernel is exactly

\[
D_{k,k+1}
=
\ker\!\left(\eta_X\wedge-:\Lambda^kX\to\Lambda^{m-1}X\right)
\otimes
\ker\!\left(\eta_Y\wedge-:\Lambda^{k+1}Y\to\Lambda^mY\right).
\]

To justify the tensor-product equality, the two component kernels in the source are \((\ker f)\otimes\Lambda^{k+1}Y\) and \(\Lambda^kX\otimes(\ker g)\); their intersection is \((\ker f)\otimes(\ker g)\). The first component map has rank at most \(m\), and the second has rank exactly one by perfect top-wedge pairing and \(\eta_Y\ne0\). Hence

\[
\dim D_{k,k+1}
\ge
\left(\binom mk-m\right)
\left(\binom m{k+1}-1\right).
\]

The swapped bidegree gives a second kernel \(D_{k+1,k}\) with the same lower bound. These subspaces have distinct bidegrees, so their sum \(D\) is direct.

Every vector in \(D\) belongs to \(\ker B_\eta\), hence to \(\ker R_\eta\). We next check that \(D\cap K_\eta=0\), so these are genuine cohomology classes rather than incoming boundaries.

The space \(L^kW\) has bidegrees \((k+1,k)\) and \((k,k+1)\), while \(\eta\) has the distinct extreme bidegrees \((q,0)\) and \((0,q)\). Thus a vector of \(D\cap K_\eta\) must equal \(L^kw\). Its membership in \(\ker B_\eta\) gives

\[
0=B_\eta(L^kw)=L^k(\eta\wedge w),
\]

and the Lefschetz isomorphism forces \(\eta\wedge w=0\).

Write \(w=w_X+w_Y\). The four terms of \(\eta\wedge w\) have bidegrees

\[
(q+1,0),\quad(q,1),\quad(1,q),\quad(0,q+1).
\]

They are distinct since \(q\ge3\). The two cross terms \(\eta_X\wedge w_Y\) and \(\eta_Y\wedge w_X\) force \(w_Y=w_X=0\), since both pure components are nonzero. This proves the required disjointness.

We obtain the unconditional bound within this special family:

\[
\boxed{\displaystyle
h_C^{q+1}\ge
2\left(\binom mk-m\right)
\left(\binom m{k+1}-1\right),
\qquad m=3k+2.}
\]

It is positive for every \(k\ge2\), equivalently every odd \(q\ge5\). Some values are

| \(q\) | \(m\) | Lower bound for \(h_C^{q+1}\) |
| --- | --- | --- |
| \(5\) | \(8\) | \(2200\) |
| \(7\) | \(11\) | \(101332\) |
| \(9\) | \(14\) | \(3949974\) |

At \(q=3\), this bound is zero and gives no conclusion. By the exact shift invariance, the same bounds hold after adding any term \(L^k\ell\) to \(\eta_X+\eta_Y\).

## One nonzero pure component

If \(\eta=\eta_X\ne0\) and \(\eta_Y=0\), there is also a direct obstruction, including \(q=3\). For a source vector of bidegree \((a,b)\), \(a+b=q\), the possible bidegree of \(F_\eta(v)\) is

\[
(a+q-k,b-k).
\]

This follows because the inverse of \(L^k\) decreases both bidegrees by \(k\); if either resulting degree is impossible, the vector is zero. Multiplication by \(\eta_X\) then puts \(R_\eta(v)\) in bidegree

\[
(a+2q-k,b-k)=(a+m,b-k).
\]

Thus \(R_\eta(v)=0\) whenever \(a\ge1\). Its rank is at most the dimension \(\binom mq\) of the pure-\(Y\) source. Since \(\eta_X\notin L^kW\), the incoming boundary has dimension \(2m+1\), and

\[
h_C^{q+1}\ge
\binom{2m}{q}-\binom mq-(2m+1)>0.
\]

For positivity, the killed source already contains the bidegree \((1,q-1)\) of dimension \(m\binom m{q-1}>2m+1\). The swapped one-component case is identical. If \(\eta=0\), then \(R_\eta=0\) and \(\dim K_\eta=2m\).

## Primitive inverse formula

For possible further calculations, let \(\Lambda\) be the symplectic lowering operator normalized by

\[
\Lambda(L^a\rho_\ell)
=a(m-\ell-a+1)L^{a-1}\rho_\ell
\]

for primitive \(\rho_\ell\). The source decomposition is

\[
\Lambda^{q+1}W
=\bigoplus_{j=0}^{k+1}L^jP^{2k+2-2j}.
\]

Let \(P_j\) denote the corresponding source projector. On the target component \(L^{k+j}P^{2k+2-2j}\), repeated lowering gives

\[
\Lambda^k(L^{k+j}\rho)
=
\left(\frac{(k+j)!}{j!}\right)^2L^j\rho.
\]

Consequently

\[
\boxed{\displaystyle
F_\eta(v)
=\sum_{j=0}^{k+1}
\left(\frac{j!}{(k+j)!}\right)^2
P_j\Lambda^k(\eta\wedge v).}
\]

The projectors can be formed from \(L\Lambda\), whose source eigenvalue on the \(j\)-th summand is \(j(k+j+1)\); these eigenvalues are distinct. This is an exact inverse formula, without a positivity claim about the resulting symmetric residual pairing.
