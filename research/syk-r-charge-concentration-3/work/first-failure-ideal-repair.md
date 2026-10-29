# Ideal prolongation with every higher principal repair

Date: 2026-10-28. Status: the finite repair criterion, the lower-gap prolongation theorem, and the endpoint obstruction description below are proved by the displayed equations. They apply to the actual full generic first-failure module. They do not annihilate its active action or exclude a first failure.

The [entry](../ENTRY.md) was reread in full. The [ideal prolongation theorem](pfaffian-ideal-prolongation.md), [first-failure support and generator bound](all-dimension-cartan-obstruction.md), and [active first-failure criterion](all-dimension-active-quadratic.md) are inputs. This note replaces literal principal injectivity by actual cohomology vanishing and retains all ensuing repairs. It uses no coefficient-BGG reformulation or finite parameter computation.

## Convention and first-failure input

Work first over a characteristic-zero field $K$. Let $E=\Lambda V$, let $C\in E_q$ with $q\ge3$ odd, and put

$$
H=\ker(-\,C)/\operatorname{im}(-\,C),
\qquad I_a=E_{\ge a},\qquad1\le a\le N.
\tag{1}
$$

As in the input theorem, right multiplication by $C$ is a left E-linear square-zero map. A map of internal shift $s$ satisfies $f(xu)=xf(u)$ without an extra sign. Kernels and images agree with the usual left-multiplication cohomology.

For a first failure, the supplied hypotheses are

$$
N=2p+q+1,\qquad p\ge q+1,\qquad
\operatorname{supp}H\subseteq[p,p+q+1],
\qquad
G(H)\text{ is supported in }p,p+1,p+2.
\tag{2}
$$

The application takes $K$ to be the fraction field of the full actual $q$-form coefficient ring. Thus $C$ retains all its coefficients. The polynomial qualification at the end distinguishes this field statement from a universal coefficient-ring statement.

Let an E-linear map $I_a\to H$ send degree-$a$ generators to physical degree $r$, and set $s=r-a$. The natural map is

$$
\mu:H^s\longrightarrow\operatorname{Hom}_E^s(I_a,H),
\qquad [g]\longmapsto(x\mapsto[xg]).
\tag{3}
$$

Use the proved $a$-linear free resolution

$$
\cdots\xrightarrow{d_3}F_2\xrightarrow{d_2}F_1
\xrightarrow{d_1}F_0\xrightarrow{\epsilon}I_a\to0,
\tag{4}
$$

whose $F_k$ generators have degree $a+k$. We also use the proved relative facts $\operatorname{Ext}^{i>0}_E(I_a,E)=0$ and extension of every map $I_a\to E$ to $E$. They hold over a coefficient ring in the relative sense stated in the input note.

## The complete existence tower

Choose a cycle lift $g_0=f_0:F_0\to E$ of the map $\phi:I_a\to H$. Since $\phi$ kills the relations, choose an actual first primitive

$$
g_0d_1=g_1C.
\tag{5}
$$

The full repair equation is

$$
\boxed{
g_{k-1}d_k=g_kC,
\qquad
g_k:F_k\to E\text{ has shift }s-kq,
\qquad
\deg g_k\text{ on generators}=\rho_k:=r-k(q-1).
}
\tag{6}
$$

If repairs have been chosen through $g_k$, then

$$
(g_kd_{k+1})C=g_{k-1}d_kd_{k+1}=0.
\tag{7}
$$

Its next actual obstruction has values in

$$
\boxed{
[g_kd_{k+1}]\in
\operatorname{Hom}_E^{s-kq}(F_{k+1},H),
\qquad
\deg\text{ of its generator values}=\nu_k:=r+1-k(q-1).
}
\tag{8}
$$

When these values vanish in cohomology, choose $g_{k+1}$ with $g_kd_{k+1}=g_{k+1}C$. This is a genuine principal repair; it is not legitimate to replace that equality by $g_kd_{k+1}=0$ merely because $H^{\nu_k}=0$.

The degrees $\rho_k$ decrease by $q-1$. Hence a repair tower can be continued only finitely far with nonzero maps. If all its obstruction values can be made zero, choose $m$ with $\rho_m<0$; the last primitive has to be $g_m=0$, and $g_{m-1}d_m=0$. This is the termination condition.

There is a finite backward strictification. If $g_jd_{j+1}=0$ with $j\ge1$, Ext vanishing gives a map $h_{j-1}:F_{j-1}\to E$ such that

$$
h_{j-1}d_j=g_j.
$$

Replace

$$
g_{j-1}\longmapsto g_{j-1}-h_{j-1}C.
\tag{9}
$$

Its composite with $d_j$ is now zero. The preceding equation in (6) is unchanged because $C^2=0$. Iterating (9) makes $g_0$ descend to an E-linear cycle-valued map $I_a\to E$, without changing $\phi$ in cohomology.

Extend this map to right multiplication by $g\in E_s$. As in the input proof,

$$
gC\in\operatorname{Ann}_E(I_a)=E_{\ge N-a+1}.
\tag{10}
$$

If $r\le N-q$, then $\deg(gC)=r-a+q\le N-a$, so $gC=0$. Thus $\phi=\mu([g])$.

Conversely, a map already of the form $\mu([g])$ has the strict lift $g_0(x)=\epsilon(x)g$ and all $g_k=0$ for $k\ge1$. Therefore, under $r\le N-q$, existence of a finite complete repair tower, with choices allowed at its nonzero obstruction stages, is equivalent to membership in the image of (3).

## Uniqueness has a different repair index

Suppose $gC=0$ and $\mu([g])=0$. Choose

$$
\epsilon(\,\cdot\,)g=h_0C,
\qquad h_0:F_0\to E\text{ of shift }s-q.
\tag{11}
$$

Its repair equation is

$$
h_{k-1}d_k=h_kC,
\qquad
\deg h_k\text{ on generators}=r-q-k(q-1).
\tag{12}
$$

The successive obstruction degrees, starting with $h_0d_1$, are

$$
\boxed{r-k(q-1)\qquad(k\ge1).}
\tag{13}
$$

If these cohomology values vanish, the same finite termination and backward strictification make $h_0$ descend to $I_a\to E$. Extend it to right multiplication by $h$. Equation (11) gives $I_a(g-hC)=0$. If $r\le N$, then $\deg(g-hC)=r-a\le N-a$, so (10)'s annihilator calculation gives $g=hC$. Thus the class in (3) is unique.

The existence degrees (8) and uniqueness degrees (13) differ by one. Substituting cohomology vanishing for literal injectivity must retain this difference.

## The lower-gap prolongation theorem

**Theorem.** Assume $H^j=0$ for $j<p$. Then (3) is surjective whenever

$$
r\le p+q-3,
\qquad r\le N-q,
\tag{14}
$$

and is injective whenever

$$
r\le p+q-2,
\qquad r\le N.
\tag{15}
$$

**Proof.** The first existence obstruction is in degree $r+2-q$. Under (14) it lies below $p$, and every later degree (8) is smaller. Every repair therefore exists, the tower terminates, and (9)--(10) give surjectivity. The first uniqueness obstruction is in degree $r+1-q$. Under (15) it and all the later degrees (13) lie below $p$, so (11)--(13) prove injectivity. $\square$

In the first-failure range (2), the closure inequalities are automatic for the displayed values of $r$. Consequently

$$
\boxed{
\operatorname{Hom}_E^{r-a}(I_a,H)\simeq H^{r-a}
\qquad(r\le p+q-3),
}
\tag{16}
$$

uniformly in the ideal degree $a$. This theorem uses actual cohomology vanishing even when a primitive degree is at least $q$; it does not assume multiplication by $C$ is injective there.

## Only a few stages can be critical

For an arbitrary generator image degree $r$, the support band (2) makes an existence obstruction possible only when

$$
p\le r+1-k(q-1)\le p+q+1.
$$

Equivalently its index satisfies

$$
\boxed{
\max\!\left(1,\left\lceil\frac{r-p-q}{q-1}\right\rceil\right)
\le k\le
\left\lfloor\frac{r+1-p}{q-1}\right\rfloor.
}
\tag{17}
$$

This interval contains at most two integers for $q\ge5$ and at most three for $q=3$. All other stages are solvable by cohomology vanishing, including any stages before entering the support band. They still contribute actual principal primitives and must be retained before backward strictification. Formula (17) is a uniform index statement, not a list of finite parameter cases.

## The first two endpoint obstructions

There is a canonical first obstruction even when it does not vanish. Put $s=r-a$ and define the three-term obstruction space using the actual resolution:

$$
\mathcal O_a(r)=
\frac{\ker[\operatorname{Hom}_E^{s-q}(F_2,H)
\xrightarrow{\circ d_3}\operatorname{Hom}_E^{s-q}(F_3,H)]}
{\operatorname{im}[\operatorname{Hom}_E^{s-q}(F_1,H)
\xrightarrow{\circ d_2}\operatorname{Hom}_E^{s-q}(F_2,H)]}.
\tag{18}
$$

The actual primitive in (5) defines

$$
\Omega_a(\phi)=[\,[g_1d_2],]\in\mathcal O_a(r).
\tag{19}
$$

It is a cocycle because $d_2d_3=0$. Changing $g_1$ by a cycle changes (19) by the denominator of (18). Changing $f_0$ by a principal boundary changes $g_1$ by a composite with $d_1$, plus a cycle; the composite contributes zero after $d_2$. Thus (19) is independent of all these choices.

If (19) is zero, choose actual cycle lifts on $F_1$ for a cochain representing its denominator, subtract them from $g_1$, and then choose $g_2$ for the resulting principal boundary $g_1d_2$. At either endpoint

$$
r=p+q-2\quad\hbox{or}\quad r=p+q-1,
\tag{20}
$$

every subsequent obstruction degree lies below $p$. Indeed the next one is $r+3-2q\le p-q+2<p$. The full higher repair argument therefore proves

$$
\boxed{\ker\Omega_a=\operatorname{im}\mu\qquad\text{in the range (20)}.}
\tag{21}
$$

No surjectivity onto $\mathcal O_a(r)$ is asserted.

At the lower endpoint $r=p+q-2$, the generator-value degrees on $F_1,F_2,F_3$ in (18) are respectively

$$
p-1,\quad p,\quad p+1.
\tag{22}
$$

The first cochain space is zero. Thus the actual cocycle $[g_1d_2]$ in bottom-degree cohomology is already independent of primitive choices before taking a further quotient.

At the active endpoint $r=p+q-1$, the three degrees are

$$
\boxed{p,\quad p+1,\quad p+2.}
\tag{23}
$$

Here the bottom cochain in the denominator must be retained. Discarding it would incorrectly make the first primitive choice canonical. All later repairs are automatic from the lower gap, but the class (19) need not vanish for an arbitrary E-linear ideal map.

## The socle gives injectivity through the active endpoint

The three-degree generator bound in (2), together with top-wedge duality, gives

$$
\operatorname{Soc}(H)^j=0\qquad(j<p+q-1).
\tag{24}
$$

If $I_a[g]=0$ and $g$ has degree $s=r-a$ with $r\le p+q-1$, then every element of $V^{a-1}[g]$ is a socle class in degree $r-1$ and is zero by (24). Repeating the argument with $V^{a-2}[g]$ down to $[g]$ proves

$$
\boxed{\mu\text{ is injective for every }r\le p+q-1.}
\tag{25}
$$

This extends the repair-based uniqueness bound by one degree, using the actual first-failure generator input. Combining (21) and (25) gives at either endpoint the exact sequence at its first three terms

$$
0\longrightarrow H^{r-a}
\xrightarrow{\mu}\operatorname{Hom}_E^{r-a}(I_a,H)
\xrightarrow{\Omega_a}\mathcal O_a(r).
\tag{26}
$$

The last arrow is not claimed to be onto.

## Test at the generator degree

For $q\ge5$, all three degrees $r=p,p+1,p+2$ satisfy (16). The resulting actual ideal-map spaces are

$$
\begin{array}{c|c}
\text{generator image degree }r&\operatorname{Hom}_E^{r-a}(I_a,H)\\ \hline
p&0\quad(a\ge1)\\
p+1&H^p\quad(a=1),\qquad0\quad(a\ge2)\\
p+2&H^{p+1}\quad(a=1),\quad H^p\quad(a=2),\quad0\quad(a\ge3).
\end{array}
\tag{27}
$$

For $q=3$, only $r=p$ lies in the automatic isomorphism range. The degrees $r=p+1$ and $r=p+2$ are exactly the two endpoints (22) and (23); their obstruction classes cannot be omitted. Equations (18)--(26) remain valid in the cubic case.

Every assertion in (27) concerns a genuine E-linear map from the whole ideal. A polynomial tensor on its generators has not supplied such a map until all exterior relations are verified.

## Test at the active action

Take $a=q-1$, $r=p+q-1$, so $s=p$. The actual bottom action is

$$
\mu:H^p\hookrightarrow
\operatorname{Hom}_E^p(I_{q-1},H),
\qquad [\alpha]\longmapsto(x\mapsto[x\alpha]).
\tag{28}
$$

Its generator image is $E^{q-1}H^p$, the active socle subspace from the input criterion. For these particular maps, choose the strict lift $g_0(x)=\epsilon(x)\alpha$. Then $g_0d_1=0$, so $g_1=0$ and every subsequent repair is zero. In particular

$$
\Omega_{q-1}(\mu([\alpha]))=0
\tag{29}
$$

identically. This is not an active-vanishing theorem: the repair obstruction distinguishes additional ideal maps from multiplier maps, and the active action already consists of multiplier maps. The faithful map (28) is retained, rather than killed, by the repair theorem.

Likewise, (27) controls ideal maps whose generator images lie in the three possible generator degrees; it does not eliminate the late head itself. A new application would have to produce an actual ideal map in a degree where (16) forces zero, or impose a further restriction on the multiplier class. The present repair recursion supplies neither additional input.

## Coefficient scope

The derivation is valid over any commutative coefficient ring for which the required actual cohomology groups vanish, using the relative extension facts of the input theorem. Primitives are chosen on free resolution generators, and every displayed correction stays over that ring.

For the first-failure application, the established lower gap is a generic statement. It therefore justifies the theorem over the full generic coefficient field $K$ and over polynomial extensions of $K$ in additional independent parameters. No universal polynomial vanishing above the previously proved torsion-free range is inferred from generic vanishing. Descending these maps to the original coefficient polynomial ring would require the corresponding universal cohomology-vanishing or torsion control separately.
