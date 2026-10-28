# Hyperplane action and BGG support of the actual cohomology

Date: 2026-10-28. Status: the module reduction, support identity, Jordan description, and conditional page bounds below are proved; independent review is pending. These results apply to actual exterior multiplication with its shared coefficients. They do not establish generic RC or a counterexample. No finite parameter enumeration or numerical rank computation is used.

The [entry](../ENTRY.md) was read in full on starting this branch. The exact target remains the [specified RC proposition](../input/39-syk-r-charge-concentration.md).

## Actual hyperplane reduction

Let $q\ge3$ be odd, let $E=\Lambda V$, and let $C\in\Lambda^qV$. Fix $0\ne u\in V$ and a splitting

$$
V=\mathbb Cu\oplus W,\qquad
C=A+u\wedge B,
\qquad
A\in\Lambda^qW,\quad B\in\Lambda^{q-1}W.
\tag{1}
$$

Write $F=\Lambda W$ and distinguish the actual multiplication operators

$$
a=A\wedge(-),\qquad b=B\wedge(-),
\qquad T=H(F,a),\qquad \beta=b|_T.
\tag{2}
$$

The operator $\beta$ has degree $q-1>0$ and is nilpotent. It is the action of the actual even form $B$ on the actual restricted cohomology $T$; no arbitrary endomorphism is substituted for it. Since $q-1$ is even, $a$ and $b$ commute. On $E=F\oplus uF$,

$$
d_C(x+uy)=ax+u(bx-ay).
\tag{3}
$$

**Theorem.** There is a degree-preserving, generally noncanonical isomorphism of $\Lambda(u)$-modules

$$
\boxed{
H_C\simeq\ker\beta\oplus u\operatorname{coker}\beta,
}
\tag{4}
$$

where multiplication by $u$ is the natural map

$$
j:\ker\beta\longrightarrow\operatorname{coker}\beta,
\qquad x\longmapsto[x],
\tag{5}
$$

followed by the displayed $u$. In particular,

$$
H_C^p\simeq
\ker\bigl(\beta:T^p\to T^{p+q-1}\bigr)
\oplus
u\operatorname{coker}\bigl(\beta:T^{p-q}\to T^{p-1}\bigr).
\tag{6}
$$

This strengthens the usual vector-space mapping-cone formula by retaining the action of the distinguished linear form. It does not assert a splitting as a module over $\Lambda W$ or over the full $E$.

### Chain-level proof

Choose a homogeneous contraction of the finite-dimensional $a$-complex onto its cohomology: an inclusion $i:T\to F$, projection $\pi:F\to T$, and homotopy $h$ of degree $-q$ such that

$$
P=i\pi,\qquad
1-P=ah+ha,\qquad aP=Pa=0.
\tag{7}
$$

The degree-$(q-1)$ map $b$ is chain homotopic to its cohomology action:

$$
b-PbP=aK+Ka,
\qquad K=hb+Pbh.
\tag{8}
$$

Indeed,

$$
b-PbP=(1-P)b+Pb(1-P)
=ahb+hba+Pbha,
\tag{9}
$$

using $ab=ba$ and $Pa=0$. The map $K$ has physical degree $-1$ and odd parity.

Extend $a,K$ to $F\oplus uF$ by anticommuting with $u$, and extend $b,P$ by commuting with $u$. Then

$$
G=1+uK,\qquad G^{-1}=1-uK
\tag{10}
$$

is a degree-zero $\Lambda(u)$-linear automorphism. Equation (8) gives

$$
G^{-1}(a+ub)G=a+uPbP.
\tag{11}
$$

The right side splits into the contractible part of $(F,a)$ tensored with $\Lambda(u)$, and the complex

$$
T\oplus uT,\qquad d(x+uy)=u\beta x.
\tag{12}
$$

Its cohomology is exactly (4), with $u$ acting as (5). This proves the theorem.

The same construction works over any field of characteristic zero, including a generic coefficient fraction field. It does not give a homogeneous polynomial splitting over the whole coefficient ring: the contraction (7) may require denominators in the coefficients of $A$.

### Independence of the splitting

For fixed $u$, identify $W$ with $V/\mathbb Cu$. Changing its lift by $w\mapsto w+f(w)u$ changes the representative $B$ to $B-\iota_fA$. But

$$
m_{\iota_fA}=\iota_fa+a\iota_f,
\tag{13}
$$

so this difference acts trivially on $T$. Consequently $\beta$ is intrinsic to $(C,u)$ under the canonical identification of the quotient cohomology. It is also the connecting operation of degree $q-1$ associated with (3).

## Exact linear-form homology

For a graded $E$-module $M$, write

$$
H_u(M)=\ker(u:M\to M)/uM.
\tag{14}
$$

This vanishes exactly when the restriction of $M$ to $\Lambda(u)$ is free. Equations (4)--(5) give a graded vector-space isomorphism

$$
\boxed{
H_u(H_C)\simeq
(\ker\beta\cap\operatorname{im}\beta)
\oplus
u\bigl(T/(\ker\beta+\operatorname{im}\beta)\bigr).
}
\tag{15}
$$

Because $\beta$ is nilpotent, both summands vanish if and only if $\beta=0$. For a nonzero nilpotent operator, the last vector of any Jordan string of length at least two lies in $\ker\beta\cap\operatorname{im}\beta$. Thus

$$
\boxed{
H_C\text{ is free over }\Lambda(u)
\quad\Longleftrightarrow\quad
\beta=0.
}
\tag{16}
$$

The total dimension is

$$
\dim H_u(H_C)
=2\bigl(\operatorname{rank}\beta-\operatorname{rank}\beta^2\bigr),
\tag{17}
$$

and

$$
\dim H_C=2\bigl(\dim T-\operatorname{rank}\beta\bigr),
\qquad
\operatorname{rank}(u|_{H_C})
=\dim T-2\operatorname{rank}\beta+\operatorname{rank}\beta^2.
\tag{18}
$$

These are symbolic identities for the full operators, not rank certificates at selected parameters.

## Support identity

Define the affine rank variety by

$$
\mathcal R(M)=\{0\}\cup
\{u\in V\setminus\{0\}:H_u(M)\ne0\}.
\tag{19}
$$

Put $I=(C)$, $Z=\operatorname{Ann}_E(C)$, and $Q=E/(C)$. In the normal form (11), the image of the contractible summand is a free $\Lambda(u)$-module, while the image of (12) is $u\operatorname{im}\beta$, annihilated by $u$. Hence

$$
H_u(I)\simeq u\operatorname{im}\beta,
\qquad
H_u(Q)\simeq\operatorname{im}\beta
\tag{20}
$$

as graded vector spaces. Combining (16) and (20) proves the following uniform theorem:

$$
\boxed{
\mathcal R(H_C)=\mathcal R((C))=\mathcal R(E/(C)).
}
\tag{21}
$$

This holds for every $C$, not merely generic coefficients. It is a set-theoretic identity; it does not identify multiplicities, resonance schemes, or the full derived BGG objects. The hypothesis $q>1$ is essential to the nilpotence argument in (16).

## BGG form of the identity

Let $S=\operatorname{Sym}(V^*)$ and use the positive physical grading. The sheafified linear BGG complex is

$$
\mathcal L(M)^p=M^p\otimes\mathcal O_{\mathbb P(V)}(p),
\qquad
\delta(m)=\sum_i(e_i m)\otimes x_i.
\tag{22}
$$

This is the usual explicit BGG functor with the exterior grading reversed from the convention in [Eisenbud–Fløystad–Schreyer, Section 2](https://arxiv.org/pdf/math/0104203v2#page=7). The argument below uses its displayed linear differential and exactness on short exact sequences; no stronger imported correspondence theorem is needed.

The fiber at $[u]$ is the complex $(M,u)$, up to one-dimensional twist factors. For a bounded complex of vector bundles, the union of its cohomology supports equals the locus of nonacyclic derived fibers: after localization, a unit entry splits off a contractible pair, and a remaining minimal finite free complex has zero residue-field differential. Therefore the projective support of $\mathcal L(M)$ is $\mathbb P\mathcal R(M)$.

Right multiplication by $C$ is $E$-linear and has the same image and kernel as left multiplication. With $I(q)^p=I^{p+q}$, it gives exact sequences

$$
0\longrightarrow Z\longrightarrow E\longrightarrow I(q)\longrightarrow0,
\qquad
0\longrightarrow I\longrightarrow Z\longrightarrow H_C\longrightarrow0.
\tag{23}
$$

The complex $\mathcal L(E)$ is the Koszul complex of a nonzero linear form at every projective point, hence is acyclic. Since

$$
\mathcal L(I(q))\simeq\mathcal L(I)[q](-q),
\tag{24}
$$

with the standard sign adjustment on the shifted differential, (23) yields

$$
\mathcal L(Z)\simeq\mathcal L(I)[q-1](-q),
\tag{25}
$$

$$
\boxed{
\mathcal L(H_C)\simeq
\operatorname{Cone}\bigl(
\phi_C:\mathcal L(I)\longrightarrow
\mathcal L(I)[q-1](-q)
\bigr).
}
\tag{26}
$$

The map $\phi_C$ is induced by the actual inclusion $I\subset Z$, not an independently chosen map.

At a projective point, let $K$ be the derived fiber of $\mathcal L(I)$. The cone in (26) can vanish only if $K\simeq K[q-1]$, with an irrelevant one-dimensional fiber twist. A nonzero bounded complex of vector spaces cannot be isomorphic to a nonzero cohomological translate: compare its first or last nonzero cohomology. Thus the cone is acyclic exactly when $K$ is. This gives a second proof of (21) directly in BGG language.

For additional degree information, suppose $H_u(I)\ne0$, and let its first and last nonzero physical degrees be $\alpha$ and $\gamma$. The long exact sequence from (26) gives nonzero classes in $H_u(H_C)$ at the two extreme degrees

$$
\alpha-q+1,\qquad\gamma-1.
\tag{27}
$$

Thus its support width is at least

$$
(\gamma-\alpha)+(q-2).
\tag{28}
$$

This is finer than set-theoretic support, but still depends on the graded cohomology of the actual BGG complex of $I$.

## Actual Jordan string and perturbation page

Choose homogeneous Jordan strings for the positive-degree nilpotent map $\beta$:

$$
v_0\longmapsto v_1\longmapsto\cdots\longmapsto v_{\ell-1}\longmapsto0,
\qquad
\deg v_i=d+i(q-1).
\tag{29}
$$

Such a basis is obtained using homogeneous complements of the successive images and kernels. Formula (4) gives the complete restriction of $H_C$ to $\Lambda(u)$:

* A string of length one contributes a free pair $v_0,uv_0$ in degrees $d,d+1$.
* A string of length $\ell\ge2$ contributes two classes annihilated by $u$, represented by $v_{\ell-1}$ and $uv_0$, in degrees

    $$
    d+(\ell-1)(q-1),\qquad d+1.
    \tag{30}
    $$

The difference between the degrees in (30) is $(\ell-1)(q-1)-1$. Every nonfree contribution is therefore separated by at least $q-2$ physical degrees. Its absolute location is not determined by the rank variety.

Consider the actual perturbation $C+tu$. Because the gauge transformation (10) commutes with $u$, it simultaneously converts the perturbed differential to

$$
a+u(PbP+t),
\tag{31}
$$

and hence to $u(\beta+t)$ on the surviving $T\oplus uT$ summand. Over $\mathbb C((t))$ it is acyclic because $\beta+t$ is invertible.

Use the $t$-Bockstein spectral sequence, equivalently the localized perturbation spectral sequence, with one copy of $H_C$ on its first page and first differential multiplication by $u$. This convention discards the filtration-edge copies present in the unlocalized $t$-adic associated-graded complex; it detects the free part over $\mathbb C[[t]]$, which is zero here. Index the pages so that $d_r$ is the coefficient of $t^r$; its physical degree is

$$
\deg d_r=q-r(q-1)=r-(r-1)q.
\tag{32}
$$

For the string (29), take

$$
x(t)=v_{\ell-1}-t v_{\ell-2}+\cdots+(-t)^{\ell-1}v_0.
\tag{33}
$$

Then

$$
u(\beta+t)x(t)=(-1)^{\ell-1}t^\ell uv_0.
\tag{34}
$$

It follows that this pair is killed precisely on page $\ell$. For $\ell=1$, this is the free $u$-pair on the first page. For $\ell\ge2$, the two classes (30) survive to page $\ell$ and are joined by its nonzero differential. This gives a complete description of the page mechanism in terms of actual restricted even multiplication.

## Conditional closed-window consequence

Assume that this particular $C$ has cohomology supported in the closed window

$$
L=\left\lceil\frac{N-q}{2}\right\rceil
\le p\le
U=\left\lfloor\frac{N+q}{2}\right\rfloor.
\tag{35}
$$

The width is $q-1$ for even $N$ and $q$ for odd $N$. Every string of length at least two must satisfy

$$
(\ell-1)(q-1)-1\le U-L.
\tag{36}
$$

Consequently, for every nonzero $u$,

$$
\boxed{
\begin{aligned}
\beta^2&=0&&\text{if }q\ge5\text{ or }N\text{ is even},\\
\beta^3&=0&&\text{if }q=3\text{ and }N\text{ is odd}.
\end{aligned}}
\tag{37}
$$

In the exceptional second line, a length-three string has degree separation three, so its two cohomology classes must occupy the two allowed endpoints. Equivalently, all pairs are killed by the second perturbation page in the first line, and by the third page in the second line.

For any nonzero $H_u(I)$, equations (27) and (35) also force

$$
\operatorname{supp}H_u(I)
\subseteq[L+q-1,U+1].
\tag{38}
$$

The interval in (38) has width one for even $N$ and two for odd $N$.

These are necessary consequences of the stated closed-window hypothesis. At a fixed odd $N$, the displayed RC proposition alone does not constrain its zero-index residue, so it must not be silently substituted for (35). The all-dimension RC assertion does imply (35), as explained in the input.

The nilpotence condition is not a new generic obstruction by itself. If the restricted cohomology $T=H_A$ is already supported in an interval of width $w<2(q-1)$, then $\beta^2=0$ follows just from its degree. In particular, a closed-window hypothesis in dimension $N-1$ implies this inequality for every odd $q\ge3$. The substance still lies in the actual kernels and cokernels and their physical locations.

## Consequence for the research route

The support-only proposal has a precise limitation. Passing from the principal ideal or quotient to $\operatorname{Ann}(C)/(C)$ creates no new set-theoretic rank variety at all. At a given $u$, support records whether the actual $\beta$ is zero; it discards the starting degrees and lengths needed in (29)--(30). Rank support is also unchanged by internal degree shifts of a module, so it cannot alone identify the nearest-center location required by RC.

This does not show that the full BGG object is uninformative. The cone map (26), its cohomology sheaves and twists, or the graded Jordan positions could contain sufficient information. Establishing a uniform constraint on those data remains an additional task, rather than a consequence of the support identity.

The result interfaces directly with [the cohomological column note](cohomological-column.md), which keeps the full exterior-module extension rather than assuming an exterior-linear splitting, and with [the universal Capelli reduction, equation (37)](universal-capelli-threshold.md#the-entire-exponent-m-sector), which requires injectivity of the actual even action on the restricted universal cohomology. The isomorphism (4) is only $\Lambda(u)$-linear, and its fraction-field proof supplies neither that universal polynomial injectivity nor an exterior-linear decomposition. No generic off-center class or generic rank failure has been obtained here.
