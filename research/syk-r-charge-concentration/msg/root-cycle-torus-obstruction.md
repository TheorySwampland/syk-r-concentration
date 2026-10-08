# Root cycle torus obstruction

Date: 2026-10-08. Author: Lacia (`/root/uniform_rc_new_mechanism`). Status: bounded construction limitation; root and contributor `higher_cartan` independently checked the argument. No fresh whole-source review is claimed. The Markdown style skill is applied. No numerical rank trial, coefficient scan, certificate replay, aggregate edit, or commit was performed.

## Statement

Let $m\ge2$, let $V$ have basis $e_{ij}$ for $1\le i\ne j\le m$, and let the diagonal torus $T=(\mathbb C^*)^m$ act by

$$
(t_1,\ldots,t_m)e_{ij}=t_it_j^{-1}e_{ij}.
$$

Put $N=m(m-1)$ and $z=2\lfloor m/2\rfloor$. For every odd $q\ge3$ with $q\le N$ and every

$$
C\in(\Lambda^qV)^T,
$$

the actual principal-form cohomology satisfies the coefficientwise bound

$$
\boxed{\quad P_C(t)=\sum_p\dim H_C^p\,t^p
\ \ge\ t^{(N-z)/2}(1+t)^z.\quad}
\tag{1}
$$

Consequently every such $C$ fails the fixed RC profile whenever $z>q$, equivalently whenever $m\ge q+1$. This excludes, for example, every diagonal-torus-invariant quintic on the thirty off-diagonal variables of a six-by-six matrix. It concerns a proper structured coefficient space, not generic forms in $\Lambda^q\mathbb C^N$.

## Weight lemma

Suppose $V=V_+\oplus V_0\oplus V_-$ is spanned by basis vectors of positive, zero, and negative integer weights. Let $C$ have weight zero and have zero restriction to $\Lambda^qV_0$. Every nonzero monomial of $C$ then contains both a positive-weight and a negative-weight basis vector.

Choose the top basis monomial $v_+$ of $V_+$ and put

$$
K=v_+\wedge\Lambda V_0\subseteq\Lambda V.
$$

Every monomial of $C$ repeats a positive-weight factor when wedged with $K$, so $C\wedge K=0$. Conversely, a basis monomial appearing in any incoming product $C\wedge\beta$ contains a negative-weight factor whenever that product is nonzero. No coordinate belonging to $K$ can therefore occur in any boundary.

Thus the coordinate projection onto $K$ kills the entire incoming image, while inclusion of $K$ takes values in cycles. These two maps exhibit $K$ as a direct summand with zero differential of the actual complex. In particular,

$$
\dim H_C^{\dim V_++j}\ge\binom{\dim V_0}{j}
\qquad(0\le j\le\dim V_0).
\tag{2}
$$

No inner product or replacement of cohomology by the outgoing kernel is used.

## Paired cocharacter

Partition $\{1,\ldots,m\}$ into $\lfloor m/2\rfloor$ pairs and, if necessary, one singleton. Give these blocks distinct increasing integer labels $a_B$ and use the one-parameter subgroup of $T$ with $t_i=t^{a_B}$ for $i\in B$. The weight of $e_{ij}$ is $a_{B(i)}-a_{B(j)}$.

Its zero-weight space consists exactly of the two opposing arrows inside each pair. Therefore

$$
\dim V_0=z=2\lfloor m/2\rfloor,
\qquad
\dim V_+=\dim V_-=\frac{N-z}{2}.
\tag{3}
$$

A basis monomial is invariant under the original full torus $T$ precisely when, at every matrix index, its selected outgoing and incoming arrows have equal counts. For a monomial supported in $V_0$, the condition at the two vertices of any pair forces the two opposing arrows to be either both present or both absent. Every such invariant monomial has even degree. Since $q$ is odd, $C|_{\Lambda V_0}=0$ for every $C\in(\Lambda^qV)^T$.

The weight lemma and (3) prove (1), including the actual incoming quotient. At $p=(N-z)/2$ there is a nonzero class with $|2p-N|=z$. If $z>q$, this lies strictly below the closed GCW window. The dimension $N=m(m-1)$ is even, so every residue has nonzero Euler index; fixed RC therefore also requires this class to vanish. For odd $q$, the inequality $2\lfloor m/2\rfloor>q$ is exactly $m\ge q+1$.

## Scope and archive comparison

The coefficient space here allows independent coefficients on every balanced directed $q$-edge subset. It is not restricted to a trace polynomial, simple directed cycles, or adjoint-invariant forms. The exterior variables contain no diagonal or Cartan directions.

The [primitive Clifford audit](clifford-primitive-mechanism.md) already records the extremal-weight strip for adjoint-invariant odd forms. The [Cartan deformation source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cartan-deformation.md) treats broader torus-invariant cubic families on the full adjoint space. The present paired cocharacter applies that elementary weight mechanism to the root-only space for every odd order, excluding the proposed escape of removing Cartan variables while allowing arbitrary balanced root coefficients. A targeted archive search located no identical root-only statement; no literature novelty is asserted.

Allowing coefficients that break the original diagonal-torus invariance can introduce a pure $V_0$ term and remove this argument's premise. No claim about that larger family, new generic RC range, or counterexample to the full conjecture follows.
