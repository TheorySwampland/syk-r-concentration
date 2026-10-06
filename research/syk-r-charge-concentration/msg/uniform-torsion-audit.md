# Uniform torsion audit

Date: 2026-10-06. This is an independent algebraic audit of the proposed universal torsion polynomial and its three-color coefficient. The unit entry and input guide were read in full. The existing uniform graph, sector review, and local cancellation notes were inspected for the precise residual family. The Markdown style skill is applied. No certificate replay, numerical rank computation, input edit, or commit was used. A delegated independent audit also checked the covariance and character calculation.

## Verdict

The polynomial factorization, degree, character, and generic endpoint equivalence are correct with the conventions below. No hypothesis that the generic middle rank already equals the desired rank is needed: when it is smaller, the resulting polynomial is identically zero.

The three-color statement needs one qualification. The specified coefficient identity holds unconditionally. The specified triple is the actual lexicographic leading triple if and only if the residual determinant is nonzero. A vanishing residual determinant does not imply that the universal polynomial vanishes; a lower lexicographic term can remain.

## Convention

Let $q\geq3$ be odd, $N=3q+2$, $p=q+1$, and $M=\binom Np$. Work over

$$
R=\mathbb C[c_S:|S|=q],\qquad K=\operatorname{Frac}(R).
$$

Fix an ordered basis of the $N$-dimensional vector space $V$ and the induced increasing-support basis of $W=\Lambda^pV$. Fix the top volume and put

$$
C=\sum_{|S|=q}c_Se_S,\qquad
T_C(v)=v\wedge C,\qquad
A_C(x,y)=[x\wedge C\wedge y]_{\mathrm{vol}}.
$$

Because $p$ is even, $A_C$ is symmetric. Because $q$ is odd, $C\wedge C=0$, so $A_CT_C=0$. The alternative convention $T_C(v)=C\wedge v$ changes the sign of $P$ below but leaves $PP^{\mathsf T}$ unchanged.

Write

$$
P(C)=T_C(e_1)\wedge\cdots\wedge T_C(e_N)\in\Lambda^NW.
$$

For each ordered $N$-subset $I$ of the $M$ basis positions of $W$, let $P_I=\det T_I$. Define $\epsilon(I)$ by $e_I\wedge e_{I^c}=\epsilon(I)e_1\wedge\cdots\wedge e_M$ and define the signed complementary minor matrix by

$$
J_{I,J}(A)=\epsilon(I)\epsilon(J)\det A_{I^c,J^c}.
$$

In particular, $J_{I,I}=\det A_{I^c,I^c}$, with no sign.

## Primitive Plucker vector

The map $T_C$ is generically injective. For a direct witness, choose disjoint $q$-subsets $A,B$ and specialize $C=e_A+e_B$. Each coordinate vector has a nonzero image. Distinct columns have disjoint support: an equality $A\cup\{u\}=B\cup\{v\}$ would require a $(q+1)$-set to contain the disjoint $2q$-set $A\cup B$, impossible for $q\geq3$.

Moreover, the coordinates of $P$ have no nonconstant common factor. Indeed,

$$
\operatorname{rank}T_C<N
\iff
\exists\,0\ne v\in V:\ v\wedge C=0
\iff
C=v\wedge D\text{ for some }v\ne0,D.
$$

For the last equivalence, split $V=\mathbb Cv\oplus U$ and write $C=v\wedge D+E$ with $E\in\Lambda^qU$. Then $v\wedge E=0$ implies $E=0$.

The incidence variety over $\mathbb P(V)$ has fiber dimension $\binom{N-1}{q-1}$. Its image is the rank-drop locus, and therefore that locus has codimension at least

$$
\binom Nq-\left((N-1)+\binom{N-1}{q-1}\right)
=\binom{N-1}{q}-(N-1)>1.
$$

Only the upper bound on the incidence dimension is needed; no claim of a unique factor $v$ is required. A common irreducible factor of the maximal minors would define a codimension-one component in their common zero set, contradicting this bound. Thus $\gcd_I P_I=1$.

## Polynomial factorization

Since $T$ has rank $N$ over $K$ and $AT=0$,

$$
\operatorname{rank}_K A\leq M-N.
$$

If the inequality is strict, every entry of $J$ is zero and set $\Delta=0$. If equality holds, then $\ker_KA=\operatorname{im}_KT$. The complementary compound $J$ has rank one and its image is $\Lambda^N\ker_KA=KP$. One way to check both the line and the signs is to choose a basis of $W_K$ beginning with the columns of $T$. In that basis $A$ consists of a zero $N\times N$ block and a nonsingular complementary block; $J$ has only its first diagonal coordinate nonzero. Transforming back gives a unique $\Delta\in K$ such that

$$
J(A(C))=\Delta(C)P(C)P(C)^{\mathsf T}.
\tag{1}
$$

This rational scalar is polynomial. For every irreducible $f\in R$, primitivity supplies some $I$ with $f\nmid P_I$. Then

$$
\Delta=\frac{J_{I,I}}{P_I^2}
$$

has nonnegative $f$-valuation. Since the polynomial ring $R$ is a UFD, $\Delta\in R$. This proves polynomiality without asserting that one fixed coordinate $P_I$ is a unit everywhere.

The polynomial is unique because $P$ is not identically zero. If nonzero, it is homogeneous of degree

$$
\deg\Delta=(M-N)-2N=M-3N.
$$

The middle matrix represents wedge multiplication from degree $p$ to degree $p+q$ after the top pairing. Consequently the generic endpoint dimension is

$$
h^p=M-\operatorname{rank}_KT-\operatorname{rank}_KA
=M-N-\operatorname{rank}_KA.
$$

Thus $\Delta\not\equiv0$ if and only if $h^p=0$ generically. Equation (1) does not prove this nonvanishing.

## Transformation law

Let $g\in\operatorname{GL}(V)$, $\delta=\det g$, $R_g=\Lambda^pg$, and $S_g=\Lambda^NR_g$. Direct substitution in the wedge expressions gives

$$
A(gC)=\delta R_g^{-\mathsf T}A(C)R_g^{-1},\qquad
T(gC)=R_gT(C)g^{-1},\qquad
P(gC)=\delta^{-1}S_gP(C).
$$

The complementary compound transforms as

$$
J(A(gC))
=\delta^{M-N}(\det R_g)^{-2}S_gJ(A(C))S_g^{\mathsf T}.
$$

Using $\det R_g=\delta^{\binom{N-1}{q}}$ in (1) yields

$$
\Delta(gC)=\delta^e\Delta(C),
$$

where

$$
\begin{aligned}
e
&=M-N-2\binom{N-1}{q}+2\\
&=\frac{qM}{N}-N+2\\
&=2\binom{N-1}{q-1}-3q.
\end{aligned}
$$

Here $\binom{N-1}{q}=pM/N$, while $M=2\binom Nq$ and $N-2=3q$. Hence $e$ is an integer and is odd. There is no additional sign in this character. Reversing the fixed volume changes the overall normalization of $\Delta$, not the character.

## Three-color coefficient

Choose ordered, disjoint $q$-subsets $A,B,D$, leaving a two-element set. Let $a=c_A$, $b=c_B$, $d=c_D$ and order these variables first in that lexicographic order. Write

$$
L=\binom{2q+2}{q+1},\qquad r=L-4q-4.
$$

Let $E$ be the following set of $N$ omitted basis positions:

$$
E=\{A\cup\{v\}:v\notin A\}\sqcup\{B\cup\{u\}:u\in A\}.
$$

The two families have sizes $2q+2$ and $q$ and are disjoint. Put $F=J_{E,E}=\det A_{E^c,E^c}$.

The coefficient of $a^{2q+2}$ in $P_E$ is exactly $\pm b^q$. To see this, the $2q+2$ rows $A\cup\{v\}$ have their unique $a$ entry in column $v\notin A$. Selecting them consumes every column outside $A$. Among the remaining rows $B\cup\{u\}$ and columns in $A$, the only nonzero entry in row $u$ is its diagonal $\pm b$. There is no entry $a$ in these latter rows. Therefore

$$
\deg_aP_E=2q+2,\qquad
[a^{4q+4}]P_E^2=b^{2q}.
\tag{2}
$$

In particular, the leading triple of $P_E$ is $(2q+2,q,0)$ and its coefficient is $\pm1$.

The successive exhaustive-color vertex counts in the principal matrix are

$$
n_A=L,\qquad n_B=L-2q-4,\qquad n_D=L-4q-4=r.
$$

At each stage, every row having the current color has exactly one such entry, and these entries form a fixed-point-free matching of all $n_X$ rows. Achieving exponent $n_X$ forces every one of those entries. Deleting the matched rows and columns leaves the next residual principal matrix. The forced block determinant contributes $(-1)^{n_X/2}$ because its entry signs are squared.

After all three stages, the remaining vertex set is

$$
H'=\left\{I:|I|=q+1,\quad
1\leq|I\cap A|,|I\cap B|,|I\cap D|\leq q-1\right\}.
$$

Its induced principal matrix contains none of the variables $a,b,d$. Thus

$$
[a^{n_A}b^{n_B}d^{n_D}]F
=\sigma\det A_{H',H'},\qquad
\sigma=(-1)^{(n_A+n_B+n_D)/2}
=(-1)^{(3L-6q-8)/2}.
\tag{3}
$$

Coefficient notation here extracts the three indicated variables and leaves a polynomial in all other color variables.

Finally $F=P_E^2\Delta$. Since $\deg_aF\leq L$, equation (2) gives $\deg_a\Delta\leq r$ whenever $\Delta\ne0$. Taking the coefficient of $a^L$ gives the exact identity

$$
[a^L]F=b^{2q}[a^r]\Delta.
$$

The second matching stage bounds the $b$-degree of the left side by $n_B$, so the $b$-degree of $[a^r]\Delta$ is at most $n_B-2q=r$. Taking this coefficient and then the third-color coefficient proves

$$
\boxed{[a^rb^rd^r]\Delta=\sigma\det A_{H',H'}.}
\tag{4}
$$

This reasoning remains valid if any intermediate coefficient or the final residual determinant is identically zero. If $\Delta=0$, (4) is immediate from (1)–(3); otherwise the sequential degree bounds exclude contributions from lower $a$-terms of $P_E^2$ to the requested coefficient.

The unconditional conclusion is that every nonzero term of $\Delta$ has $(a,b,d)$ exponent lexicographically at most $(r,r,r)$, with coefficient polynomial given by (4). Equality is attained exactly when $\det A_{H',H'}\ne0$. If this determinant vanishes, the leading exponent may be smaller, and nothing here forces $\Delta=0$.

## Scope

The audit establishes a canonical polynomial obstruction and an exact coefficient reduction. It establishes neither the nonvanishing of the residual determinant for all odd $q$ nor the nonvanishing of $\Delta$ for all odd $q$. The previously verified local repeated-color cancellation remains relevant to both nonvanishing questions.
