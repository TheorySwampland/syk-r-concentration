# High-rank compatibility criterion

Date: 2026-10-23. Author: Lacia research team.

Status: proved reduction to compatibility rank five with a nondegenerate relation, or rank six, and a formal obstruction to further triangle-only arguments; not independently reviewed. No four-column separation or RC conclusion is claimed.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The subsequent [uniform zero-compatibility witness](paired-cube-zero-compatibility-witness.md) removes the rank-zero alternative on an intersecting nonempty parameter open, for every odd $q\ge5$. Combined with this note, every nonzero common-column class has compatibility rank five or six. The proof below retains the rank-zero alternative under its original hypotheses.

The later [full four-column theorem](paired-cube-column-reduction.md) excludes all common-column classes, including both high-rank alternatives, for every odd $q\ge5$. This note records the preceding intermediate reduction and its formal limitation.

## Simultaneous setup

Retain the [four-column setup](four-column-compatibility-net.md):
\[
q=2s+3\ge5,\qquad m=3q-1,\qquad E=\Lambda W,
\qquad \mathcal L=\langle Q_1,Q_2,Q_3,Q_4\rangle,\quad Q_1=\omega,
\]
and an actual common-column source represented by \(a\). Put \(c=\omega^{s-1}a\). Its unique division primitives satisfy
\[
Q_i c=\beta b_i,\qquad b_i\in E^{q-2},
\qquad k_{ij}=Q_i b_j-Q_j b_i,\quad \kappa_{ij}=[k_{ij}].
\tag{1}
\]

Choose \(\mathcal L\) on the common nonempty open where every nonzero member has corank at most two and its projective Pfaffian surface contains no line. The latter property is proved in [Pfaffian line exclusion](pfaffian-line-exclusion.md). Every pencil in \(\mathcal L\) is therefore regular, and the [regular-pencil theorem](regular-pencil-koszul-exactness.md) gives ambient pair Koszul exactness in coefficient degree \(q-2\) for every independent pair.

Choose \(\beta\) on the earlier coefficient opens and on the simultaneous open from [quadratic divisible-cycle exclusion](quadratic-divisible-cycle-exclusion.md):
\[
\beta P:E^{q-2}\longrightarrow E^{2q}
\quad\text{is injective for every symplectic }P\in\mathcal L.
\tag{2}
\]
Also require
\[
\beta\notin\mathcal L E^{q-2}.
\tag{3}
\]
This last condition is a nonempty open for fixed \(\mathcal L\), because
\[
\frac{4\binom m{q-2}}{\binom mq}
=\frac{2(q-1)}{2q+1}<1.
\]
All these coefficient opens intersect in the irreducible coefficient space.

Condition (3) makes every constant cohomological relation between the \(\kappa_{ij}\) literal. Indeed, each \(k_{ij}\) belongs to \(\mathcal L E^{q-2}\), whereas a degree-\(q\) boundary is a scalar multiple of \(\beta\). Their intersection is zero. Thus
\[
\sum t_{ij}\kappa_{ij}=0
\quad\Longleftrightarrow\quad
\sum t_{ij}k_{ij}=0.
\tag{4}
\]

## One zero pair collapses compatibility

Extend the primitive rule linearly to \(Q\mapsto b_Q\) on \(\mathcal L\). Suppose an independent pair \(P,R\in\mathcal L\) satisfies
\[
[P b_R-Rb_P]=0.
\]
By (4), \(P b_R=Rb_P\) literally. The whole pencil has the same zero pair relation, so choose \(P\) symplectic within it. Pair exactness gives
\[
b_P=Ph,\qquad b_R=Rh,\qquad h\in E^{q-4}.
\]
Define
\[
r=c-\beta h,\qquad b'_Q=b_Q-Qh.
\]
The original division equations become
\[
Pr=0,\qquad \beta b'_Q=Qr\qquad(Q\in\mathcal L).
\]
Consequently
\[
\beta P b'_Q=PQr=QPr=0.
\]
The actual injectivity (2) forces \(b'_Q=0\) for every \(Q\). Hence every compatibility representative vanishes:
\[
\boxed{\quad
\kappa(P,R)=0\text{ for one independent pair}
\quad\Longrightarrow\quad
k_{ij}=0\text{ for all }i,j.
\quad}
\tag{5}
\]

This uses the original primitive equations, pair exactness, and a literal divisible-cycle exclusion. Individual injectivity of the cohomology action of \(P\) would not justify the step.

## Remaining relation type

Let \(F=\mathbb C^4\), identify its basis with the chosen quadrics, and form
\[
K_\kappa:\Lambda^2F\longrightarrow H_\beta^q,
\qquad e_i\wedge e_j\longmapsto\kappa_{ij},
\qquad N=\ker K_\kappa.
\]
For nonzero compatibility, (5) says that \(N\) contains no nonzero decomposable bivector.

Every two-dimensional subspace of \(\Lambda^2F\) contains a decomposable bivector over \(\mathbb C\): the homogeneous Pfaffian quadratic has a projective zero on its pencil, or vanishes identically there. Therefore \(\dim N\le1\). If \(\dim N=1\), its generator has nonzero Pfaffian and is a nondegenerate alternating bivector.

We have proved the complete remaining rank alternative
\[
\boxed{
\begin{array}{ll}
\operatorname{rank}K_\kappa=0,
&\text{the canonical joint-annihilator residual remains;}\\[2pt]
\operatorname{rank}K_\kappa=5,
&N=\mathbb C\nu,\quad \nu\wedge\nu\ne0;\\[2pt]
\operatorname{rank}K_\kappa=6,
&N=0.
\end{array}}
\tag{6}
\]
In particular every compatibility rank from one through four is excluded, as is the rank-five type whose relation is decomposable.

At rank five, a change of basis in \(F\) puts the unique relation in the form
\[
\boxed{\qquad
k_{12}+k_{34}=0,
\quad\text{equivalently}\quad
Q_1b_2-Q_2b_1+Q_3b_4-Q_4b_3=0.
\qquad}
\tag{7}
\]
This is an actual four-term syzygy. No individual pair difference vanishes. At rank six there is no nonzero constant relation among the six actual \(k_{ij}\). Changes of basis preserve the common multiplier space and the hypotheses used above; the fixed factor \(\omega^{s-1}\) remains the same.

For the rank-zero branch, the earlier primitive reduction gives a canonical
\[
r=c-\beta h\in\bigcap_{Q\in\mathcal L}\operatorname{Ann}_E(Q)^{2q-4},
\qquad \beta r=0.
\]
Equation (5) does not force this residual to vanish. Thus (6) does not assert that a common-column source is zero.

## Triangle-module obstruction

The remaining ranks cannot be excluded using only the triangle equations and injectivity of nonzero linear combinations of the quadrics in two adjacent degrees. This has an exact polynomial-module explanation.

Let
\[
S=\mathbb C[x_1,x_2,x_3,x_4],\qquad
Z_1=\ker\left(S^4\xrightarrow{(x_1,x_2,x_3,x_4)}S\right).
\]
Write \(e_i\) for the coordinate basis of \(S^4\), and set
\[
g_{ij}=x_i e_j-x_j e_i.
\]
The standard Koszul complex presents \(Z_1\) by these six generators and their triangle relations
\[
x_i g_{jk}-x_j g_{ik}+x_k g_{ij}=0.
\tag{8}
\]
Shift the grading so that the \(g_{ij}\) have degree zero.

For rank six, take \(M_6=Z_1\). This module is torsion-free, its six degree-zero generators are linearly independent, and (8) holds. Multiplication by every nonzero linear form is injective in every degree.

For the surviving rank-five type, take
\[
M_5=Z_1/S(g_{12}+g_{34}).
\tag{9}
\]
The vector \(v=g_{12}+g_{34}=(-x_2,x_1,-x_4,x_3)\) has relatively prime components, so \(Sv\) is saturated in \(S^4\). Explicitly, if a rational scalar \(f\) satisfies \(fv\in S^4\), the denominator of \(f\), in lowest terms, divides all four components and is constant. Therefore \(S^4/Sv\), and its submodule \(M_5\), are torsion-free.

The five independent degree-zero classes in (9) satisfy exactly the constant relation \(g_{12}+g_{34}=0\), whose bivector is nondegenerate. Again all nonzero linear multipliers are injective in every degree. No nonzero polynomial annihilates any nonzero class of either \(M_5\) or \(M_6\).

Taking their degree-zero, degree-one, and degree-two components gives formal compatibility tensors satisfying both adjacent injectivity conditions in the question, with coefficient ranks five and six. Thus those conditions alone cannot imply a controlled polynomial annihilator or reduce compatibility to rank three.

These are universal polynomial-module obstructions, not exterior counterexamples. They do not supply the actual primitive origin (1), the restricted symplectic-power source \(c=\omega^{s-1}a\), or the ambient injectivity (2). A further exclusion must use such additional structure. After the subsequent zero-compatibility witness, the remaining physical column problem consists of the genuine nondegenerate relation (7) and the relation-free rank-six case.
