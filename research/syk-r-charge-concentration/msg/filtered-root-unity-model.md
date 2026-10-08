# Divided-power specialization of the root-of-unity model

Date: 2026-10-07. Author: Lacia, contributor `filtered_root_unity_model`. Status: bounded analytic handoff, not independently reviewed. No numerical rank computation, finite-seed extension, aggregate edit, or commit was performed.

The full `ENTRY.md`, input instruction, and fixed conjecture were read. The archived [root-of-unity comparison](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-q-complex-primary.md), [ordinary-exterior obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-ordinary-exterior-obstructions.md), and current [Hilbert realization](quantum-exterior-hilbert-realization.md) already cover the quantum central profile, linear CAR obstruction, and unrestricted graded-transport gap. The present calculation tests a different concrete repair: polynomial divided powers and deformation of their scalar commutation parameter to the ordinary exterior sign. It gives a uniform failure of that repair, together with the exact homology ranks of its actual scalar specialization. Spatially local transfer models were left to root to avoid duplicate work.

## Polynomial divided power

Fix odd $q=2k+1\ge3$. On the subset basis $e_S$ of a graded vector space of dimensions $\binom Np$, define, for any scalar $r$,

$$
T_a(r)e_S=
\sum_{\substack{|I|=a\\I\cap S=\varnothing}}
r^{b(I,S)}e_{I\cup S},
\qquad
b(I,S)=\#\{(i,j)\in I\times S:j<i\}.
\tag{1}
$$

This is polynomial in $r$, including at roots where a quantum factorial vanishes. With $D_r=T_1(r)$, its generic-parameter meaning is

$$
D_r^a=[a]_r!\,T_a(r),
\qquad [a]_r!=\prod_{j=1}^a(1+r+\cdots+r^{j-1}).
\tag{2}
$$

Thus (1), rather than division by a zero number after specialization, is the precise candidate divided power. For all $a,b,r$,

$$
T_a(r)T_b(r)={a+b\brack a}_r T_{a+b}(r),
\qquad
T_q(r)^2=F_q(r)T_{2q}(r),
\qquad F_q(r)={2q\brack q}_r.
\tag{3}
$$

To verify (3), fix a final added set $K$ of size $a+b$. Each split $K=I\sqcup J$, with $|I|=a$, contributes the common background factor $r^{b(K,S)}$ and the internal factor $r^{b(I,J)}$. Summing the latter over splits is the Gaussian binomial. This proves the identity polynomially, without a root-of-unity convention assumption.

The reason to distinguish (1) from an ordinary power is also explicit in Semikhatov, [*Quantum-sl(2) action on a divided-power quantum plane at even roots of unity*](https://arxiv.org/pdf/0901.1478), introduction and equation (1.5): divided-power multiplication retains quantum binomial structure constants, and specialization at a vanishing factorial is not an invertible change of basis. That paper uses symmetric quantum integers; (1)–(3) derive the exact nonsymmetric convention needed here rather than importing its parameter or signs.

## Failure at the Frobenius order

Let $r$ have primitive order $q$, the tempting convention in which the ordinary operator obeys $D_r^q=0$. The divided power does restore a nonzero degree-$q$ operator, since

$$
T_q(r)1=\sum_{|I|=q}e_I.
$$

It does **not** restore a differential when $N\ge2q$. Indeed,

$$
F_q(r)=2,
\qquad
T_q(r)^2 1=2\sum_{|K|=2q}e_K\ne0.
\tag{4}
$$

For a direct evaluation, use

$$
F_q(r)=\prod_{j=1}^q\frac{1-r^{q+j}}{1-r^j}.
$$

At a primitive $q$-th root the factors for $j<q$ equal one; the last factor, after cancellation, is $1+r^q=2$. Thus changing the vanishing ordinary power to its divided power loses square-zero precisely where a nontrivial second differential can occur. This is an actual operator obstruction, independent of any proposed CAR identification.

At a primitive $2q$-th root $\omega$, $F_q(\omega)=0$, and $[q]_\omega!\ne0$. Consequently $T_q(\omega)$ is only a nonzero scalar multiple of the already archived comparison differential. Divided-power normalization makes no improvement at that order.

## Rigidity of the parameter

For $N\ge2q$, equation (3) gives the exact equivalence

$$
T_q(r)^2=0\quad\Longleftrightarrow\quad F_q(r)=0,
\tag{5}
$$

because the coefficient of any fixed $e_K$, $|K|=2q$, in $T_{2q}(r)1$ is one. Moreover,

$$
F_q(r)=\prod_{d=2}^{2q}\Phi_d(r)^{\epsilon_d},
\qquad
\epsilon_d=\left\lfloor\frac{2q}{d}\right\rfloor
-2\left\lfloor\frac qd\right\rfloor\in\{0,1\}.
\tag{6}
$$

This follows by counting each cyclotomic factor in the factorial ratio. Thus $F_q$ is a nonzero squarefree polynomial. The square-zero parameter locus consists of finitely many reduced points. A scalar parameter in this locus is constant on a connected complex base, including infinitesimal bases: the algebra $\mathbb C[r]/(F_q)$ is a finite product of copies of $\mathbb C$, and a map from it into a connected base algebra selects one idempotent factor.

In particular there is no nonconstant formal deformation $r(t)$ of $\omega$, or of $-1$, through square-zero operators of the form (1). At $r=-1$ the first obstruction is especially concrete:

$$
F_q'(-1)=\frac{q!}{(k!)^2}\ne0.
\tag{7}
$$

In the product above, there are $k+1$ even numerator exponents and $k$ even denominator exponents; taking their first-order factors at $-1$ gives (7). Thus even a first-order change $r=-1+\varepsilon$ over $\mathbb C[\varepsilon]/(\varepsilon^2)$ has nonzero square when $N\ge2q$.

The same conclusion survives an invertible scalar normalization, invertible similarity, and nonzero fixed site weights: these do not turn a nonzero square into zero. It excludes this single-parameter divided-power interpolation, not arbitrary additional operator terms, multiparameter actions, or singular constructions that cease to be this family.

## Actual scalar specialization and its full rank

At $r=-1$, (1) becomes genuine ordinary exterior multiplication:

$$
T_q(-1)=C_q\wedge-,
\qquad
C_q=\sum_{|I|=q}e_I.
\tag{8}
$$

This scalar candidate is completely computable, but fails concentration. Set

$$
\ell=\sum_{i=1}^N e_i,
\qquad
\Omega=\sum_{i<j}e_i e_j.
$$

Then

$$
\boxed{C_q=\ell\,\frac{\Omega^k}{k!}.}
\tag{9}
$$

For each ordered even set, the Pfaffian of the skew matrix whose entries above the diagonal are one equals one: expansion along its first row gives the alternating sum of $2k-1$ copies of the smaller Pfaffian. Hence $\Omega^k/k!=\sum_{|J|=2k}e_J$. The coefficient of an ordered $(2k+1)$-set in its product with $\ell$ is $\sum_{j=1}^{2k+1}(-1)^{j-1}=1$, proving (9).

For completeness, write $N-1=2m+s$, $s\in\{0,1\}$, and use $V=\mathbb C\ell\oplus W$ with $W=\langle e_1,\ldots,e_{N-1}\rangle$. Substituting $e_N=\ell-\sum_{i<N}e_i$ shows that the quadratic coefficient modulo $\ell$ is again $\Omega_W=\sum_{i<j<N}e_ie_j$, of rank $2m$. Let binomial coefficients outside their range be zero. The exact rank in source degree $p$ is

$$
\boxed{
r_p(C_q)=
\min\!\left\{\binom{2m}{p},\binom{2m}{p+2k}\right\}
+s\min\!\left\{\binom{2m}{p-1},\binom{2m}{p-1+2k}\right\}.}
\tag{10}
$$

Indeed multiplication kills the $\ell\Lambda W$ summand and maps $\Lambda^pW$ to $\ell\Omega_W^k\Lambda^pW$. Split off the possible one-dimensional radical of $\Omega_W$. On its $2m$-dimensional symplectic part, the Lefschetz string decomposition says that multiplication by $\Omega_W^k$ has rank the minimum of the source and target binomial dimensions. The two radical degrees give (10). This proves the complete actual cohomology formula

$$
h_{C_q}^p=\binom Np-r_{p-q}(C_q)-r_p(C_q).
\tag{11}
$$

In particular, $h_{C_q}^1=1$ for every $N\ge q+2$. More elementarily, $\ell$ is a nonzero degree-one cycle by (9), and it cannot be a boundary because $q\ge3$. Consequently this family fails GCW for every $N>q+2$, and fails the fixed RC statement at every even such $N$. At odd $N$, the same class violates RC whenever residue one has nonzero index; no assertion is made for the omitted zero-index residue.

This also identifies the pure-creation truncation of every $T_q(r)$. Normal order with ordinary creations and annihilations. The term containing no annihilator is determined by the vacuum value, so it is always $C_q\wedge-$, independently of $r$. Therefore stripping the occupation strings in a filtration argument produces exactly the obstructed family (9), rather than an unknown generic scalar coefficient. Nonzero site weights simply rescale the generators in (9).

## Scope

The archived Gaussian-factor obstruction already explains why a scalar form with a linear factor cannot give cofinal concentration. The addition here is the exact identification of the divided-power and pure-creation candidates with that family, the uniform rank formula (10), and the squarefree polynomial obstruction (5)–(7) to interpolating the root parameter through actual differentials.

No new RC dimension, generic counterexample, or universal obstruction to matrix-product coefficient states follows. A new quantum construction must change more than the normalization or scalar commutation parameter, and must supply an actual scalar odd form whose cohomology is controlled after that change. This bounded repair is closed; unrestricted nonlinear exterior realization and richer coefficient models remain unresolved.
