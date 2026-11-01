# The rank-three exterior-shadow gap

Date: 2026-11-01. Status: the higher-shadow bound and its eta-incidence consequence below have complete derivations, pending independent review. They improve the necessary eta rank for every remaining coefficient span after the [raw rank-two exclusion](positive-label-rank-two.md). They do not prove the missing dimension bound on the actual coefficient-span image.

The unit [entry](../ENTRY.md) was read in full. The accepted [first-shadow theorem](../../syk-r-charge-concentration-3/work/shadow-space-equality.md), [contraction criterion](../../syk-r-charge-concentration-3/work/shadow-pencil-equality.md), [fourth-shadow theorem](../../syk-r-charge-concentration-3/work/eta-fourth-shadow.md), and [actual eta incidence](../../syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md) are inputs, without another review. The argument is uniform in the exterior degree and uses no finite physical-parameter calculation.

## A sharp non-beta gap for a three-space

Let $V$ be a complex vector space, let $e\ge2$, and let

$$
L\subset\Lambda^eV,\qquad \dim L=3.
$$

Call $L$ beta when it is contained in $\Lambda^eH$ for some $(e+1)$-plane $H$. Put

$$
r_j(L)=\dim\partial^jL,
\qquad
M_j(e,3)=\binom ej+\binom{e-1}j+\binom{e-2}j.
\tag{1}
$$

For $j=0$ the expression is three, and for $j=e$ it is one. These agree with $r_0(L)$ and $r_e(L)$.

**Theorem.** If $L$ is not beta, then

$$
\boxed{
r_j(L)\ge M_j(e,3)+\binom{e-2}{j-1}
\qquad(1\le j<e).
}
\tag{2}
$$

The bound is sharp for every stated $(e,j)$, including simultaneously in all $j$. It does not assert a classification of every equality case.

### The all-decomposable case

Suppose every nonzero member of $L$ is decomposable. The accepted alpha/beta classification makes a non-beta three-space alpha:

$$
L=\gamma\wedge U,
\qquad
0\ne\gamma\in\Lambda^{e-1}B,
\quad \dim B=e-1,\quad \dim U=3,
\quad B\cap U=0.
$$

Its exact shadow is

$$
r_j(L)=3\binom{e-1}j+\binom{e-1}{j-1}.
\tag{3}
$$

Subtracting (1) and using Pascal's identity gives

$$
r_j(L)-M_j(e,3)
=\binom{e-1}j-\binom{e-2}j
=\binom{e-2}{j-1}.
\tag{4}
$$

This proves the theorem in this case and proves sharpness. These explicit minimizers contain decomposable forms and are excluded later by eta; their existence is not evidence that a minimizer occurs in the surviving actual incidence.

### The nondecomposable case

In exterior degree $e=2$, the first shadow is the collective vector support. A non-beta three-space has support dimension at least four, while $M_1(2,3)=3$. Thus (2) holds in its only required degree, $j=1$.

Induct on $e\ge3$. Suppose $L$ contains a fixed nondecomposable form $\omega$. Generic contraction is injective on $L$, since $\dim L=3\le e$. Moreover the accepted first-contraction criterion says that a form of degree at least three whose every first contraction is zero or decomposable is itself decomposable. Since the decomposable cone is closed, a generic contraction of the fixed $\omega$ is nondecomposable. Consequently, for a generic covector $v$,

$$
A=\iota_vL\subset\Lambda^{e-1}\ker v
$$

has dimension three and contains a nondecomposable member. In particular, $A$ is not beta. This argument does not claim that every member of $A$ remains nondecomposable; retaining one such member is sufficient for the induction.

On the full $j$th shadow, contraction by $v$ has image $\partial^jA$ and kernel containing $\partial^{j-1}A$. Hence the actual rank-nullity inequality is

$$
r_j(L)\ge r_j(A)+r_{j-1}(A).
\tag{5}
$$

Use the induction hypothesis, with the exact endpoint values $r_0(A)=3$ and $r_{e-1}(A)=1$. Binomial coefficients outside their natural range are zero. Pascal's identity gives

$$
\begin{aligned}
M_j(e-1,3)+M_{j-1}(e-1,3)&=M_j(e,3),\\
\binom{e-3}{j-1}+\binom{e-3}{j-2}
&=\binom{e-2}{j-1}.
\end{aligned}
$$

Substituting these in (5) proves (2), including $j=1$ and $j=e-1$. Together with the separately treated all-decomposable alpha case, this completes the induction.

## The actual spectator rank

Keep the physical notation

$$
q\ge9\text{ odd},\qquad
W=Z\oplus\mathbb Cz,\qquad
\dim Z=2q+2,\qquad b=q-1.
$$

For a coefficient three-space $S\subset\Lambda^bZ$, let

$$
L\subset\Lambda^eZ^*,\qquad e=q+3,
$$

be its Hodge image, up to the fixed determinant factor. The full eta-evaluation rank, with the spectator retained, is exactly

$$
R(S)=\dim(S\wedge\Lambda^4Z)+\dim(S\wedge\Lambda^3Z)
=r_4(L)+r_3(L).
\tag{6}
$$

On the accepted generic eta open, no nonzero eta-closed coefficient is decomposable. Therefore if $\eta S=0$, the entire three-space $L$ contains no decomposable member and in particular is not beta. Apply (2) for $j=3,4$:

$$
\begin{aligned}
R(S)
&\ge M_4(e,3)+M_3(e,3)
+\binom{e-2}3+\binom{e-2}2\\
&=\binom{q+4}4+\binom{q+3}4+\binom{q+2}4
+\binom{q+2}3.
\end{aligned}
$$

Define

$$
\boxed{
D_q:=B_q(3)+\binom{q+2}3
=\binom{q+4}4+\binom{q+3}4+\binom{q+2}4+\binom{q+2}3.
}
\tag{7}
$$

Here $B_q(t)$ denotes the accepted exact unrestricted spectator minimum. If $\dim S\ge3$, choose any three-dimensional subspace $S_0\subset S$. It is also eta-closed, and its shadow is contained in that of $S$. Thus

$$
\boxed{
\eta S=0,\quad \dim S\ge3
\quad\Longrightarrow\quad R(S)\ge D_q
}
\tag{8}
$$

on the same generic eta open. For a stratum of coefficient rank $t\ge3$, the usable uniform bound is therefore

$$
\boxed{R(S)\ge\max\{B_q(t),D_q\}.}
\tag{9}
$$

The [complete rank-two theorem](positive-label-rank-two.md) supplies $t\ge3$ for every nonzero remaining generic actual raw source. Thus (9) applies to every possible eta-closed source on the intersection of the stated net and eta opens.

## Exact comparison with the old pencil budget

The previous decomposable-pruned pencil bound was

$$
C_q=\binom{q+4}4+\binom{q+3}4+\binom{q+1}3+\binom q3.
$$

The new difference is

$$
\begin{aligned}
D_q-C_q
&=\binom{q+2}4+\binom{q+1}2-\binom q3\\
&=\boxed{\frac{q(q^3-2q^2+23q+2)}{24}>0.}
\end{aligned}
\tag{10}
$$

Positivity holds already for $q\ge2$, since $q^3-2q^2=q^2(q-2)\ge0$ and the remaining terms are positive. This is an exact symbolic comparison, not a parameter check.

Relative to the unrestricted rank-three budget alone, the improvement is the cubic quantity $\binom{q+2}3$. The unrestricted all-rank formula can become stronger again for larger $t$, which is why (9) retains its maximum with $B_q(t)$.

## A further dual-support pruning

There is a separate geometric consequence of the already accepted Grassmann border-rank exclusion. It is useful for interpreting possible equality strata, although it does not by itself raise (7).

For $q\ge9$, the predecessor threshold

$$
s_q=\left\lfloor\frac{\binom{q+4}4}{q^2+2q-2}\right\rfloor
$$

satisfies

$$
s_q\ge\frac{q+5}{2}.
\tag{11}
$$

Indeed, after multiplying the required inequality by $24$, its numerator is

$$
q^4-2q^3-49q^2-46q+144.
$$

Writing $q=9+x$ turns this into

$$
x^4+34x^3+383x^2+1502x+864>0.
$$

If a nonzero $\lambda\in\Lambda^eZ^*$ has essential support at most $e+2=q+5$, extend that support to an $(e+2)$-plane. Local volume duality identifies $\lambda$ with a two-form on that plane. Its alternating normal form is a sum of at most $(q+5)/2$ decomposable two-forms. Dualizing each summand makes $\lambda$, and hence its global Hodge dual $\alpha$, a sum of at most $(q+5)/2$ decomposable exterior forms. Thus their Grassmann border ranks are at most $s_q$.

The accepted generic eta pruning excludes such a nonzero $\alpha$. Consequently every nonzero member of the Hodge image of an eta-closed coefficient span satisfies

$$
\boxed{\dim\operatorname{supp}(\lambda)\ge e+3=q+6.}
\tag{12}
$$

Equivalently, no eta-closed coefficient can have a decomposable common factor of degree $q-3$: such a factor would put its Hodge dual on at most $q+5$ directions. This complements the predecessor's support bound on the original coefficient rather than replacing it.

No reconstruction theorem has been proved that turns equality in (2) for $j=3,4$ into a violation of (12). Therefore neither the removal of the explicit alpha minimizer nor (12) justifies adding one to $D_q$.

## The remaining incidence requirement

Let $\Sigma_{t,r}(\Omega)$ be the actual coefficient-span image stratum of the full raw second-compound kernel, with $\dim S=t$ and $R(S)=r$, as in the predecessor eta-incidence theorem. Uniform decomposable and border-rank pruning can first remove their forbidden span loci. Every remaining nonempty stratum now has $t\ge3$ and $r\ge\max\{B_q(t),D_q\}$.

A sufficient next result is still

$$
\dim\Sigma_{t,r}(\Omega)<r
$$

for every remaining actual stratum over a generic net. This note does not prove that dimension inequality. In particular, the quartic eta budget is not a dimension bound on the raw kernel, and the exterior shadow is not the quadratic body shadow used in the rank-two exclusion.

As a coarse sufficient condition, a complete raw-kernel bound $\dim X_\Omega\le D_q$ would imply the required eta incidence inequality after the stated pruning, because every projective source stratum has dimension at most $D_q-1$. No such complete raw-kernel bound is claimed here. Incoming eta boundaries, primitive repair, and higher compounds remain separate obligations for the original RC problem.
