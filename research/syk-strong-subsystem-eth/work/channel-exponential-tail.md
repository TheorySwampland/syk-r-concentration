# Exponential channel transfer tail

Status: a simultaneous bound at every commutator order gives exponential energy-transfer tails for the cubic conjugation channel, uniformly over all coherent vectors in any resonant source window. It supplies operator-valued tightness. It does not give small mass in short target intervals. A final construction shows why even uniform exact-eigenstate convergence of every fixed transfer moment would not, by itself, supply that stronger coherent conclusion. The new derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The supplied all-order Jacobian theorem is the same input used by the [fourth-moment bound](channel-fourth-moment.md); the argument here removes the degree-projection constants through an integral reconstruction.

## Integral Euler reconstruction

Let $Z_i$ be arbitrary odd Clifford polynomials and let $D_{ij}=\partial_jZ_i=\tfrac12\{\gamma_j,Z_i\}$. Write $T_\rho(\Gamma_S)=\rho^{|S|}\Gamma_S$, $0\le\rho\le1$, for the completely positive unital Clifford noise map. It is the average of independent Majorana sign changes of mean $\rho$. On the full spin representation those sign changes are Clifford automorphisms, including ones that interchange parity sectors.

Clifford Euler reconstruction gives the exact operator-column identity

$$
\boxed{\quad
Z_{\rm col}=\left(\int_0^1 T_\rho^{\rm block}(D)\,d\rho\right)\gamma_{\rm col},
\qquad
\|Z_{\rm col}\|\le\sqrt L\,\|D\|.
\quad}
\tag{1}
$$

Indeed, for an odd homogeneous component of degree $s$, its derivative has degree $s-1$, and $\int_0^1\rho^{s-1}d\rho=1/s$ is the Euler reconstruction coefficient. Complete positivity makes the noise map contractive on the auxiliary operator matrix. Finally $\|\gamma_{\rm col}\|=\sqrt L$. Formula (1) is valid without a degree-dependent constant, even when $Z_i$ has components of many odd degrees.

## Simultaneous commutator bound

Let $G$ be variance-one quartic SYK on $L$ Majoranas, $\delta=\operatorname{ad}_G$, and set

$$
J_L=\sqrt{\frac{L^3}{6\binom L4}},\qquad
\kappa_L=133J_L,\qquad a_L=\sqrt L\,\kappa_L.
$$

The supplied [Cai–Zhan–Zlokapa source](../input/arxiv-2610.05953v1/source/main.tex), Corollary `cor:jacobian_high_probability` and its proof, supplies one event of probability at least $1-2e^{-L}$ on which

$$
\|F_m\|\le\kappa_L^m,
\qquad
(F_m)_{ij}=\frac{(-1)^m}{2m!}\{\gamma_j,\delta^m\gamma_i\},
\qquad m\ge1.
$$

Its proof covers every $m$, not just fixed order. Apply (1) to $Z_i=\delta^m\gamma_i$. Since $Z_i^\dagger=(-1)^mZ_i$, the row and column have equal norms. Thus, simultaneously for every $m\ge0$,

$$
\boxed{\quad
\left\|\sum_i(\delta^m\gamma_i)^\dagger(\delta^m\gamma_i)\right\|
\le L(m!)^2\kappa_L^{2m}.
\quad}
\tag{2}
$$

For $m=0$ this is the exact identity $\sum_i\gamma_i^2=LI$.

Let $\Gamma_{ijk}=i\gamma_i\gamma_j\gamma_k$ and define the normalized cubic commutator column

$$
W_m=\binom L3^{-1/2}(\delta^m\Gamma_T)_{|T|=3},
\qquad \mathcal K_{2m,3}=W_m^\dagger W_m.
$$

Put $b_m=\binom{m+2}{2}$ and $c_L=L^3/[L(L-1)(L-2)]$. The product rule and (2) give

$$
\boxed{\quad
\|W_m\|\le\sqrt{c_L}\,m!b_m\kappa_L^m,
\qquad
\|\mathcal K_{2m,3}\|\le c_L(m!b_m)^2\kappa_L^{2m},
\quad m\ge0.
\quad}
\tag{3}
$$

For clarity, the Leibniz expansion has one term for each $r+s+t=m$, with coefficient $m!/(r!s!t!)$. The column indexed by all ordered triples of the product $(\delta^r\gamma_i)(\delta^s\gamma_j)(\delta^t\gamma_k)$ has norm at most

$$
L^{3/2}r!s!t!\kappa_L^m
$$

by three successive positive sums. Restricting to distinct triples decreases the squared column. All $b_m$ terms have the same resulting bound after multiplying their multinomial coefficient. Dividing by $\sqrt{L(L-1)(L-2)}$ proves (3); ordered and unordered normalized columns have the same squared operator. No indexwise norm union bound or moment-dependent probability event is used.

The constants $a_L$ are bounded as $L\to\infty$ and tend to $266$. Their large numerical value is inherited from the supplied Jacobian estimate and is not optimized here.

## Coherent transfer tail

Let

$$
P_{E,w}=\mathbf1_{[E-w/\sqrt L,E+w/\sqrt L]}(G),
\qquad w\ge0.
$$

On the same event, for every $E\in\mathbb R$, every $w\ge0$, and every $0<t<2/a_L$,

$$
\boxed{\quad
P_{E,w}\Sigma_3\!\left(e^{t\sqrt L|G-E|}\right)P_{E,w}
\le
\frac{2c_Le^{tw}}{(1-a_Lt/2)^6}P_{E,w}.
\quad}
\tag{4}
$$

Consequently, simultaneously for all $R\ge0$,

$$
\boxed{\quad
P_{E,w}\Sigma_3\!\left(\mathbf1_{\{\sqrt L|G-E|\ge R\}}\right)P_{E,w}
\le
\frac{2c_L}{(1-a_Lt/2)^6}e^{-t(R-w)}P_{E,w}.
\quad}
\tag{5}
$$

These are coherent operator inequalities: the source vector may depend on the bath and may superpose arbitrarily many levels within its source window.

To prove (4), sum the commutator series using (3). For real $s$ with $a_L|s|<1$, the normalized column

$$
\mathcal W(s)=\binom L3^{-1/2}
\left(e^{s\sqrt L G}\Gamma_Te^{-s\sqrt L G}\right)_T
$$

satisfies

$$
\|\mathcal W(s)\|
\le\sqrt{c_L}\sum_{m\ge0}b_m(a_L|s|)^m
=\frac{\sqrt{c_L}}{(1-a_L|s|)^3}.
\tag{6}
$$

For each $T$,

$$
e^{s\sqrt L(G-E)}\Gamma_TP_{E,w}
=\left(e^{s\sqrt L G}\Gamma_Te^{-s\sqrt L G}\right)
e^{s\sqrt L(G-E)}P_{E,w}.
$$

The rightmost factor has norm at most $e^{|s|w}$. Squaring the column and choosing $s=\pm t/2$ therefore bounds the two positive operators with exponent $\pm t\sqrt L(G-E)$. The scalar functional-calculus inequality $e^{t|x|}\le e^{tx}+e^{-tx}$ proves (4). Applying $\mathbf1_{|x|\ge R}\le e^{-tR}e^{t|x|}$ proves (5).

## Fixed degree and the squared cubic channel

The same proof applies to conjugation by every fixed-degree Clifford monomial. For degree $q\ge1$, replace $b_m$ by $\binom{m+q-1}{q-1}$ and $c_L$ by $c_{L,q}=L^q/(L)_q$, where $(L)_q=L(L-1)\cdots(L-q+1)$. The bound in (4) becomes

$$
P_{E,w}\Sigma_q\!\left(e^{t\sqrt L|G-E|}\right)P_{E,w}
\le\frac{2c_{L,q}e^{tw}}{(1-a_Lt/2)^{2q}}P_{E,w}.
\tag{7}
$$

Indeed, the generating function of the number of $q$-factor Leibniz terms is $(1-z)^{-q}$. No assumption about parity of $q$ enters this product argument.

The exact identity $\Sigma_3^2=\sum_{r=0}^3p_r\Sigma_{6-2r}$ from [conditional observability](conditional-observability.md) therefore gives, for $L\ge6$,

$$
P_{E,w}\Sigma_3^2\!\left(e^{t\sqrt L|G-E|}\right)P_{E,w}
\le\frac{2c_{L,6}e^{tw}}{(1-a_Lt/2)^{12}}P_{E,w}.
\tag{8}
$$

The degree-zero term is the identity channel and is bounded directly on the source window. Thus both positive channels entering the observability criterion have coherent exponential transfer tails on the same event.

## Moment consequence

For an exact bath eigenspace, (3) also gives

$$
P_E\Sigma_3((G-E)^{2m})P_E
=P_E\mathcal K_{2m,3}P_E
\le c_L(m!b_m)^2\kappa_L^{2m}P_E.
\tag{9}
$$

Thus every normalized transfer measure is uniformly exponentially tight after scaling energy by $\sqrt L$. The same conclusion holds for every coherent resonant source window by (4). In particular, a future operator moment-convergence theorem will not need a separate high-energy tightness argument. These upper bounds do not identify the moments: already at order six the [positive current hierarchy](sixth-current-hierarchy.md) isolates an additional operator concentration problem.

## Why eigenspace moments are a distinct requirement

Uniform convergence of every fixed moment against every exact source eigenstate is still weaker than the operator-valued interval mass required by [conditional observability](conditional-observability.md). The following elementary completely positive channel demonstrates the distinction. It is not a quartic SYK ensemble or its Clifford channel.

Take two $D$-dimensional spaces. On the source let $H_{\rm s}$ be diagonal with distinct energies $E_j=\eta_Du_j/\sqrt L$, where $u_j\in[-1,1]$ and $\eta_D\to0$. On the target let $H_{\rm t}$ be diagonal with energies $x_r/\sqrt L$, where $x_r=-1+(2r-1)/D$ are uniform quantiles. Let $F_D$ be the Fourier unitary and put

$$
\Phi_D(X)=F_D^\dagger XF_D.
$$

Every entry of $F_D$ has squared modulus $1/D$. Therefore, for each fixed polynomial $p$,

$$
\sup_j\left|
\langle e_j,\Phi_D(p(\sqrt L(H_{\rm t}-E_j)))e_j\rangle
-\frac12\int_{-1}^1p(x)\,dx
\right|\longrightarrow0.
\tag{10}
$$

This includes every fixed moment, uniformly over the simple source eigenstates; the transfer law has compact support and hence stronger tails than (4). Nevertheless, every target interval containing at least one $x_r$ satisfies

$$
\left\|\Phi_D\!\left(\mathbf1_{\{\sqrt L H_{\rm t}\in I\}}\right)\right\|=1.
\tag{11}
$$

Intervals of radius $1/D$ already suffice. The whole source space lies in a resonant window of half-width $\eta_D/\sqrt L$, so shrinking the source window does not remove this coherent obstruction.

Consequently, proving all fixed moments only after exact-eigenspace compression would not close the observability criterion. The additional target is moment or characteristic-function control on coherent source windows, or direct positive operator-valued interval mass. The exponential tail (4) supplies uniform tightness for such a target but does not supply its small-interval estimate.
