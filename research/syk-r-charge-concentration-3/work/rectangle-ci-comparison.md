# The exact loss in the complete-intersection comparison

Date: 2026-10-28. Status: the natural comparison map, its zero critical component, the explicit cubic Koszul homotopy, and the two distinct lifting obligations below are proved. The comparison does not close the descended all-$h$ problem. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was used.

The actual Cauchy complete intersection and its half-row quotient are from [rectangle-koszul-descent.md](rectangle-koszul-descent.md). The original restricted Koszul module, all-$h$ condition, and coefficient grading are from [rectangle-conormal-closure.md](rectangle-conormal-closure.md). No equality of Hilbert series is used to identify their classes.

## The original complex and its critical degree

Let $R=\mathbb C[a_0,\ldots,a_n]=\mathbb C[s,\xi_1,\ldots,\xi_n]$, let $b_r$ be the coefficients of the actual binary square, and put

$$
J=(b_0,\ldots,b_{2n}),\qquad J_0=(b_0,\ldots,b_n).
$$

Assign degree two to each basis vector $e_r$ of $E_0$, and consider the actual complex

$$
\mathcal C_R:\quad
J^{n-1}\otimes\Lambda^2E_0
\xrightarrow{\delta_2}
R\otimes E_0
\xrightarrow{\delta_1}R,
\qquad\delta_1(e_r)=b_r.
\tag{1}
$$

Its homology in position one is the restricted module $\mathscr H_n$. For a descended source of coefficient degree $n$,

$$
z_Q=\sum_{r=0}^{n}c_r e_r,
\qquad c_r=\frac{(-1)^r[x^r]Q((t-x)F)}{\binom{2n}{r}},
$$

the coefficient degree is $n$ and the total internal degree is $n+2$. The row equation is $\delta_1z_Q=0$. The all-$h$ zero-lift condition is exactly $\mathfrak m^n[z_Q]=0$ in $\mathscr H_n$.

The left term of (1) starts in internal degree $2n+2$. Therefore no restricted boundary occurs in internal degree $n+2$. In particular a nonzero literal cycle of that degree is a nonzero class in $\mathscr H_n$.

## The natural critical comparison is zero

Use the exact Cauchy quadrics

$$
t_i=\xi_i\left(s+\sum_{j\ne i}\frac{\xi_j}{y_i-y_j}\right),\qquad
L=\sum_i\xi_i,\qquad\ell=s+L,
$$

and form

$$
\mathcal A=R/(t_1,\ldots,t_n,\ell),\qquad
D=\mathcal A/(\overline b_0,\ldots,\overline b_n).
\tag{2}
$$

The accepted complete-intersection calculation proves $D_n=0$ for every $n\ge3$. The coefficient projection $R\to D$ gives a literal chain map

$$
\mathcal C_R\longrightarrow D\otimes_R\mathcal C_R.
\tag{3}
$$

In the critical internal degree, its position-one target is

$$
\boxed{\bigl(D\otimes_R(R\otimes E_0)\bigr)_{n+2}=D_n\otimes E_0=0.}
\tag{4}
$$

Consequently (3) is zero on the entire critical source, before imposing the row equation or the all-$h$ condition. In particular it is zero on every coefficient vector arising from a descended $Q$.

This does not show that the unknown descended kernel is nonzero. It shows that faithfulness on that kernel cannot be supplied by the degree-$n$ vanishing theorem itself. An assertion of faithfulness for this zero map would already assert that the original kernel is zero.

The same observation holds for any alternate complete-intersection reduction whose corresponding half quotient has degree $n$ equal to zero. Taking all such reductions, including varying linear forms, still gives a product of zero critical comparison maps. Information would have to be retained through a connecting map or a primitive with its original coefficient restrictions, rather than through the coefficient projection (3).

## Actual classes lost by forgetting the restricted boundary

There is a second exact loss even before applying (2). The inclusion of (1) into the ordinary Koszul complex on $b_0,\ldots,b_n$ forgets the coefficient ideal $J^{n-1}$ in position two. It kills the finite-length submodule

$$
\frac{\operatorname{im}\delta_2}{J^{n-1}\operatorname{im}\delta_2}
\subseteq\mathscr H_n.
$$

For an explicit uniform class, take any nonzero $d\in R_{n-2}$ and distinct indices $r,s\le n$. Then

$$
\boxed{z=d(b_s e_r-b_r e_s)}
\tag{5}
$$

is a nonzero critical class of the actual restricted module. Its coefficient degree is $n$, below the degree $2n$ of the restricted boundaries. Yet it is an ordinary Koszul boundary, so the ordinary-complex comparison kills it.

The example uses the actual $b_r$, not independent replacement quadrics. It is not claimed to come from a symmetric descended source $Q$, and it does not satisfy the all-$h$ condition in general; the scalar level-conductor lemma in the earlier note excludes the latter for a nonzero single two-component cycle. Its role is to show rigorously which genuine module classes the comparison can discard. Faithfulness on the special descended all-$h$ subspace remains a separate obligation.

## An exact cubic identity in the Cauchy cone

Let

$$
\mathcal B=R/(t_1,\ldots,t_n).
$$

This retains the cone and its grading before the Artinian reduction. Skew symmetry gives the exact identity in $R$

$$
\sum_i t_i=sL.
\tag{6}
$$

Write $F_0(t)=t^n+f_1t^{n-1}+f_2t^{n-2}+\cdots$ and put $P_1=\sum_i y_i\xi_i$. The original first coefficients of $F=sF_0+\sum_i\xi_iF_0/(t-y_i)$ are

$$
a_0=s,\qquad a_1=f_1s+L,\qquad a_2=f_2s+f_1L+P_1.
$$

Thus

$$
b_0=s^2,
\qquad b_2=(f_1^2+2f_2)s^2+4f_1sL+L^2+2sP_1.
$$

Define the actual linear coefficient

$$
K=(3-f_1^2-2f_2)s+(3-4f_1)L-2P_1.
$$

Expanding $(s+L)^3$ proves the identity with every cone correction retained:

$$
\boxed{\ell^3=s b_0+L b_2+K\sum_i t_i.}
\tag{7}
$$

In $\mathcal B$ this becomes

$$
\boxed{\ell^3=s b_0+L b_2.}
\tag{8}
$$

This identity also makes the localization boundary explicit. The original half sequence generates the unit ideal in $\mathcal B[\ell^{-1}]$, and its ordinary Koszul complex there is contractible. Exactness after this localization is therefore much weaker than recovery in the restricted module (1).

## The concrete chain homotopy and its degree

In the ordinary Koszul complex over $\mathcal B$, let

$$
\eta=s e_0+L e_2.
$$

Equation (8) gives $\delta\eta=\ell^3$. Hence exterior multiplication by $\eta$ is an exact chain homotopy for multiplication by $\ell^3$:

$$
\boxed{\delta(\eta\wedge v)+\eta\wedge\delta v=\ell^3v.}
\tag{9}
$$

For a critical cycle and $n\ge3$, it gives the explicit primitive

$$
\boxed{\ell^n z_Q
=\delta\bigl(\ell^{n-3}\eta\wedge z_Q\bigr)
\quad\text{over }\mathcal B.}
\tag{10}
$$

Its coefficient degree is exactly

$$
(n-3)+1+n=2n-2.
$$

This is the degree of the permitted normalization space

$$
A_{n-1}=\alpha_{n-1}(S_{n-1})=(J^{n-1})_{2n-2},
$$

but equality of degrees does not place the primitive there. The coefficients $\ell^{n-3}s c_r$ and $\ell^{n-3}L c_r$ in (10) have not been shown to belong to $A_{n-1}$, even after passage to the cone.

There is also an exact description before imposing the cone equations. Append Koszul generators $\tau_i$ for the $t_i$ and set

$$
\widetilde\eta=s e_0+L e_2+K\sum_i\tau_i.
$$

Equation (7) says that its differential in the combined ordinary Koszul complex on $(b_0,\ldots,b_n,t_1,\ldots,t_n)$ is $\ell^3$. Consequently the lifted primitive contains the additional terms

$$
\ell^{n-3}K\sum_i\tau_i\wedge z_Q.
\tag{11}
$$

These are the explicit tangent-cone corrections. They are not permitted boundaries of the original complex (1), whose position-two generators involve only the $b_r$.

Thus using (10) in the original all-$h$ problem has two independent obligations:

* Lift the cone primitive back to $R$ and remove the extra $t_i$-generator terms (11) using an actual correction.
* Place the corrected, $b$-only primitive coefficients in $A_{n-1}$, retaining their shared dependence on the multiplier.

The ordinary complete-intersection homotopy proves neither obligation. It also treats only the multiplier $h=\ell^n$; the original condition requires all $h\in R_n$ with their correlated coefficient placement.

Even variation of the base form does not make these particular homotopy multipliers exhaustive. The coefficient formulas above give

$$
\ell=s+L=a_1+(1-f_1)a_0.
$$

Thus this explicit family stays in the pencil $\langle a_0,a_1\rangle$, and its degree-$n$ powers span only a subspace of $\operatorname{Sym}^n\langle a_0,a_1\rangle\subset R_n$. It cannot replace the all-$h$ quantifier. Other regular linear forms may define other complete-intersection reductions, but the specific homotopy (7) would have to be replaced and proved for them.

## Every degree-$n$ multiplier on the cone

There is a stronger ordinary-complex statement for the complete multiplier space in a uniform range. Set

$$
E=R/(t_1,\ldots,t_n,J_0),\qquad
m=\max\left\{2,\left\lfloor\frac{n+1}{2}\right\rfloor\right\}.
$$

Equation (7) gives $\ell^3=0$ in $E$, while $E/(\ell)=D$ and the accepted half-quotient theorem gives $D_d=0$ for $d>m$. Filter $E$ by $E\supseteq\ell E\supseteq\ell^2E\supseteq0$. Each piece $\ell^jE/\ell^{j+1}E$ is a quotient of $D$ shifted upward by degree $j$. Consequently

$$
\boxed{E_d=0\qquad(d>m+2).}
\tag{12}
$$

For every $n\ge6$, one has $n>m+2$. Therefore every homogeneous multiplier $h\in R_n$ has an exact homogeneous representation

$$
\boxed{h=\sum_{i=1}^{n}u_i t_i+\sum_{r=0}^{n}v_r b_r,
\qquad u_i,v_r\in R_{n-2}.}
\tag{13}
$$

Representations can be selected linearly in $h$ by a linear splitting of this finite-dimensional surjection. For any original row cycle $z$ with coefficient degree $n$, (13) gives the ordinary combined-Koszul primitive

$$
\boxed{hz=
\delta\left(\left(\sum_rv_r e_r+\sum_i u_i\tau_i\right)\wedge z\right).}
\tag{14}
$$

After passage to the cone, the terms involving $\tau_i$ disappear and the remaining primitive uses only the $b_r$. Every coefficient in (14) has degree $(n-2)+n=2n-2$.

Thus, on the cone, ordinary Koszul boundaries satisfy the all-degree-$n$ multiplier condition for **every** cycle when $n\ge6$, without using symmetric descent or the original all-$h$ hypothesis. This is an exact loss of discriminating information. It still does not place the $b$-primitive coefficients in $A_{n-1}$, and lifting it to $R$ still retains the extra $t_i$ terms in (14).

In particular, the nonzero two-component class (5) is killed by this ordinary comparison even though its original all-$h$ condition is excluded by the level-conductor lemma. The complete-intersection reduction cannot identify the two multiplier conditions. No claim that this example is a descended $Q$ is made.

## Where a derived comparison would retain information

The sequence $(t_1,\ldots,t_n,\ell)$ is regular, with $n$ quadratic entries and one linear entry. Its Koszul resolution can therefore compute the derived base change of (1) to $\mathcal A$ without declaring the original $t_i$ corrections to be zero.

In critical total internal degree $n+2$, a term involving $j$ quadratic resolution generators and $\varepsilon\in\{0,1\}$ copies of the linear generator pairs with position one of (1) in coefficient degree

$$
\boxed{n-2j-\varepsilon.}
\tag{15}
$$

These lower-degree terms can remain nonzero even though the final coefficient projection to $D_n$ is zero. They are exactly the locations where a degree-shifting connecting map or correction primitive could retain a lost class. No vanishing or faithful identification of those derived terms is asserted here.

The completed result is the explicit comparison failure and the actual homotopy with both corrections separated. The zero degree-$n$ half quotient cannot, by itself, imply closure of the descended restricted Koszul module. No nonzero descended rectangle kernel has been constructed, and the separate ordinary-row-to-all-normal-vanishing implication remains open. RC is unchanged.
