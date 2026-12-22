# Polynomial defect created by the actual quotient

Date: 2026-10-28. Status: the dimension statements below have complete derivations; the RC proposition remains unresolved. These results concern the four-coefficient levelness route and do not establish a new complete RC range.

The actual quotient necessarily creates polynomial pencil kernels of degree at most five. This holds uniformly, although the raw primitive two-form pencil has first kernel degree $2s$. On the full projective space, the corresponding dimension obstruction only forces a global kernel at a twist asymptotic to $30s$. Thus neither the raw pencil's large minimal index nor positive rank of the global defect determines the desired degree-one vanishing.

## Dependency

The setup and actual coefficient maps are those of the pinned research-atlas-cache attempt at commit `3849a09`, especially [symplectic-line-pencil.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-line-pencil.md), [symplectic-kernel-bundle.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-kernel-bundle.md), and [RESULT-10.md](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/output/RESULT-10.md).

Put $q=2s+3$, $s\ge2$. Let $W$ be symplectic of dimension $6s+2$, let $D=L^s$, and retain the actual base map and first-layer maps

$$
C:Z\longrightarrow T=(\Lambda W/(D))_{4s},\qquad
F_0,F_1:P\longrightarrow T.
$$

The source spaces are

$$
P=(\Lambda^{2s}W/\mathbb C D)
\oplus(\Lambda^{2s-1}W)^{\oplus2}
\oplus\Lambda^{2s-2}W,
$$

$$
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^{\oplus2}
\oplus\Lambda^{2s-3}W.
$$

Assume $C$ injective, as established on a nonempty actual coefficient open in the inherited base-block theorem. Write $\bar T=T/CZ$ and let $A,B:P\to\bar T$ be the two actual quotient maps. Both use this same base quotient.

## Uniform forced degree

Set

$$
K_s=\binom{6s+2}{2s},\qquad
p_s=\dim P=\binom{6s+4}{2s}-1,
$$

$$
c_s=\dim Z=\binom{6s+4}{2s-1},\qquad
b_s=\dim T=\binom{6s+2}{2s+2}-\binom{6s+2}{2s},
\qquad r_s=b_s-c_s.
$$

For $S=\mathbb C[x,y]$, the degree-$m$ polynomial kernel is

$$
\mathscr N_m=\ker\left[P\otimes S_m
\xrightarrow{xA+yB}\bar T\otimes S_{m+1}\right].
$$

For every actual coefficient tuple with $C$ injective,

$$
\boxed{\dim\mathscr N_m\ge
\max\{(m+1)p_s-(m+2)r_s,0\}.}
\tag{1}
$$

This is the dimension bound on the actual quotient map. No general-matrix replacement or generic-rank assertion enters it.

**Theorem.** For every $s\ge2$, $\mathscr N_5\ne0$. More precisely,

$$
\boxed{\dim\mathscr N_5\ge
\frac{3(2s^3-s^2+38s+30)}{(s+1)(4s+3)(4s+5)}K_s-6
>\frac{K_s}{4}-6>0.}
\tag{2}
$$

To prove this, the consecutive-binomial identities are

$$
\frac{p_s+1}{K_s}=
\frac{(6s+4)(6s+3)}{(4s+4)(4s+3)},\qquad
\frac{c_s}{K_s}=\frac{2s}{4s+5}\frac{p_s+1}{K_s},\qquad
\frac{b_s}{K_s}=\frac{3s}{s+1}.
$$

Substitution gives the first expression in (2). The difference between its rational coefficient and $1/4$ is

$$
\frac{8s^3-60s^2+409s+345}
{4(s+1)(4s+3)(4s+5)}>0,
$$

because the numerator equals

$$
8s\left(s-\frac{15}{4}\right)^2+\frac{593}{2}s+345.
$$

Finally, $2\le2s\le(6s+2)/2$ gives $K_s\ge\binom{6s+2}{2}>24$. This proves (2) uniformly.

The lower bound grows exponentially: its leading asymptotic coefficient is $3/8$ times $K_s$. These are forced polynomial kernels, not necessarily minimal generators; multiplying a lower-degree kernel contributes to $\mathscr N_5$.

## Consequence for the primitive reduction

The inherited actual whole-pencil theorem is injective on

$$
H=P_1\oplus(L\Lambda^{2s-2}W/\mathbb CD),
\qquad X=P_L^{2s}W,
\qquad P=H\oplus X.
$$

It follows that every nonzero polynomial kernel has a nonzero top projection in $X\otimes S$. The stronger inherited core theorem also detects $H\oplus U_\kappa$ for the actual coefficient-dependent raw kernel core $U_\kappa$, so these forced kernels project nontrivially into $(X/U_\kappa)\otimes S$ on that open.

For $s\ge3$, the raw primitive two-form pencil has no polynomial kernel in degrees at most five, because its first kernel degree is $2s$. Equation (2) proves that this raw minimal-index bound cannot remain valid for the actual quotient pencil. The additional base, noncritical, and higher critical action creates a short relation after compensation. This does not mean that the relation has degree one: degrees two through five remain possible, consistently with the desired levelness theorem.

It also does not contradict the inherited theorem detecting every prescribed small top-source subspace. The span of the coefficients of a forced polynomial kernel depends on the actual coefficient tuple. Fixing that span before choosing the remaining coefficients changes the quantifiers.

## Global section dimension

Let $U$ now have dimension $M=6s+4$, put $\mathbb P=\mathbb P(U)$, and write $\mathcal Q$ for its tautological quotient bundle. The inherited actual map is

$$
\sigma:\mathcal X\longrightarrow\mathcal T,\qquad
\mathcal K=\ker\sigma,
$$

$$
\mathcal X=(\Lambda^{2s}\mathcal Q/\mathcal O\overline D)
\oplus(\Lambda^{2s-1}\mathcal Q)^{\oplus2}
\oplus\Lambda^{2s-2}\mathcal Q,
$$

$$
\mathcal T=\operatorname{coker}
\left[\overline D:\Lambda^{2s+1}\mathcal Q
\longrightarrow\Lambda^{4s+1}\mathcal Q\right].
$$

For $m\ge0$, define $L_m=\binom{M+m-1}{m}$. The exterior Euler sequence gives

$$
h^0(\Lambda^r\mathcal Q(m))
=\binom{M+m}{r}\binom{M+m-r-1}{m}
=L_m\binom{M-1}{r}\frac{M+m}{M+m-r}.
\tag{3}
$$

One direct derivation uses

$$
0\longrightarrow\Lambda^{r-1}\mathcal Q(m-1)
\longrightarrow\Lambda^rU\otimes\mathcal O(m)
\longrightarrow\Lambda^r\mathcal Q(m)\longrightarrow0
$$

and its exterior Euler resolution. The relevant negative twists are strictly above the top-cohomology threshold, and the binomial recurrence gives (3). The same resolution gives the $H^1$ vanishing needed to take global sections in the two presentations above; here $r\le4s+1<M-1$.

Define

$$
a_s=\frac{6s+3}{4s+3},\qquad
u_s=\frac{(6s+3)2s}{(4s+4)(4s+3)},\qquad
v_s=\frac{(6s+3)2s(2s-1)}{(4s+5)(4s+4)(4s+3)}.
$$

Then the exact dimension difference is

$$
\boxed{
\frac{h^0(\mathcal X(m))-h^0(\mathcal T(m))}{L_m}
=K_s f_s(m)-1,}
\tag{4}
$$

where

$$
f_s(m)=(6s+4+m)
\left[
\frac{a_s}{4s+4+m}
+\frac{2u_s}{4s+5+m}
+\frac{v_s}{4s+6+m}
-\frac{(6s+3)/(s+1)}{2s+3+m}
+\frac3{4s+3+m}
\right].
\tag{5}
$$

The final $-1$ in (4) retains the removed $\mathcal O\overline D$ summand. Since global sections are left exact,

$$
h^0(\mathcal K(m))\ge
\max\{L_m(K_s f_s(m)-1),0\}
\tag{6}
$$

for every actual coefficient tuple. No surjectivity, local freeness, or stability of $\mathcal K$ is assumed.

## Distinct local and global threshold

For any fixed real $\lambda\ge0$ and $m_s=\lfloor\lambda s\rfloor$, equations (4)--(5) imply

$$
\boxed{
\lim_{s\to\infty}
\frac{h^0(\mathcal X(m_s))-h^0(\mathcal T(m_s))}
{K_sL_{m_s}}
=\frac{3(\lambda+6)(\lambda-30)}{8(\lambda+4)(\lambda+2)}.}
\tag{7}
$$

Indeed $a_s\to3/2$, $u_s\to3/4$, $v_s\to3/8$, and $(6s+3)/(s+1)\to6$; inserting these limits in (5) gives (7). Also $1/K_s\to0$.

For every fixed $\lambda>30$, (6) therefore forces a nonzero global kernel at twist $\lfloor\lambda s\rfloor$ for sufficiently large $s$. For $0\le\lambda<30$, the section-space dimensions allow injectivity at that twist. The latter assertion is only a dimension statement and proves no actual injectivity. In particular, positive rank of $\mathcal K$ supplies no fixed-twist dimension obstruction as $s$ grows.

The local bound (2) and global threshold (7) explain a structural distinction in the inherited reduction: restricting to a symplectic line necessarily produces short polynomial relations, whereas extending a line relation to a global section is constrained by many additional coefficient equations. Neither relation changes the exact remaining requirement

$$
H^0(\mathbb P(U),\mathcal K(1))=0,
$$

or its sufficient actual degree-one line-pencil test. The generic codimension-one rank and semistability hypotheses of the alternative slope criterion remain unproved.

## Proof boundary

This note uses exact dimension identities and symbolic simplification in the free parameter $s$. It constructs no finite exterior instance and supplies no numerical rank certificate. Its new conclusions are the uniform forced degree-five defect after the actual quotient, its exponential multiplicity bound, and the exact global section-dimension expression with asymptotic forcing threshold $30s$.

The actual degree-one kernel, four-coefficient levelness, the primitive residual detection problem, and universal RC remain open. An effective continuation should control degree one directly while retaining the shared base, or use global compatibility that is absent from a single restricted pencil.
