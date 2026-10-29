# Four-form contraction incidence and the divisible stratum

Date: 2026-10-28. Status: the exact full incidence criterion and the uniform exclusion of every linearly divisible four-form are proved. A complete contraction-rank estimate for four-forms without a linear factor is not obtained here. In particular, this note does not prove or disprove generic degree-four surjectivity. The new argument awaits separate independent review.

The unit [entry](../ENTRY.md) was reread in full. This note keeps all independent actual two-form coefficients. No finite physical parameter instance, numerical rank certificate, matrix inverse, or scalar-specialization inference is used. The batch is frozen at the remaining gap stated below; earlier notes remain unchanged.

## The actual degree-four question

Let

$$
q\ge5\text{ be odd},\qquad
n=2q+3,\qquad
\dim W=n,\qquad
N=\binom n2,\qquad m=\binom q2.
$$

Let $D\subset\Lambda^2W$ be a generic $m$-plane. Equivalently, take $m$ fully independent actual two-forms and their span. The question is whether

$$
D\wedge\Lambda^2W=\Lambda^4W.
\tag{1}
$$

For $0\ne\varphi\in\Lambda^4W^*$ define the symmetric contraction form

$$
B_\varphi:\Lambda^2W\longrightarrow\Lambda^2W^*,
\qquad
B_\varphi(a)(b)=\varphi(a\wedge b).
\tag{2}
$$

The symmetry follows because the two exterior factors have even degree. Duality gives the exact obstruction:

$$
\boxed{
D\wedge\Lambda^2W\ne\Lambda^4W
\quad\Longleftrightarrow\quad
\exists\,0\ne\varphi\in\Lambda^4W^*
\text{ with }D\subseteq\operatorname{rad}B_\varphi.
}
\tag{3}
$$

These are the actual Plücker quadrics of $\operatorname{Gr}(2,W)$, rather than an arbitrary symmetric-matrix family. This identification and the linear-factor rank formula used below also appear in De Poi--Faenzi--Mezzetti--Ranestad, [*Fano congruences of index 3 and alternating 3-forms*, Section 2 and Lemma 2.7](https://www.numdam.org/item/10.5802/aif.3131.pdf). The needed rank calculation is proved directly below.

## The exact rank-stratum incidence

For an attained rank $r$, let

$$
X_r=\{[\varphi]\in\mathbb P(\Lambda^4W^*):
\operatorname{rank}B_\varphi=r\}.
$$

Over this locally closed stratum the radical is a vector bundle of rank $N-r$. If $N-r\ge m$, form

$$
I_r=\{([\varphi],D):[\varphi]\in X_r,
D\in\operatorname{Gr}(m,\Lambda^2W),
D\subseteq\operatorname{rad}B_\varphi\}.
$$

It is a relative Grassmannian, so

$$
\dim I_r=\dim X_r+m(N-r-m).
\tag{4}
$$

If $N-r<m$, this incidence is empty. Since the full Grassmannian has dimension $m(N-m)$, the sufficient stratum estimate is precisely

$$
\boxed{\dim X_r<mr.}
\tag{5}
$$

If (5) holds for every possible nonzero rank with $r\le N-m$, the finite union of their incidence images has smaller dimension than the Grassmannian. Their closures cannot fill it, and (1) follows for generic actual $D$.

Every nonzero four-form has $r\ge6$. Indeed, choose a four-dimensional subspace on which it is a nonzero volume form. Its restriction to the six-dimensional second exterior power gives the nondegenerate wedge pairing there, which is a rank-six submatrix of (2).

The ambient bound $\dim X_r\le\binom n4-1$ already proves (5) when

$$
r\ge\left\lceil\frac{\binom n4}{m}\right\rceil.
$$

Consequently the rank-stratum problem that is not settled just by ambient dimension is confined to

$$
\boxed{
6\le r\le
\min\left\{N-m,
\left\lceil\frac{\binom n4}{m}\right\rceil-1\right\}.
}
\tag{6}
$$

This reduction does not estimate the dimensions of those remaining exterior rank strata.

## Exact rank of a four-form with a linear factor

Suppose

$$
\varphi=x\wedge\psi,\qquad 0\ne x\in W^*.
$$

The class of $\psi$ in $\Lambda^3(W^*/\langle x\rangle)$ is intrinsic. Let $d$ be its essential support dimension, equivalently the rank of its first contraction map. Thus $3\le d\le n-1$.

Choose $e\in W$ with $x(e)=1$ and set $V=\ker x$. Represent $\psi$ as a three-form on $V$. Relative to

$$
\Lambda^2W=(e\wedge V)\oplus\Lambda^2V,
$$

the symmetric contraction matrix has block form

$$
B_\varphi=
\begin{pmatrix}
0&C_\psi\\
C_\psi^t&0
\end{pmatrix},
$$

up to a harmless sign in the choice of contraction convention. Here $C_\psi$ is the pairing $V\times\Lambda^2V\to\mathbb C$ induced by $\psi$, and its rank is $d$. The diagonal blocks vanish because a four-form with its unique displayed $x$ factor cannot pair two bivectors both in $V$, or two bivectors both containing $e$.

It follows that

$$
\boxed{\operatorname{rank}B_{x\wedge\psi}=2d.}
\tag{7}
$$

No inverse of either block is used.

## Dimension of the full divisible family

Let $Y_d$ be the projective family of four-forms admitting a linear factor $x$ for which the remaining three-form has essential support dimension $d$. A parameter space is obtained by choosing

* the line $[x]\in\mathbb P(W^*)$;
* a $d$-plane in $W^*/\langle x\rangle$;
* a projective three-form on that plane.

The essential-support condition selects an open subset of the last projective space when nonempty. Different choices may represent the same four-form; only an upper bound is needed. Therefore

$$
\boxed{
\dim Y_d\le
n-2+d(n-1-d)+\binom d3.
}
\tag{8}
$$

This bound includes every possible linear factor and every possible support of the remaining three-form. No genericity of that three-form is assumed.

## Uniform incidence exclusion of the divisible family

**Theorem.** For every odd $q\ge5$, a generic actual $m$-plane $D\subset\Lambda^2W$, with $m=\binom q2$ and $\dim W=2q+3$, is not contained in $\operatorname{rad}B_\varphi$ for any nonzero four-form $\varphi$ having a linear factor.

**Proof.** By (7)--(8), it suffices to prove

$$
2dm>n-2+d(n-1-d)+\binom d3
\qquad(3\le d\le n-1).
\tag{9}
$$

For real $d$ in this interval define

$$
F(d)=2dm-(n-2)-d(n-1-d)-\frac{d(d-1)(d-2)}6.
$$

Its second derivative is

$$
F''(d)=3-d\le0.
$$

Thus $F$ is concave and its minimum on the interval is attained at an endpoint. Substitution of $n=2q+3$ and $m=q(q-1)/2$ gives

$$
F(3)=3q^2-11q+1>0
\qquad(q\ge5),
\tag{10}
$$

and

$$
F(n-1)
=\frac23q(q+1)(q-4)-2q-1>0
\qquad(q\ge5).
\tag{11}
$$

For clarity, positivity of (10) follows from $3q-11\ge4$. For (11), the inequality $q-4\ge1$ gives the lower bound

$$
\frac23q(q+1)-2q-1
=\frac23q(q-2)-1>0.
$$

These are symbolic inequalities on the full parameter range, not a finite parameter check. Hence (9) holds for every admissible $d$.

Applying (4) to the constructible family $Y_d$, whose contraction rank is exactly $2d$, shows that its bad-plane incidence has dimension strictly below $m(N-m)$. There are only finitely many support dimensions for the fixed ambient space. The closures of all these images form a proper closed subset. Its complement excludes every four-form with a linear factor simultaneously. $\square$

Equivalently, for generic actual $D$,

$$
\boxed{
\varphi(D\wedge\Lambda^2W)=0,\quad
\varphi=x\wedge\psi
\quad\Longrightarrow\quad\varphi=0.
}
\tag{12}
$$

The theorem is stronger than exclusion of totally decomposable four-forms: $\psi$ may have any essential support dimension up to $n-1$.

## The remaining indivisible stratum

The argument does not show that a four-form of low contraction rank has a linear factor. Such an implication cannot be inserted into the incidence proof. For example, the sum of volume forms on two disjoint four-dimensional summands has no linear factor, while its contraction map is the direct sum of two rank-six wedge pairings and a zero mixed block. This illustrates a structural class outside the theorem; it is not asserted to annihilate a generic actual $D$.

The exact remaining obligation is to control the dimensions of

$$
X_r^{\mathrm{ind}}=
\{[\varphi]\in X_r:
\varphi\text{ has no nonzero linear exterior factor}\}
$$

for the ranks in (6), sufficiently to prove

$$
\dim X_r^{\mathrm{ind}}<mr,
$$

or to supply another uniform argument excluding their incidence images. The dimension of an arbitrary symmetric determinantal variety does not provide that bound for this structured exterior family. The elementary source-target count also does not replace it.

Thus the completed result of this branch is the exact incidence criterion and the uniform exclusion (12). Generic surjectivity in (1) remains unfinished in this note. No RESULT edit or commit was made.
