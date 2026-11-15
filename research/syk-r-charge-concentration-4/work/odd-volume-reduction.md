# Exact volume reduction for every odd interaction degree

Date: 2026-11-15. Status: the chart reduction, chain isomorphism, and rank identity below have complete algebraic derivations, pending independent review. They extend the [cubic volume contraction](cubic-volume-contraction.md) to every odd interaction degree. The remaining correlated rank problem is equivalent to the original cohomology problem; no new RC range is claimed.

The [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) govern the scope. All coefficient components are retained, including incoming boundaries. The construction uses no finite parameter enumeration.

## The full coefficient chart

Fix odd $q\ge3$, $N\ge q$, and a decomposition $V=L\oplus W$ with $\dim L=q$ and $n:=\dim W=N-q$. Choose an ordered volume $\nu$ on $L$ and place $L$ factors before $W$ factors. Write

$$
C=f\nu+\delta,\qquad
\delta=\sum_{r=0}^{q-1}C_r,\qquad
C_r\in\Lambda^rL\otimes\Lambda^{q-r}W,
\qquad f\ne0.
\tag{1}
$$

This is a nonempty dense open chart in the full coefficient space. There is no condition on the independent $C_r$. Put $E=\Lambda W$, $c=C_0$, and

$$
\mathcal M^p=\bigoplus_{r=1}^{q-1}\Lambda^rL\otimes E^{p-r}.
\tag{2}
$$

Identify a full degree-$p$ exterior form with a triple $(a,m,b)\in E^p\oplus\mathcal M^p\oplus E^{p-q}$, representing $a+m+\nu b$. Actual multiplication by $C$ has the block form

$$
d_C=
\begin{pmatrix}
c&0&0\\
v&D_0&0\\
f&w&-c
\end{pmatrix}.
\tag{3}
$$

Here $v(a)$ is the internal-$L$-degree part of $\delta a$, $D_0m$ is the internal part of $\delta m$, and $wm$ is the coefficient of $\nu$ in $\delta m$. Thus $v$ raises total degree by $q$, $D_0$ raises it by $q$, and $w:\mathcal M^p\to E^p$ preserves total degree after removing $\nu$. These definitions specify every exterior sign. The last diagonal entry is $-c$ because $q$ and the body degree of $c$ are odd.

Since $C$ has odd degree, (3) squares to zero for all the independent coefficients in (1). Its blocks give the exact identities

$$
c^2=D_0^2=wv=0,\qquad D_0v=-vc,\qquad wD_0=cw.
\tag{4}
$$

In particular, the rank-one-over-$E$ correction below uses a row and column arising from the same exterior coefficient. They are not free matrix parameters.

## An explicit chain isomorphism

Define the reduced differential

$$
\boxed{D=D_0-f^{-1}vw:\mathcal M^p\longrightarrow\mathcal M^{p+q}.}
\tag{5}
$$

Equation (4) gives $D^2=0$. More strongly, the following invertible homogeneous change of coordinates puts the entire original complex into a direct sum:

$$
\Phi(a,m,b)=
\left(a+f^{-1}wm-f^{-1}cb,\quad m-f^{-1}vb,\quad b\right)
=:(u,n,b).
\tag{6}
$$

Its inverse is

$$
m=n+f^{-1}vb,\qquad
a=u-f^{-1}wn+f^{-1}cb,
\tag{7}
$$

where $wv=0$ has been used. Every summand in (6) and (7) has the displayed physical degree. Direct substitution using (4) gives

$$
\boxed{\Phi d_C\Phi^{-1}(u,n,b)=(0,Dn,fu).}
\tag{8}
$$

For example, the first transformed coordinate of $d_C(a,m,b)$ is

$$
ca+f^{-1}w(va+D_0m)-f^{-1}c(fa+wm-cb)=0.
$$

The third coordinate is $fa+wm-cb=fu$, and the middle coordinate is $D(m-f^{-1}vb)$. Thus (8) is an actual graded chain isomorphism, not only a formal perturbation assertion. It splits off the contractible pair $E\xrightarrow{f}\nu E$ and retains precisely $(\mathcal M,D)$.

For direct use on cycles and boundaries, the inclusion, projection, and homotopy are

$$
I(m)=(-f^{-1}wm,m,0),\qquad
P(a,m,b)=m-f^{-1}vb,\qquad
h(a,m,b)=(f^{-1}b,0,0).
\tag{9}
$$

They satisfy

$$
d_CI=ID,\qquad Pd_C=DP,\qquad PI=1,
\qquad 1-IP=d_Ch+hd_C.
\tag{10}
$$

Consequently, for every physical degree,

$$
\boxed{H_C^p\simeq\ker D^p/\operatorname{im}D^{p-q}.}
\tag{11}
$$

The quotient includes all incoming reduced boundaries. No hypothesis about body cohomology, concentration, or a chosen primitive is involved.

## Exact rank and degeneracy locus

Let $r_p(C)$ be the rank of the original exterior multiplication block and $\rho_p(C)$ the rank of (5). Equation (8) proves

$$
\boxed{r_p(C)=\binom np+\rho_p(C).}
\tag{12}
$$

Out-of-range binomial coefficients and spaces are zero. In particular,

$$
\dim\mathcal M^p=\binom Np-\binom np-\binom n{p-q},
\qquad
h_C^p=\dim\mathcal M^p-\rho_p(C)-\rho_{p-q}(C).
\tag{13}
$$

The exactness condition in any specified degree is therefore the precise rank-sum condition

$$
\rho_p(C)+\rho_{p-q}(C)=\dim\mathcal M^p.
\tag{14}
$$

This equivalence works simultaneously in every degree on the same full coefficient chart. Establishing (14) on a nonempty chart open in all required off-center degrees would give the corresponding full-coefficient open. It does not establish that this rank sum is attained.

There is also a scheme-theoretic matrix statement. Over the coefficient ring localized at $f$, (8) gives degreewise invertible row and column operations reducing $d_C^p$ to its $fI_{\binom np}$ block, its $D^p$ block, and zero blocks. Thus, for $s\ge1$,

$$
I_{\binom np+s}(d_C^p)=I_s(D^p)
\quad\text{after localizing at }f,
\tag{15}
$$

where $I_k$ denotes the ideal of $k$-minors. Minors of the block diagonal matrix are products of unit powers of $f$ and minors of $D^p$; larger minors of $D^p$ belong to its smaller-minor ideal by Laplace expansion. Taking all $\binom np$ pivot rows and columns gives the reverse inclusion. This proves (15), including its actual coefficient correlations.

The [original-support matching theorem](morse-route.md) bounds every unchanged-support acyclic matching by exactly $\binom np$ pairs starting in degree $p$, and one fixed-volume matching attains this bound. Formula (12) therefore isolates all rank beyond that sharp matching capacity in the explicit operator (5). Its linear and quadratic terms are the actual differential on the remaining critical space. No original-support matching argument can remove the need to analyze those terms.

## Optional shear and the decomposable locus

The highest mixed component can be removed without restricting genericity. Choose $x_1,\ldots,x_q$ with $\nu=x_1\cdots x_q$, and define

$$
y_i=(-1)^{i-1}x_1\cdots\widehat{x_i}\cdots x_q,
\qquad C_{q-1}=\sum_i y_iD_i,\qquad D_i\in W.
$$

For odd $q$, both $x_i y_i$ and $y_i x_i$ equal $\nu$. The shear

$$
x_i'=x_i+f^{-1}D_i
\tag{16}
$$

therefore absorbs $C_{q-1}$ into $f\nu'$. Terms of $L$-degree at most $q-2$ cannot produce a term of higher $L$-degree under this substitution. In the new coordinates,

$$
C=f\nu'+\sum_{r=0}^{q-2}\widehat C_r.
\tag{17}
$$

For fixed $f,D_1,\ldots,D_q$, the change from $(C_0,\ldots,C_{q-2})$ to $(\widehat C_0,\ldots,\widehat C_{q-2})$ is triangular affine with identity diagonal, ordered by decreasing $L$-degree. Hence the remaining normalized coefficient components are still independent full coefficients. Equations (3)–(15) apply with $\widehat C_{q-1}=0$; the shear is not needed for their validity.

On this chart, a decomposable coefficient is exactly $f\nu'$ after the shear: its factor space projects isomorphically to $L$, and the graph is uniquely determined by the highest mixed component. Thus all normalized $\widehat C_r$ vanish precisely on the decomposable locus. The reduced differential is linear plus quadratic in these transverse coefficients. Its first term is the actual action on the decomposable seed cohomology $\mathcal M$, while its second term retains the unique volume cancellation. This explains why keeping only the first action is a stronger sufficient rank problem rather than an equivalent one.

For $q=3$, (17) is $C=c+\sum_i x_i'B_i+f\nu'$. In the bases $(x_i')$ and $(y_i')$, the maps are

$$
D_0=\begin{pmatrix}-cI_3&0\\K(B)&cI_3\end{pmatrix},
\qquad v=\binom{B}{0},\qquad w=(0\ \ B^{\mathsf T}),
$$

so (5) recovers the full cubic six-copy complex, including its $-f^{-1}BB^{\mathsf T}$ correction.

## Remaining uniform obligation

This reduction applies for every admissible $(N,q)$ and to the full complex coefficient chart. Its proof supplies exact chain maps, rank identities, and determinantal ideals. The unresolved requirement is the all-degree rank sum (14) in the RC range, or another mechanism controlling the same actual reduced cohomology. Replacing $v,w,D_0$ by independent matrices, deleting the quadratic correction, or discarding incoming reduced boundaries changes that problem.
