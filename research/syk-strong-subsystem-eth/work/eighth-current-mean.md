# Scalar mean of the eighth current

Status: the exact scalar expectation has leading value $10485760L^{-3}I$, with error $O(L^{-4})$. The constant Gaussian regression of the fourth-current column is also identified exactly. These are consequences of the retained finite-order rooted moment theorem; no previous enumeration was rerun. They do not establish concentration of the random current. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Use variance-one quartic Gaussian SYK $G$ on $L$ Majoranas, $\delta=\operatorname{ad}_G$, and

$$
z_{4,i}=-\frac12\delta^4\gamma_i,
\qquad Q_4=\sum_i z_{4,i}^2.
$$

## Mean

The [current hierarchy](sixth-current-hierarchy.md) gives the exact identity

$$
\mathbb E Q_4=\frac{m_{L,1,8}}{4L^3}I,
\tag{1}
$$

where $m_{L,1,8}$ is the annealed eighth single-Majorana moment of $\operatorname{ad}_{\sqrt L G}$. Scalarity holds term by term after Wick pairing: all quartet supports occur evenly, so the final Clifford support in $Q_4$ is empty. The coefficient is then determined by the normalized trace and permutation symmetry among the root indices.

The proved [rooted moment recurrence and finite-order error](dynamical-limit.md) state

$$
a_{r+1}=\sum_{k=0}^r a_{r-k}b_k,
\qquad
b_k=\sum_{i+j+\ell=k}
\frac{(2k)!}{(2i)!(2j)!(2\ell)!}a_i a_j a_\ell,
\qquad
m_{L,1,2r}=16^ra_r+O_r(L^{-1}).
\tag{2}
$$

Here $a_0=1$, $a_1=1$, $a_2=4$, and $a_3=37$. At the required order,

$$
b_0=1,\qquad b_1=3,\qquad
b_2=3\cdot4+3\cdot6=30,
$$

and

$$
b_3=3\cdot37+6\cdot15\cdot4+90=561.
$$

Therefore

$$
a_4=37+4\cdot3+30+561=640,
\qquad 16^4a_4=41943040.
\tag{3}
$$

This agrees with the already retained rooted-count table and requires no new computation. Equations (1)–(3) give

$$
\boxed{\quad
\mathbb E Q_4=
\left(\frac{10485760}{L^3}+O(L^{-4})\right)I.
\quad}
\tag{4}
$$

In particular $\|L^3\mathbb E Q_4-10485760I\|=O(L^{-1})$. The retained finite-order error theorem, rather than an asymptotic numerical fit, supplies the remainder.

## Constant column regression

Let $j_LI=\mathbb E Q_2$, where

$$
Q_2=\frac14\sum_i(\delta^2\gamma_i)^\dagger\delta^2\gamma_i.
$$

Wick pairing in $\delta^4\gamma_i$ leaves Clifford support $\{i\}$, so $\mathbb E\delta^4\gamma_i=c_L\gamma_i$ with $c_L$ independent of $i$. The Liouvillian $\delta$ is self-adjoint on Hilbert–Schmidt space. Consequently

$$
j_L=\frac L4\mathbb E\tau(\gamma_i\delta^4\gamma_i)
=\frac L4c_L.
$$

Thus the zeroth Gaussian chaos of the column is exactly

$$
\boxed{\qquad
\Pi_0z_{4,i}=-\frac{2j_L}{L}\gamma_i.
\qquad}
\tag{5}
$$

Using the exact fourth-current mean from [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md), write $j_L=4a_L$ with

$$
a_L=\frac{64}{L}
-\frac{144}{L(L-1)}
-\frac{192}{L(L-1)(L-2)}
+\frac{384}{L(L-1)(L-2)(L-3)}.
$$

Equation (5) is equivalently $\Pi_0z_{4,i}=-(8a_L/L)\gamma_i=-(512L^{-2}+O(L^{-3}))\gamma_i$. Its own squared column is

$$
\sum_i(\Pi_0z_{4,i})^2
=\frac{4j_L^2}{L}I
=\left(\frac{262144}{L^3}+O(L^{-4})\right)I.
\tag{6}
$$

This is only one orthogonal Gaussian component of the mean in (4). The second- and fourth-chaos column components still contribute to that mean, and their realization-dependent products must be controlled separately.
