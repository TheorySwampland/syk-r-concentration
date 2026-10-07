# Ballot square specialization: a uniform obstruction at degree three

Research handoff, 2026-10-08. The prescribed squared-Vandermonde specialization has rank exactly $27$ out of $28$ for every configuration of distinct nodes when $d=3$. The proof below is an explicit polynomial relation and elementary rank argument; it does not use a numerical rank computation or an external theorem about the square locus.

## Statement

Let $p_1,\ldots,p_7$ be distinct points of $\mathbb P^1$ over a characteristic-zero field, and let $q$ range over binary quadratic forms. Put

\[
\mathcal B=\{C=\{c_1<c_2<c_3\}\subset[7]:c_1\le3,\ c_2\le5\}.
\]

The $28$ ternary sextics

\[
R_C(q)=\prod_{i\in C}q(p_i)^2,\qquad C\in\mathcal B,
\tag{1}
\]

have rank exactly $27$ for every such configuration. Evaluations at projective points use any nonzero representatives; changing representatives only rescales individual polynomials by nonzero constants.

Consequently, for any eight distinct nodes, the $28$ by $28$ ballot multiplication matrix at $d=3$ with

\[
g_U=\prod_{i<j\atop i,j\in U}(t_j-t_i)^2
\]

has rank exactly $27$. This consequence uses the scaling and interpolation equivalence established in [the preceding handoff](ballot-arbitrary-multiplier.md). The eighth node does not occur in the selected-family problem (1).

This disproves the proposed uniform basis statement for this specialization. It does not prove singularity for arbitrary independent multiplier coefficients $g_U$.

## Cubic equation of the square locus

For a binary quartic

\[
F=aX^4+bX^3Y+cX^2Y^2+eXY^3+hY^4,
\]

define

\[
\operatorname{Hess}(F)=F_{XX}F_{YY}-F_{XY}^2,
\qquad
J(F)=\frac{F_X\operatorname{Hess}(F)_Y-F_Y\operatorname{Hess}(F)_X}{36}.
\]

The coefficient convention throughout this note is

\[
J(F)=\sum_{i=0}^6j_i(F)X^{6-i}Y^i.
\tag{2}
\]

Thus the order is descending in $X$, not ascending in an affine variable. Direct differentiation gives the following cubic polynomial functions:

\[
\begin{aligned}
j_0&=8a^2e-4abc+b^3,\\
j_1&=2(16a^2h+2abe-4ac^2+b^2c),\\
j_2&=5(8abh-4ace+b^2e),\\
j_3&=-20(ae^2-b^2h),\\
j_4&=-5(8aeh-4bch+be^2),\\
j_5&=-2(16ah^2+2beh-4c^2h+ce^2),\\
j_6&=-8bh^2+4ceh-e^3.
\end{aligned}
\tag{3}
\]

For a binary quadratic $q$, differentiation also gives

\[
\operatorname{Hess}(q^2)=12\operatorname{Hess}(q)q^2,
\]

where $\operatorname{Hess}(q)$ is a scalar. The Jacobian of a form with a scalar multiple of itself is zero. Hence

\[
j_i(q^2)=0\qquad(0\le i\le6).
\tag{4}
\]

The seven functions in (3) are linearly independent: their monomials have distinct weights $i+3$ when the weights of $(a,b,c,e,h)$ are $(0,1,2,3,4)$, and each displayed function is nonzero. Only the simpler explicit nonvanishing check below is needed for the relation.

## Normalization and equation

Apply a projective change of coordinate taking the first three labeled points to the zeros of

\[
\ell_1=X,\qquad \ell_2=Y,\qquad \ell_3=X-Y.
\]

Write

\[
\ell_4=X-uY,\qquad \ell_5=X-vY,
\qquad p=uv,\qquad s=u+v-1,
\qquad E=2ps-s^2+1.
\]

All remaining points are finite in this chart, and their parameters are distinct and different from $0$ and $1$. In particular, $u,v$ are nonzero. Put

\[
\mathsf A=20j_0+10j_1+4j_2,\qquad
\mathsf B=j_3,\qquad
\mathsf C=4j_4+10j_5+20j_6,
\]

and define the cubic polynomial function

\[
Q(F)=p^2\mathsf A(F)+E\mathsf B(F)+\mathsf C(F).
\tag{5}
\]

Equation (4) shows that $Q(q^2)=0$. Moreover, the coefficient of $bh^2$ in $Q$ is $-160$: it comes only from $20j_6$. Thus $Q$ is a nonzero cubic polynomial for every $u,v$, independently of any genericity claim.

## Vanishing on the excluded interpolation point

The seven triples outside $\mathcal B$ are exactly

\[
167,\quad267,\quad367,\quad456,\quad457,\quad467,\quad567.
\tag{6}
\]

For any triple $C\subset[7]$, define a quartic

\[
F_C=\prod_{j\notin C}\ell_j.
\tag{7}
\]

Let $A_0=XY(X-Y)$ and $B_0=(X-uY)(X-vY)$. The quartics (7) for the first three triples in (6) are

\[
F_1=Y(X-Y)B_0,\qquad
F_2=X(X-Y)B_0,\qquad
F_3=XYB_0.
\]

The other four have the form $A_0(X-tY)$, with $t$ equal to the parameters of points $7,6,5,4$, respectively.

For every $t$, substitution into (3) gives

\[
(j_0,\ldots,j_6)\bigl(A_0(X-tY)\bigr)
=\bigl(1,-2(t+1),5t,0,-5t^2,2t^2(t+1),-t^3\bigr).
\tag{8}
\]

Both $\mathsf A$ and $\mathsf C$ vanish on (8), as does $\mathsf B$. Therefore $Q$ vanishes on this entire pencil.

For the remaining three quartics, substitution into the same formulas gives the following small table. Every entry is divided by $20$.

| Quartic | $\mathsf A/20$ | $\mathsf B/20$ | $\mathsf C/20$ |
| --- | --- | --- | --- |
| $F_1$ | $p$ | $-p$ | $-p((p-s)^2-1)$ |
| $F_2$ | $s(2p-s)$ | $-p^2$ | $p^2$ |
| $F_3$ | $p-s$ | $0$ | $-p^2(p-s)$ |

The three resulting values of $Q/20$ are respectively

\[
\begin{aligned}
p\bigl(p^2-E-(p-s)^2+1\bigr)&=0,\\
p^2\bigl(s(2p-s)-E+1\bigr)&=0,\\
p^2(p-s)-p^2(p-s)&=0.
\end{aligned}
\]

These equalities follow immediately from $E=2ps-s^2+1$. Together with (8), they prove

\[
Q(F_C)=0\qquad(C\notin\mathcal B).
\tag{9}
\]

Thus the certificate reduces to the seven explicit formulas (3), the pencil substitution (8), and three elementary scalar identities; a computer algebra calculation is not a premise of the proof.

## Explicit relation on the selected product

For a triple $C$, let

\[
X_C(F)=\prod_{i\in C}F(p_i).
\]

The $35$ functions $X_C$ form a basis for cubic polynomial functions on the five-dimensional space of binary quartics. Indeed,

\[
X_D(F_C)=0\quad(D\ne C),\qquad X_C(F_C)\ne0,
\]

because $F_C$ vanishes precisely at the four indexed points outside $C$. Their number is $\binom73=\dim\operatorname{Sym}^3(\mathbb C^5)$.

The interpolation expansion of the nonzero cubic (5) is consequently

\[
Q(F)=\sum_{C\subset[7],\ |C|=3}
\frac{Q(F_C)}{X_C(F_C)}X_C(F).
\]

By (9), only the $28$ selected triples occur. Substituting $F=q^2$ and using (4) gives the promised explicit relation

\[
\boxed{
\sum_{C\in\mathcal B}
\frac{Q(F_C)}{\prod_{i\in C}F_C(p_i)}
\prod_{i\in C}q(p_i)^2=0.
}
\tag{10}
\]

Every denominator in (10) is nonzero. At least one numerator is nonzero because $Q$ is a nonzero polynomial and the $X_C$ form a basis. This is therefore a nontrivial relation, not merely an identity with zero coefficients.

The selected support has no forced common label. The relation is consistent with the earlier obstruction to a cubic square-locus relation supported only on triples containing one fixed label.

## Exact rank

The full family of $35$ products has rank $28$ by an elementary multiplication argument. Write $q=\alpha X^2+\beta XY+\gamma Y^2$ and put $\sigma=\beta^2+2\alpha\gamma$. The coefficients of $q^2$ span

\[
V=\operatorname{span}\{\alpha^2,\alpha\beta,\sigma,\beta\gamma,\gamma^2\}.
\]

Products of two elements of $V$ span all ternary quartics. Ten quartic monomials are immediate products of $\alpha^2,\alpha\beta,\beta\gamma,\gamma^2$; the remaining five follow from

\[
\begin{aligned}
2\alpha^3\gamma&=\alpha^2\sigma-(\alpha\beta)^2,\\
2\alpha\gamma^3&=\gamma^2\sigma-(\beta\gamma)^2,\\
\beta^4&=\sigma^2-4(\alpha\beta)(\beta\gamma)-4\alpha^2\gamma^2,\\
\alpha\beta^3&=(\alpha\beta)\sigma-2\alpha^2(\beta\gamma),\\
\beta^3\gamma&=(\beta\gamma)\sigma-2(\alpha\beta)\gamma^2.
\end{aligned}
\]

Every ternary sextic monomial except $\beta^6$ has a divisor among $\alpha^2,\gamma^2,\alpha\beta,\beta\gamma$. The exception follows from

\[
\beta^6=\sigma\beta^4-2(\alpha\beta)(\beta^3\gamma).
\]

Thus the pullback from cubic functions of quartic coefficients to sextic functions of quadratic coefficients is surjective. Its kernel has dimension $35-28=7$, and the independent functions $j_0,\ldots,j_6$ in (3) form a basis of that kernel.

The four vectors (8) at the parameters of points $4,5,6,7$ span a four-dimensional space: their coordinates $j_0,j_2,j_4,j_6$ are $1,5t,-5t^2,-t^3$, and the four parameters are distinct. The three independent functionals $\mathsf A,\mathsf B,\mathsf C$ annihilate this space, so the displayed table computes the images of the other three vectors in the three-dimensional quotient.

The images of $F_1$ and $F_3$ in that quotient are independent. Indeed, the $\mathsf B/20$ coordinate of $F_1$ is $-p\ne0$, whereas that of $F_3$ is zero; the $\mathsf A/20$ coordinate of $F_3$ is

\[
p-s=(u-1)(v-1)\ne0.
\]

The common nonzero annihilator (5) shows that their quotient span has dimension at most two, so it has dimension exactly two. Therefore the seven evaluation vectors at the excluded quartics have rank exactly $4+2=6$.

The interpolation coordinates of any kernel cubic are its evaluations at the $F_C$, divided by the nonzero numbers $X_C(F_C)$. Hence the subspace of kernel cubics supported only on the selected $28$ triples has dimension $7-6=1$. The selected products consequently have rank $28-1=27$, as claimed.

## Scope and verification

The projective normalization is valid for every ordered configuration of distinct points: three labeled points determine a projective coordinate, and distinctness keeps the other points away from its pole. A change of binary coordinate gives an invertible linear change of quadratic coefficients; changing point representatives gives nonzero row rescalings in (1). Both preserve linear dependence. The argument is formulated homogeneously and therefore handles the normalized point at infinity directly. No limiting argument or restriction to a generic open subset is needed.

The research lead authorized one targeted diagnostic, at $d=3$ and the eight nodes $1,\ldots,8$. The reported rank modulo $32003$ was $27$ out of $28$, and the exact rank over $\mathbb Q$ was independently confirmed as $27$ for the same matrix. That calculation motivated this derivation; it is not used in the proof. The analytic certificate above applies to every distinct-node configuration. No parameter scan or replay of earlier finite witnesses was performed.

The coefficient expansion and identities were checked symbolically. An independent contributor also derived the same obstruction using the ascending-coefficient convention for the affine quartic covariant; reversing coefficient order reconciles the two formulas. The proof here uses only the explicit descending convention (2).

The conclusion is universal corank one of this squared-Vandermonde specialization at $d=3$. The imported source reports invertible mixed-product multipliers at $d=3$; this construction-specific failure does not contradict those witnesses. The uniform question for arbitrary degree-$d$ multipliers remains open.
