# The exact Koszul condition for vanishing conormal lift

Date: 2026-10-28. Status: the full Koszul reformulation, universal isotropic bound, level-conductor lemma, and coefficient-ideal consequence below are proved. The complete descended intersection remains unresolved. The unit entry was reread in full; no finite parameter enumeration or numerical rank certificate was used.

This continues the [complete conormal formula](paired-normal-operator.md) and incorporates the actual coefficient source from [coefficient boundary descent](rectangle-coefficient-descent.md). The new reformulation eliminates the inverse square map from the all-$h$ zero-lift condition. It does not discard its restrictions on coefficient placement.

## Complete source and lift

Let $n\ge2$,

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

Write $\mathfrak m=(a_0,\ldots,a_n)$ and

$$
J=(b_0,\ldots,b_{2n}),\qquad J_0=(b_0,\ldots,b_n),\qquad
A_{n-1}=\alpha_{n-1}(S_{n-1})=(J^{n-1})_{2n-2}.
\tag{1}
$$

The established binary-power theorem makes $\alpha_n:S_n\to R_{2n}$ an isomorphism and makes $\alpha_{n-1}$ injective.

For an arbitrary homogeneous coefficient source $Q(g_0,\ldots,g_{n+1})$ of degree $n$, retain

$$
P(F,x)=Q((t-x)F(t))=\sum_{r=0}^{n}f_r(F)x^r,
\qquad c_r=\frac{(-1)^r f_r}{\binom{2n}{r}}\in R_n.
\tag{2}
$$

The actual fixed-row condition is $\sum_{r=0}^{n}b_r c_r=0$. For every $h\in R_n$, put

$$
H_{h,r}=\alpha_n^{-1}(hc_r),\qquad
\Theta_h=\sum_{r=0}^{n}B_r H_{h,r}.
\tag{3}
$$

The completed normal-response formula retains every derivative of $H_{h,r}$. If all its normal responses vanish for a row-killed source, then $\Theta_h=0$, because all first derivatives of $\Theta_h$ would belong to the zero degree-$n$ equation space of the square locus. The remaining recovery question is whether $\Theta_h=0$ for every $h$ forces this actual $Q$ to be zero.

## Removing the inverse square map

**Theorem.** For a fixed $h\in R_n$, the polynomial $\Theta_h$ is zero if and only if there are coefficients

$$
k_{h,rs}\in A_{n-1},\qquad k_{h,rs}=-k_{h,sr},\qquad k_{h,rr}=0,
$$

such that

$$
\boxed{hc_r=\sum_{s=0}^{n}b_s k_{h,rs}
\qquad(0\le r\le n).}
\tag{4}
$$

The restriction $k_{h,rs}\in A_{n-1}$ is essential: these are products of $n-1$ complete square coefficients, not arbitrary polynomials of degree $2n-2$.

**Proof.** The variables $B_0,\ldots,B_n$ form a regular sequence in the polynomial ring $S$, including its other variables $B_{n+1},\ldots,B_{2n}$. Their first syzygies are the Koszul syzygies. Thus $\sum B_rH_{h,r}=0$ is equivalent to

$$
H_{h,r}=\sum_{s=0}^{n}B_sK_{h,rs},\qquad
K_{h,rs}\in S_{n-1},\qquad K_{h,rs}=-K_{h,sr}.
$$

Apply $\alpha$ to obtain (4). Conversely, every $k_{h,rs}$ in (4) has a unique preimage in $S_{n-1}$. The resulting expression for $H_{h,r}$ agrees after $\alpha_n$ with $hc_r$, and hence agrees before it by injectivity. Skew symmetry then gives $\Theta_h=0$. $\square$

If (4) is solvable for every $h$, its solutions can be chosen linearly in $h$ by taking a linear splitting between these finite-dimensional spaces. No independent choice of coefficient data for different $h$ is thereby assumed.

## A graded module containing the full recovery problem

Let $E_0$ have basis $e_0,\ldots,e_n$, each assigned degree two, and form the actual Koszul maps over $R$,

$$
\delta_1(e_r)=b_r,\qquad
\delta_2(e_r\wedge e_s)=b_r e_s-b_s e_r.
$$

Define the graded module

$$
\boxed{\mathscr H_n=
\frac{\ker(\delta_1:R\otimes E_0\to R)}
{\delta_2(J^{n-1}\otimes\Lambda^2E_0)}.}
\tag{5}
$$

This is not the ordinary first Koszul homology: the denominator allows only coefficients from $J^{n-1}$. For an actual row-killed source, let

$$
z_Q=\sum_{r=0}^{n}c_r e_r\in\ker\delta_1,
\qquad \deg z_Q=n+2.
$$

Equation (4) is exactly the all-source equivalence

$$
\boxed{\Theta_h(Q)=0\text{ for every }h\in R_n
\quad\Longleftrightarrow\quad
\mathfrak m^n[z_Q]=0\text{ in }\mathscr H_n.}
\tag{6}
$$

Indeed, in total degree $2n+2$, the permitted coefficient degree in the denominator of (5) is $2n-2$, which is precisely the space $A_{n-1}$ in (1). The degree-$n$ monomials generate $\mathfrak m^n$, so testing $R_n$ is sufficient.

The incidence substitution in (2) is injective on coefficient polynomials: every generic degree-$(n+1)$ binary form has a linear factor and occurs as $(t-x)F$. Hence recovering $Q$ is equivalent to excluding the degree-$(n+2)$, $\mathfrak m^n$-annihilated classes in (5) that arise from that full substitution. Equation (6) is an actual Koszul-boundary question with the known power-ideal restriction, rather than a generic-catalecticant claim.

## Why a nondegenerate ambient catalecticant cannot be assumed

For $B\in\mathbb C^{2n+1}$, define

$$
\Lambda_B=\operatorname{ev}_B\circ\alpha_n^{-1}\in R_{2n}^*,
\qquad \mathcal C_B(h,d)=\Lambda_B(hd)\quad(h,d\in R_n).
$$

Then all $\Theta_h=0$ is equivalent to

$$
\sum_{r=0}^{n}B_r c_r\in\operatorname{rad}\mathcal C_B
\quad\text{for every }B.
\tag{7}
$$

The section in (7) is linear in $B$ and supported on its first $n+1$ coordinates. A pointwise nonzero radical is not such a section.

There is a uniform obstruction to declaring $\mathcal C_B$ generically nondegenerate. Suppose $n=2k$ and set

$$
U_k=\alpha_k(S_k)\subseteq R_n,
\qquad u=\dim U_k=\binom{2n+k}{k},\qquad m=\dim R_n=\binom{2n}{n}.
$$

For $H,D\in S_k$, multiplicativity and the unique degree-$n$ inverse give

$$
\boxed{\mathcal C_B(\alpha_kH,\alpha_kD)=H(B)D(B).}
\tag{8}
$$

For $B\ne0$, evaluation on $S_k$ is nonzero, so its kernel is a totally isotropic subspace of $U_k$ of dimension $u-1$. A symmetric bilinear form of rank $r$ on an $m$-dimensional complex space has totally isotropic dimension at most $m-\lceil r/2\rceil$. Consequently

$$
\boxed{\operatorname{rank}\mathcal C_B
\le\min\left\{m,\ 2(m-u+1)\right\}
\qquad(n\text{ even},\ B\ne0).}
\tag{9}
$$

At $B=0$ the form is zero. Whenever $2u-2>m$, (9) precludes nondegeneracy for every ambient parameter, including parameters outside the square locus. This is a symbolic rank bound for the complete family; no finite matrix was computed. The recovery problem must accommodate the actual varying radical and rule out its specific linear sections in (7).

## A level-conductor constraint

The coefficient restriction in (4) is strong enough to exclude a uniform source of false recovery kernels.

**Lemma.** For every $n\ge2$,

$$
\boxed{\{d\in R_{n-2}:dR_n\subseteq A_{n-1}\}=0.}
\tag{10}
$$

The literature input is the explicit last term in [Raicu–Sam–Weyman–Yang, Theorem 5.2](https://arxiv.org/html/2602.15175v2#S5.Thmtheorem5.2), specialized to $a=2$, $b=n$: the last free module resolving $J^{n-1}$ has only shift $3n-1$. Since $R$ has $n+1$ variables, this says that $R/J^{n-1}$ is Artinian and has its entire socle in degree $2n-2$.

Here is the deduction of (10). The ideal $J$ is primary to $\mathfrak m$, since $F^2=0$ forces $F=0$. Its power starts in degree $2n-2$, so any nonzero $d\in R_{n-2}$ remains nonzero modulo $J^{n-1}$. The nonzero submodule it generates in this Artinian quotient has a nonzero socle element. That element belongs to the socle of the quotient, so has degree $2n-2$. Thus some $h\in R_n$ has $hd\ne0$ modulo $J^{n-1}$, proving (10).

For example, this settles the complete recovery question for a single two-component Koszul relation, uniformly in $n$: if

$$
c_r=b_s d,\qquad c_s=-b_r d,\qquad c_j=0\ (j\notin\{r,s\}),
\quad r\ne s,
$$

and every $\Theta_h$ is zero, then $d=0$. Indeed, the polynomial identity $B_rH_{h,r}+B_sH_{h,s}=0$ and coprimality of $B_r,B_s$ force $H_{h,r}=B_sL_h$, $H_{h,s}=-B_rL_h$. Applying $\alpha$ and cancelling the nonzero $b_r,b_s$ shows $hd\in A_{n-1}$ for every $h$; use (10).

This is a restriction on potential Koszul generators of a recovery obstruction, not a full rectangle injection theorem. For a general mixture, different Koszul presentations can differ by higher relations among the actual $b_r$. The scalar level statement does not establish the needed level statement for the module (5).

## Saturation of the actual coefficient ideal

The all-$h$ condition gives scheme-theoretic membership, not merely membership in a radical:

$$
\boxed{\Theta_h(Q)=0\text{ for every }h\in R_n
\quad\Longrightarrow\quad c_r\in J_0\text{ for every }r.}
\tag{11}
$$

Indeed, (4) gives $\mathfrak m^n c_r\subseteq J_0$. The required saturation follows from [Bai–Gorsky–Kivinen, Corollary 5.4](https://arxiv.org/html/1805.01593v1#S5.Thmcor5.4): for the first $m$ coefficients of the square of a series in $m$ variables, the quotient has projective dimension $\lceil2m/3\rceil$. Our indexing is $m=n+1$, with generators exactly $b_0,\ldots,b_n$. The Auslander–Buchsbaum formula gives

$$
\operatorname{depth}(R/J_0)
=(n+1)-\left\lceil\frac{2(n+1)}3\right\rceil
=\left\lfloor\frac{n+1}3\right\rfloor\ge1.
$$

Thus $R/J_0$ has no nonzero element annihilated by a power of $\mathfrak m$, and (11) follows. The bound $n\ge2$ is retained here; the excluded two-variable jet quotient has depth zero.

## Consequence for the complete coefficient source

Suppose all $\Theta_h(Q)$ vanish. Let $k=\lfloor n/2\rfloor$. Then

$$
\boxed{c_r\in(a_0,\ldots,a_k)\text{ for every }r,
\qquad Q\in(g_0,\ldots,g_k).}
\tag{12}
$$

The first assertion follows from the stronger scheme-theoretic membership (11) and the following description of the reduced locus.

The reduced locus of $J_0$ is exactly

$$
V(J_0)=\{a_0=\cdots=a_k=0\}.
$$

Indeed, if the first nonzero coefficient of $F$ has index $j$, the first nonzero coefficient of $F^2$ has index $2j$. Vanishing of $b_0,\ldots,b_n$ is therefore equivalent to $j\ge k+1$. Since this is a reduced linear subspace, each $c_r$ lies in its prime ideal.

Consequently $P(F,x)$ vanishes whenever $F$ has those first $k+1$ coefficients zero. Multiplication by $t-x$ maps this locus dominantly onto the coefficient subspace $g_0=\cdots=g_k=0$: a generic remaining binary form has a finite linear factor. Equation (2) then implies that $Q$ vanishes on that entire linear subspace, proving the second assertion of (11).

For even full width, (12) agrees with the ideal condition already forced by the ordinary row equation. For odd full width, it strengthens the earlier restricted square-divisibility condition, but under the stronger premise that all the lifts vanish. The scheme-theoretic membership (11) is stronger still. None of these statements implies a common $g_0$ factor. Therefore they cannot be substituted for the exact factor descent or the complete normal-layer recurrence in [coefficient boundary descent, equation (12)](rectangle-coefficient-descent.md#an-exact-normal-layer-system).

The [exact incidence-contraction theorem](rectangle-jet-contraction.md) strengthens the source consequence to

$$
Q\in J_G=\left(\sum_{i+j=r}g_i g_j:0\le r\le n\right).
\tag{13}
$$

It proves contraction of the full nonreduced coefficient ideal through $g_j=a_j-xa_{j-1}$, using regularity of the last jet coefficient. Thus (13), rather than only the reduced-support ideal in (12), is the strongest completed source condition from vanishing of all lifts. It still leaves coupled quadratic-generator representations of $Q$.

## Remaining closure

The complete conormal formula still needs to force its corrected normal responses to vanish for a genuine descended row kernel. If that step succeeds, the remaining recovery problem is exactly (6), with the source coefficients fixed by (2). The scalar level-conductor result and the coefficient-ideal consequence constrain this module problem, but do not eliminate arbitrary mixtures of its higher Koszul relations.

The positive depth of $R/J_0$ does not transfer directly to $\mathscr H_n$. If $\mathcal B_1=\operatorname{im}\delta_2$, the module (5) contains the finite-length submodule $\mathcal B_1/J^{n-1}\mathcal B_1$. Consequently closure requires control of its annihilation exponent or socle degree on the descended degree-$(n+2)$ component, as well as the remaining ordinary Koszul homology. Mere absence of maximal-ideal torsion in $R/J_0$ is insufficient.

Neither a blanket nondegenerate-catalecticant assumption nor replacement of $A_{n-1}$ by all of $R_{2n-2}$ is justified. The full symmetric intersection, the projected-power determinant, and RC remain unresolved.
