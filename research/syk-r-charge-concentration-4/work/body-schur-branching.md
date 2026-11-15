# Exact Schur branching and the diagonal complement

Date: 2026-11-15. Status: the full branching, grading shift, tridiagonal complement action, and nonzero diagonal coefficient below are proved uniformly. They retain every inter-summand projection. The derivation awaits independent review and does not assert a compound rank.

The [entry](../ENTRY.md) was read in full. The actual identification $M_{r,2c}=V_{\operatorname{Sp}_4}(r+2c,r)$ and its grading are the accepted [body decomposition](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md). The quadratic five-dimensional tensor is the one proved in [the primitive metric note](body-primitive-metric.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Two-column polynomial realization

Let $V=E\oplus U$ with $E=\langle e,f\rangle$, $U=\langle u,v\rangle$, and put two copies of its coordinates into columns $p,q$. The symplectic invariant is

$$
I=e_pv_q-f_pu_q+u_pf_q-v_pe_q.
\tag{1}
$$

Its constant-coefficient contraction, with the normalization $\Delta I=4$, is

$$
\Delta=\partial_{e_p}\partial_{v_q}
-\partial_{f_p}\partial_{u_q}
+\partial_{u_p}\partial_{f_q}
-\partial_{v_p}\partial_{e_q}.
\tag{2}
$$

Use the column raising operator

$$
\mathcal E=p\cdot\partial_q.
$$

The complete two-row Schur module has the standard highest-column realization

$$
\mathscr S_{a,b}
=\ker\mathcal E\big|_{\operatorname{Sym}^aV\otimes\operatorname{Sym}^bV}
\cong\mathbb S_{(a,b)}V,
\qquad a\ge b\ge0.
\tag{3}
$$

For example, (3) follows by the column $\mathfrak{sl}_2$ decomposition of the polynomial algebra on two columns: the highest vector of column weight $(a,b)$ has precisely GL$(V)$ highest weight $(a,b)$. The operators $I$ and $\Delta$ commute with $\mathcal E$ and with the symplectic action. With $N$ the total polynomial Euler operator,

$$
\boxed{[\Delta,I]=N+4.}
\tag{4}
$$

If $H$ is homogeneous of total degree $m$ with $\Delta H=0$, repeated use of (4) gives

$$
\boxed{\Delta(I^kH)=k(m+k+3)I^{k-1}H.}
\tag{5}
$$

The coefficient is nonzero for every positive $k$ in the present polynomial range.

## Complete symplectic branching

Let

$$
\mathscr H_{a,b}=\mathscr S_{a,b}\cap\ker\Delta.
$$

Equation (5), or elementary induction using the highest nonzero power of $\Delta$, gives the direct harmonic decomposition

$$
\boxed{
\mathscr S_{a,b}
=\bigoplus_{k=0}^{b}I^k\mathscr H_{a-k,b-k}.
}
\tag{6}
$$

Here is an elementary identification of each harmonic summand. The polynomial

$$
e_p^{a-b}(e_pf_q-f_pe_q)^b
\tag{7}
$$

is killed by $\mathcal E$ and $\Delta$. For the symplectic Borel choosing $E$ as the positive isotropic plane, it is a highest vector of weight $(a,b)$. Thus $\mathscr H_{a,b}$ contains $V_{\operatorname{Sp}_4}(a,b)$. Surjectivity of $\Delta:\mathscr S_{a,b}\to\mathscr S_{a-1,b-1}$ follows from (5). The ordinary dimension formula gives

$$
\dim\mathscr S_{a,b}
=\frac{(a-b+1)(a+2)(a+3)(b+1)(b+2)}{12}.
$$

Subtracting the same formula at $(a-1,b-1)$ yields

$$
\dim\mathscr H_{a,b}
=\frac{(a-b+1)(a+2)(b+1)(a+b+3)}6,
$$

exactly the type-$C_2$ Weyl dimension of the irreducible already contained in it. Therefore

$$
\mathscr H_{a,b}=V_{\operatorname{Sp}_4}(a,b).
\tag{8}
$$

Take $a=s+2c$, $b=s$. Equations (6)–(8) prove the complete multiplicity-free restriction

$$
\boxed{
\mathbb S_{(s+2c,s)}\mathbb C^4
\big|_{\operatorname{Sp}_4}
=\bigoplus_{r=0}^{s}I^{s-r}M_{r,2c}.
}
\tag{9}
$$

Every monomial of $I$ has exactly one coordinate from the new row $U$. The harmonic highest vector (7) has new-row degree zero, and the actual $x,y,z$ each increase that degree by one. Thus the summand in (9) has relative grading shift $s-r$. In particular its critical, middle, and next degrees align with the ambient new-row degrees $s+c-1,s+c,s+c+1$, respectively. Formula (9) is an actual graded decomposition under the three body multipliers.

## The full complement and its block action

Write

$$
\mathfrak{sl}_4=\mathfrak{sp}_4\oplus\mathfrak p,
$$

where $\mathfrak p$ is the traceless symplectic-self-transpose complement. It is the five-dimensional irreducible symplectic representation of highest weight $(1,1)$. In the present row coordinates it is spanned by

$$
D=\sum_{\alpha=p,q}(u_\alpha\partial_{e_\alpha}
+v_\alpha\partial_{f_\alpha}),
\quad
F=\sum_{\alpha=p,q}(e_\alpha\partial_{u_\alpha}
+f_\alpha\partial_{v_\alpha}),
\quad
\mathbf K_{\rm b}=\mathbf J_E-\mathbf J_U.
\tag{10}
$$

Their new-row degrees are $+1,-1,0$, with three components in the last degree. They do not in general preserve an individual summand of (9).

For $X\in\mathfrak p$, define

$$
\delta_X=[\Delta,X],\qquad \beta_X=XI.
$$

The first is constant-coefficient of order two and commutes with $\Delta$. Normal ordering gives the exact identities

$$
\boxed{\Delta\beta_X=0,\qquad [\Delta,\beta_X]=2X.}
\tag{11}
$$

The traceless hypothesis is used: for a scalar endomorphism, the second identity has the additional scalar trace term. For example,

$$
\delta_D=2(\partial_{e_p}\partial_{f_q}
-\partial_{f_p}\partial_{e_q}),
\qquad
\beta_D=2(u_pv_q-v_pu_q),
$$

which verifies the same factor two directly for the grade-$+1$ component. Symplectic covariance supplies the full five-dimensional tensor identity.

For $H\in\mathscr H_{r+2c,r}$, put $m=2r+2c$ and define three actual harmonic maps

$$
\begin{aligned}
Z_-(X,H)&=\delta_XH,\\
Z_0(X,H)&=XH-\frac{I}{m+2}\delta_XH,\\
Z_+(X,H)&=\beta_XH-\frac{2I}{m+4}XH
+\frac{I^2}{(m+3)(m+4)}\delta_XH.
\end{aligned}
\tag{12}
$$

Equations (4) and (11) prove that all three are killed by $\Delta$. They also remain in the kernel of $\mathcal E$, since every displayed operation commutes with the column action. Their harmonic types are respectively $M_{r-1,2c}$, $M_{r,2c}$, and $M_{r+1,2c}$.

For the ambient exponent $k=s-r$, the complete action is

$$
\boxed{
\begin{aligned}
X(I^kH)={}&kI^{k-1}Z_+(X,H)\\
&+\frac{m+2k+4}{m+4}I^kZ_0(X,H)\\
&+\frac{m+k+3}{(m+2)(m+3)}I^{k+1}Z_-(X,H).
\end{aligned}}
\tag{13}
$$

To derive (13), write $X(I^kH)=I^kXH+kI^{k-1}\beta_XH$. Equations (12) give

$$
XH=Z_0+\frac{I}{m+2}Z_-,
\qquad
\beta_XH=Z_++\frac{2I}{m+4}Z_0
+\frac{I^2}{(m+2)(m+3)}Z_-.
$$

Substitution proves every coefficient in (13). Thus the exact complement action is tridiagonal in $r$, with all projections retained. The upward term vanishes at $r=s$ because $k=0$. The downward term vanishes at $r=0$ because a column-$q$ derivative annihilates that summand.

The neighboring maps are genuine. On (7), with $a-b=2c$ and $b=r\ge1$,

$$
\delta_DH=2r(2c+r+1)e_p^{2c}
(e_pf_q-f_pe_q)^{r-1}\ne0.
\tag{14}
$$

Consequently the downward complement family is nonzero at every interior edge. The inherited compact Schur form makes distinct symplectic summands orthogonal, and the complement is closed under compact adjoint, so the reverse family is also nonzero. No individual summand may be declared stable under the entire complement.

## Unique diagonal vector tensor

For $c>0$, the diagonal five-dimensional tensor occurs exactly once in $\operatorname{End}(M_{r,2c})$. A direct Weyl-numerator proof fixes this multiplicity. Under $\mathfrak{sp}_4\cong\mathfrak{so}_5$, the module has orthonormal highest weight

$$
\mu=(r+c,c),
$$

and the vector representation has weights $0,\pm\epsilon_1,\pm\epsilon_2$, each once. Multiply the type-$B_2$ Weyl numerator at $\mu+\rho$, $\rho=(3/2,1/2)$, by this invariant five-weight sum. It becomes the sum of Weyl alternants at $\mu+\rho+\nu$ over those five weights.

When $c>0$, the zero-weight contribution is regular and is the unique alternant yielding $V_\mu$. If $r=0$, the $-\epsilon_1$ and $+\epsilon_2$ terms lie on the reflecting wall and vanish; otherwise they give the two corresponding neighboring dominant representations. The $\pm\epsilon_2$ boundary produces no cancellation of $V_\mu$ because $c>0$. This proves

$$
\boxed{
\dim\operatorname{Hom}_{\operatorname{Sp}_4}
(V_{(1,1)}\otimes M_{r,2c},M_{r,2c})=1
\qquad(c>0).
}
\tag{15}
$$

For comparison, at $c=0$ the $-\epsilon_2$ alternant reflects to the negative of the zero-weight alternant, so the diagonal multiplicity is zero. That separate scalar endpoint is retained rather than included in (15).

## Exact diagonal scalar

Retain the actual body vector $\mathbf S$ and define the quadratic complement component

$$
\boxed{\mathcal B=2\mathbf J_{\rm b}\cdot\mathbf S.}
\tag{16}
$$

With $S_+=x$, $S_-=-z$, $S_z=-y$, the actual flavor commutators give

$$
\mathcal B=-(zE-xF+yH).
$$

Thus $\mathcal B$ is the negative of $\mathcal V_+$ in the proved five-dimensional tensor of [the primitive metric note](body-primitive-metric.md). It is an actual quadratic enveloping vector, with the same grade-$+1$, flavor-scalar position as $D$.

The diagonal harmonic map $Z_0(D,-)$ is another such vector. To compare them, set

$$
d=2c,\qquad K=e_pf_q-f_pe_q,
\qquad H_r=e_p^dK^r.
$$

The literal polynomial derivatives give

$$
DH_r=d\,u_pe_p^{d-1}K^r+r e_p^dK^{r-1}I,
\qquad
\delta_DH_r=2r(d+r+1)e_p^dK^{r-1}.
$$

Therefore

$$
Z_0(D,H_r)
=d\left[u_pe_p^{d-1}K^r
-\frac{r}{2r+d+2}e_p^dK^{r-1}I\right].
\tag{17}
$$

Here is an explicit calculation of the corresponding quadratic vector, retaining the column relation. Define column operators

$$
K_{\alpha\beta}=E_\alpha\cdot\partial_{E_\beta}
+U_\alpha\cdot\partial_{U_\beta},
\qquad D_{\alpha\beta}=U_\alpha\cdot\partial_{E_\beta}.
$$

Pauli normal ordering on two columns gives

$$
\mathcal B=\sum_{\alpha,\beta=p,q}
K_{\alpha\beta}D_{\beta\alpha}-\frac N2D.
\tag{18}
$$

On a highest-column vector of bidegree $(r+d,r)$, commute the column operators to the right and use $K_{pq}H_r=0$. Equation (18) becomes

$$
\mathcal BH_r
=c(D_{pp}-D_{qq})H_r+D_{pq}K_{qp}H_r.
$$

Since $K_{qp}H_r=d e_qe_p^{d-1}K^r$, direct differentiation gives

$$
\mathcal BH_r
=d(r+c+1)u_pe_p^{d-1}K^r
-cr e_p^dK^{r-1}I
=(r+c+1)Z_0(D,H_r).
\tag{19}
$$

For $c>0$, (17) is nonzero. Both sides of (19) are the same component of equivariant vector tensors, and (15) makes that tensor space one dimensional. Hence (19) is the global identity on the entire harmonic module:

$$
\boxed{Z_0(D,-)=\frac1{r+c+1}\mathcal B_r.}
\tag{20}
$$

Let $P_r$ denote the projection onto the full summand $I^{s-r}M_{r,2c}$ in (9). The diagonal coefficient in (13), followed by (20), now proves

$$
\boxed{
P_rDP_r
=\frac{s+c+2}{(r+c+1)(r+c+2)}\mathcal B_r
\qquad(c>0).
}
\tag{21}
$$

The identification by multiplication with $I^{s-r}$ is understood on the right. Every displayed scalar is nonzero. The other four complement components have the same scalar once their quadratic vector tensor is normalized by the $D$ component; this follows from symplectic covariance, not from declaring the ambient summand stable.

At the top harmonic summand $r=s$, (21) reduces to $P_sDP_s=\mathcal B_s/(s+c+1)$. At depth zero $s=r=0$, it reduces to the already established oscillator identity $\mathcal B_0=(c+1)D$.

## Projected Ward identity without discarded leakage

The literal ambient identity is

$$
[K_{{\rm b},i},S_j]=-\tfrac12\delta_{ij}D.
$$

Every $S_j$ belongs to $\mathfrak{sp}_4$, so it is block diagonal in (9). Thus projection gives the exact identity

$$
\boxed{
[P_rK_{{\rm b},i}P_r,S_{j,r}]
=-\tfrac12\delta_{ij}P_rDP_r.
}
\tag{22}
$$

There is no omitted intermediate complement block in (22): only one complement operator occurs, and the other factor preserves $r$. This differs from a product of two complement operators, where the genuine neighboring blocks in (13) would contribute and could not be discarded.

Dividing (22) by the nonzero coefficient in (21) supplies an intrinsic quadratic-vector Ward identity on every positive-label $M_{r,2c}$. Any subsequent kernel-to-cokernel use must still retain the relevant pairing, full next-kernel multiplicity, and actual projected normal. The branching and Ward identities alone do not establish all-channel injection or the universal RC proposition.
