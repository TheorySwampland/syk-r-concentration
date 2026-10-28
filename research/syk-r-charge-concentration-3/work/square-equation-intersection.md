# Polarized comparison and the square conormal

Date: 2026-10-28. Status: the full polarized comparison, the two uniform comparison obstructions, and the exact conormal formula below are proved. They do not establish the full rectangle intersection. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was made.

The normalization map and actual descended row are retained from [the binary-form bridge](binary-form-theorem-bridge.md). The following construction uses the entire source, rather than one invariant or factor family.

## Complete moment map

Let $U=\mathbb C^2$, $W=\operatorname{Sym}^nU$, and let $E$ be the space of polynomials $q(x)$ of degree at most $2n$. Its homogeneous binary realization is

$$
Q(u,v)=v^{2n}q(u/v).
$$

For $F(u,v)=\sum_{i=0}^{n}a_i u^{n-i}v^i$, write $F^2=\sum_{r=0}^{2n}b_r u^{2n-r}v^r$ and define the normalized apolar functional

$$
\ell_F(q)=\sum_{r=0}^{2n}\frac{(-1)^r b_r}{\binom{2n}{r}}[x^r]q(x).
\tag{1}
$$

On the monic distinct-root chart $F=\prod_i(u-y_i v)$, this is exactly the moment functional $\sum_r e_r(Y\sqcup Y)[x^r]q/\binom{2n}{r}$.

Let $R_d=\operatorname{Sym}^d(W^*)$, the degree-$d$ polynomial functions of $F$. The complete moment operator is

$$
\Psi_{\mathrm{ext}}:\operatorname{Sym}^{n+1}E\longrightarrow R_{2n+2}.
$$

It is specified on pure powers by

$$
\boxed{\Psi_{\mathrm{ext}}(q^{n+1})(F)
=\operatorname{Res}(F,Q)\,\ell_F(q).}
\tag{2}
$$

The ordinary resultant convention in (2) gives $\operatorname{Res}(F,Q)=\prod_iq(y_i)$ on the monic chart. Thus (2) is the actual extended moment formula on $P(X)=\prod_iq(X_i)$, and polarization proves it on the full source. Both factors together have coefficient degree $2n+2$ in $F$.

For each $k$, define the binary-square restriction

$$
\alpha_k:\operatorname{Sym}^{k}E\longrightarrow R_{2k},
\qquad \alpha_k(q^k)(F)=\ell_F(q)^k.
\tag{3}
$$

The external power-map theorem in the preceding bridge makes $\alpha_n$ an isomorphism. Let $\alpha_k^\vee$ denote the algebraic transpose; no Hermitian identification is used.

## A second exact reciprocity map

There is another isomorphism

$$
\rho_n:R_{2n}^*\longrightarrow\operatorname{Sym}^{n}(E^*),
\qquad F^{2n}\longmapsto\bigl(q\longmapsto\operatorname{Res}(F,Q)\bigr).
\tag{4}
$$

Here $F^{2n}$ denotes the evaluation tensor on degree-$2n$ coefficient polynomials. To verify that (4) is an isomorphism for the specified resultant, rather than appeal to abstract Hermite reciprocity, take monic root alphabets $Y$ and $Z$ of lengths $n$ and $2n$. The resultant is

$$
\prod_{i=1}^{n}\prod_{j=1}^{2n}(y_i-z_j).
$$

The dual Cauchy determinant identity expands this as

$$
\boxed{\sum_{\lambda\subseteq((2n)^n)}
(-1)^{|\lambda|}s_\lambda(Y)s_{(\lambda')^c}(Z),}
\tag{5}
$$

where the complement on the right is taken in $(n^{2n})$. Indeed, apply $\prod(1+X_iT_j)=\sum_\lambda s_\lambda(X)s_{\lambda'}(T)$ with $T_j=-z_j^{-1}$, and multiply by $\prod_jz_j^n$; the sign $(-1)^{2n^2}$ is one. The two rectangular Schur families are bases, and transposition followed by complement is a bijection between their labels. Thus (5) is a signed permutation matrix for the pairing. Homogenization restores the leading coefficients and proves (4).

Consequently there is a uniquely determined invertible operator on the complete degree-$n$ space,

$$
\boxed{A_n=\rho_n(\alpha_n^\vee)^{-1},
\qquad A_n(\ell_F^n)=\operatorname{Res}(F,-).}
\tag{6}
$$

The second identity determines $A_n$ because $\alpha_n^\vee$ is surjective. This is a comparison of two specified reciprocity maps, with all normalization retained.

## Polarization gives the full operator identity

Let $\Delta_{n,1}$ be normalized symmetric comultiplication, so $\Delta_{n,1}(z^{n+1})=z^n\otimes z$. Put

$$
\boxed{B_n=\operatorname{mult}\circ(A_n\otimes1)\circ\Delta_{n,1}
\quad\text{on }\operatorname{Sym}^{n+1}(E^*).}
\tag{7}
$$

Then the entire actual extended operator satisfies

$$
\boxed{\Psi_{\mathrm{ext}}^\vee=B_n\alpha_{n+1}^\vee,
\qquad \Psi_{\mathrm{ext}}=\alpha_{n+1}B_n^\vee.}
\tag{8}
$$

For the proof, apply the first composition to an evaluation tensor $F^{2n+2}$. Equations (3), (6), and (7) give

$$
F^{2n+2}\longmapsto\ell_F^{n+1}
\longmapsto\ell_F\operatorname{Res}(F,-),
$$

which is exactly the transpose of (2). Evaluation tensors span, proving (8).

If $I_{n+1}=\ker\alpha_{n+1}$, the correct full kernel relation is therefore

$$
\boxed{\ker\Psi_{\mathrm{ext}}=(B_n^\vee)^{-1}(I_{n+1}).}
\tag{9}
$$

Invertibility of $A_n$ alone does not prove invertibility of its polarized operator $B_n$. Equation (9) also does not replace $B_n^\vee$ by the identity. The [uniform square-root relation](rectangle-power-kernel-obstruction.md) shows that equality of the two kernels without this operator is false for $n\ge3$.

## The natural positive-metric argument fails

Equip $E$ with the standard binary-form Hermitian metric and its symmetric powers with the induced metric. Distinct monomials in the coefficient functionals $q\mapsto[x^j]q$ are orthogonal.

For any $1\le k\le n-1$, take

$$
F=u^{n-k}v^k.
$$

Then $\ell_F$ is a nonzero multiple of the single interior coefficient functional $q\mapsto[x^{2k}]q$, whereas $\operatorname{Res}(F,Q)$ is a nonzero product of powers of the endpoint coefficient functionals $[x^0]q$ and $[x^{2n}]q$. Hence

$$
\boxed{\langle\ell_F^n,A_n\ell_F^n\rangle=0,
\qquad
\langle\ell_F^{n+1},B_n\ell_F^{n+1}\rangle=0.}
\tag{10}
$$

The vectors and their displayed images are nonzero. Thus neither operator is strictly accretive, positive definite, or negative definite in this standard metric. No claim about every possible invariant metric is made. Equation (10) does not imply that either operator is singular.

## The original width is not preserved by comparison

Let $E_{\le n}=\mathbb C[x]_{\le n}\subset E$ and $T_n=\operatorname{Sym}^{n+1}E_{\le n}$. This is the original source. Under (3), its coordinate ring image is the degree-$(n+1)$ part of $\mathbb C[b_0,\ldots,b_n]$, up to the nonzero normalizations in (1).

The quadrics $b_0,\ldots,b_n$ are algebraically independent: their Jacobian in $a_0,\ldots,a_n$ is triangular with diagonal $2a_0$, so has determinant $(2a_0)^{n+1}$. Therefore $I_{n+1}\cap T_n=0$. Nonetheless,

$$
\boxed{B_n^\vee T_n\not\subseteq T_n+I_{n+1}
\qquad(n\ge2).}
\tag{11}
$$

To prove this, take $q=x^n$. The two signs from the homogeneous resultant and (1) cancel, giving

$$
\Psi_{\mathrm{ext}}(q^{n+1})
=\frac{a_0^na_n^n b_n}{\binom{2n}{n}}.
\tag{12}
$$

This is not a polynomial in $b_0,\ldots,b_n$. On $a_0\ne0$, write

$$
a_j=a_0[z^j]\left(1+\sum_{r=1}^{n}\frac{b_r}{b_0}z^r\right)^{1/2},
\qquad b_0=a_0^2.
$$

In the expression of $a_0^na_n^n b_n$ as a Laurent polynomial in $b_0,b_1,\ldots,b_n$, the term with maximal $b_1$ exponent is

$$
\boxed{\binom{1/2}{n}^{\!n}
b_0^{-n(n-1)}b_1^{n^2}b_n.}
\tag{13}
$$

It is nonzero and cannot cancel: in each factor $a_n/a_0$, the only term with $b_1$ exponent $n$ is $\binom{1/2}{n}(b_1/b_0)^n$. Algebraic independence makes a negative power of $b_0$ incompatible with membership in the polynomial subring. Equations (8) and (12) now prove (11).

Thus the correct polarized comparison neither supplies a definite operator in the standard metric nor preserves the original width modulo the square ideal. Both are uniform obstructions to immediate consequences of (8), rather than counterexamples to the actual rectangle map.

## The actual conormal response

Return to the coefficient notation of the preceding bridge. For an arbitrary descended source $Q$, let

$$
P(F,x)=Q((t-x)F(t))=\sum_{r=0}^{n}f_r(F)x^r,
\qquad c_r=\frac{(-1)^rf_r}{\binom{2n}{r}}.
$$

For every $h\in R_n$, write

$$
H_{h,r}=\alpha_n^{-1}(hc_r),\qquad
\Theta_h=\sum_{r=0}^{n}B_rH_{h,r}.
\tag{14}
$$

Here $B_r\mapsto b_r$ uses the ordinary coefficient form of $\alpha_n$; this is the same isomorphism after the basis normalizations in (1). If the actual row is zero, then $\Theta_h\in I_{n+1}$ for every $h$.

Let $F(t)$ be monic with distinct roots $y_i$, and set

$$
F_i(t)=\frac{F(t)}{t-y_i},\qquad
F_i(t)^2=\sum_{s=0}^{2n-2}\gamma_{i,s}t^{2n-2-s}.
$$

The direction $v^2F_i^2$ in homogeneous degree $2n$ has coefficient vector $(0,0,\gamma_{i,0},\gamma_{i,1},\ldots)$. These $n$ directions form a basis of the normal space to the square locus at $F^2$: tangent directions are $2FA$, and evaluation at the $n$ roots annihilates the tangent space while sending the indicated normal directions to a diagonal matrix with entries $F_i(y_i)^2\ne0$.

Define the lower-parameter row by

$$
\mathcal L_{F_i}^{(n-1)}(x^s)
=\frac{(-1)^s\gamma_{i,s}}{\binom{2n-2}{s}}.
$$

Direct differentiation of (14) gives the exact full conormal component

$$
\boxed{\begin{aligned}
D_{v^2F_i^2}\Theta_h(F^2)
={}&\frac{h(F)}{(2n)(2n-1)}
\mathcal L_{F_i}^{(n-1)}\bigl(\partial_x^2P(F,x)\bigr)\\
&+\sum_{r=0}^{n}b_r(F)\,
D_{v^2F_i^2}H_{h,r}(F^2).
\end{aligned}}
\tag{15}
$$

For the first term, use $D_{v^2F_i^2}B_r=\gamma_{i,r-2}$ and

$$
\binom{2n}{s+2}^{-1}
=\frac{(s+2)(s+1)}{(2n)(2n-1)}\binom{2n-2}{s}^{-1}.
$$

The first line of (15) is precisely the lower-parameter second-derivative moment that occurs in the earlier boundary detector. The second line is the normal derivative of the unique square-coordinate lift. It cannot be dropped or replaced by a tangent derivative of $hc_r$.

There is a concrete root-coordinate interpretation of that correction. If $\widehat H$ is $H$ expressed as a symmetric polynomial in the $2n$ roots of its binary argument, split only the $i$th doubled root into $y_i+\epsilon,y_i-\epsilon$. The corresponding binary form is

$$
F^2-\epsilon^2v^2F_i^2,
$$

and therefore

$$
\boxed{D_{v^2F_i^2}H(F^2)
=-\frac12\left.\frac{d^2}{d\epsilon^2}
\widehat H(y_1,y_1,\ldots,y_i+\epsilon,y_i-\epsilon,\ldots)\right|_{\epsilon=0}.}
\tag{16}
$$

The [weighted first-order interaction formula](paired-normal-operator.md) gives a further explicit expression for these split-pair Hessians. Formula (15) already shows the exact interface with the corrected lower-parameter Wronskian problem, retaining the normal lift correction.

Finally, for a fixed $h$ and a row-killed source, all components in (15) vanish identically in squarefree $F$ if and only if $\Theta_h=0$. Indeed, the tangent derivatives already vanish because $\Theta_h\in I$. If all normal derivatives vanish too, every ordinary coefficient derivative of $\Theta_h$ restricts to zero on the square locus. Those derivatives have degree $n$, and $I_n=0$ by the injectivity of $\alpha_n$. Thus every derivative is the zero polynomial, and the homogeneous polynomial $\Theta_h$ is zero. This argument uses the gradient and does not identify symbolic and ordinary ideal squares.

## Remaining obligation

Equation (8) is an exact all-source operator factorization, and (15) is an exact all-source conormal formula. Neither has been shown to force the descended source $Q$ to vanish. The full symmetric descent condition would have to control the second line of (15) together with its first line; it has not been proved to make either line vanish separately. Even a proof that all $\Theta_h$ vanish would still need to recover $Q$ from that stronger family of identities.

The square equation space, its ordinary degree-$n$ vanishing, and the unique normalization inverse are used at their exact ranges. Full rectangle injectivity, extended surjectivity, and RC remain unresolved.
