# A primary pair from a small endpoint

Date: 2026-10-07. Author: Lacia, `/root/primary_deformation`. Status: complete analytic source awaiting a fresh whole-source review. This source is separate from accepted result 54 and does not modify its proof or scope. The deferred [handoff](two-primary-resumption-handoff.md) was checked against the original source, rather than used as a premise. The Markdown style skill is applied. No physical rank computation, coefficient trial, accepted certificate replay, aggregate edit, or commit was performed.

The cubic-thirteen endpoint premise in the handoff is correct. It gives a good cubic on twelve variables with an actual quadratic primary of corank one and a second actual quadratic primary moving that radical. Consequently the joint primary map is injective, without an odd coefficient or a secondary repair. The argument has a weighted analogue conditional on a small one-extension endpoint. Those endpoint and strong-base hypotheses are not consequences of RC, and the strong-base hypothesis can fail a necessary parity test. No new concentration dimension or uniform induction is established.

## Primary-source endpoint

The complete statement and proof of [Lundqvist–Nicklasson, Proposition 4.5, arXiv:1803.03563v1](https://arxiv.org/html/1803.03563v1#S4), together with Corollary 3.2 and its proof, were read directly. Proposition 4.5 identifies the corrected lower bound with the generic quotient Hilbert series for cubics on at most seventeen variables, except nine. Its proof cites calculations in Macaulay2; that published finite theorem is imported here, and its calculation is not replayed.

Here is the conversion required in the present application. Write $E=\Lambda\mathbb C^{13}$ and let $F\in E^3$ be in the source's generic open. In the notation of its Corollary 3.2,

$$
b_5=\binom{13}{5}-\binom{13}{2}=1209,
\qquad
b_8=\binom{13}{8}-\binom{13}{5}+\binom{13}{2}=78.
\tag{1}
$$

Since $(13-3)/2=5$ and $b_5$ are both odd, the correction is one in quotient degree eight. Thus

$$
\dim(E/(F))_5=1209,
\qquad \dim(E/(F))_8=79.
\tag{2}
$$

Consequently the actual incoming and outgoing multiplication ranks are

$$
\operatorname{rank}(F:E^2\to E^5)=1287-1209=78,
\qquad
\operatorname{rank}(F:E^5\to E^8)=1287-79=1208.
\tag{3}
$$

Since $F^2=0$, incoming images are contained in outgoing kernels. Therefore

$$
\boxed{\ h_F^5=1287-78-1208=1.\ }
\tag{4}
$$

In particular, a nonempty open in the full space $\Lambda^3\mathbb C^{13}$ has this property. The value one is an endpoint statement with the incoming rank subtracted; it is not inferred from the all-dimensional cubic RC theorem, which leaves this zero-index endpoint unrestricted.

## Deformation of a strong odd base

The following elementary cone calculation will be used both for cubics and for weighted blocks. Work over $\mathbb C$. Put

$$
\mathcal B=R_r\otimes\Lambda V,
\qquad R_r=\mathbb C[t]/(t^r),\quad |t|=2,
\qquad \dim V=s-1,
$$

and assume its Frobenius top degree is

$$
(s-1)+2r-2=2\ell+q-2.
\tag{5}
$$

Here $q\ge3$ is odd. Suppose an actual $D\in\mathcal B^q$ is strong in the sense

$$
\operatorname{supp}H_D\subseteq[\ell,\ell+q-2].
\tag{6}
$$

Adjoin $z$ of degree one. For any actual $A\in\mathcal B^{q-1}$, let

$$
\mathcal A=\mathcal B\otimes\Lambda(z),
\qquad \delta=D+zA.
\tag{7}
$$

The cone sequence, with all incoming terms retained, is

$$
H_D^{p-q}\xrightarrow{A}H_D^{p-1}
\xrightarrow{z}H_\delta^p
\xrightarrow{\pi}H_D^p
\xrightarrow{A}H_D^{p+q-1}.
\tag{8}
$$

Every displayed induced $A$ map vanishes, because its degree $q-1$ exceeds the width $q-2$ of (6). Hence $H_\delta$ is supported in $[\ell,\ell+q-1]$, and there are canonical endpoint identifications

$$
\boxed{\ H_\delta^\ell\xrightarrow[\pi]{\sim}H_D^\ell,
\qquad zH_D^{\ell+q-2}\xrightarrow{\sim}H_\delta^{\ell+q-1}.\ }
\tag{9}
$$

For every actual $E\in\mathcal B^{q-2}$ the primary coefficient $C=zE$ has the allowed degree $q-1$. Under (9), its action is exactly

$$
\mu_{zE}:H_\delta^\ell\longrightarrow H_\delta^{\ell+q-1},
\qquad a\longmapsto z(Ea).
\tag{10}
$$

Indeed, a lift of $[a]\in H_D^\ell$ is represented by $a+zb$ with $Da=0$ and $Db=Aa$; multiplication by $zE$ kills the $zb$ term. The target injection in (9) removes any possible ambiguity from boundaries. This proves (10) for every $A$, without assuming a spectator or selecting arbitrary matrices on cohomology.

Adjoin a further variable $x$ and choose an actual $B\in\mathcal A^{q-1}$. For $\Gamma=\delta+xB$, the same cone in degree $\ell$ gives

$$
0\longrightarrow
\operatorname{coker}\bigl(B:H_\delta^{\ell-q}\to H_\delta^{\ell-1}\bigr)
\longrightarrow H_\Gamma^\ell
\longrightarrow
\ker\bigl(B:H_\delta^\ell\to H_\delta^{\ell+q-1}\bigr)
\longrightarrow0.
$$

Both groups in the cokernel term vanish by the lower gap. Consequently

$$
\boxed{\ H_\Gamma^\ell\simeq\ker\mu_B.\ }
\tag{11}
$$

This is the endpoint-to-primary conversion used below.

## Actual cubic pair

Take $r=1$, $q=3$, $\ell=5$, and $\dim V=11$. The existence of a nonempty strong-eleven open is an accepted input. Its forms satisfy

$$
H_D=H_D^5\oplus H_D^6,
\qquad \dim H_D^5=\dim H_D^6=243.
\tag{12}
$$

On $Y=V\oplus\mathbb Cz\oplus\mathbb Cx$, the restriction map $\Lambda^3Y\to\Lambda^3V$ is surjective. The pullback of the strong-eleven open is therefore a nonempty open. It intersects the full cubic-thirteen open from (4), because $\Lambda^3Y$ is irreducible.

Choose $\Gamma$ in that intersection and write uniquely

$$
\Gamma=D+zA+xB=\delta+xB,
\qquad A\in\Lambda^2V,\quad B\in\Lambda^2(V\oplus\mathbb Cz).
\tag{13}
$$

By (9), $\delta$ is good on twelve variables, with bottom and top dimensions $243$. By (4) and (11),

$$
K_B=\ker\bigl(\mu_B:H_\delta^5\to H_\delta^7\bigr)
\quad\text{has dimension one}.
\tag{14}
$$

Take a nonzero class $a$ spanning this line and regard it in $H_D^5$ by (9). The accepted multivector restriction theorem gives

$$
\bigcap_{v\in V}\ker(\mu_v:H_D^5\to H_D^6)=0.
\tag{15}
$$

For clarity, its exact restriction identity identifies the left-hand side with $\det(V)\otimes H_{D\bmod V}^{5-11}=0$. There is no negative-degree cohomology. Thus some $v\in V$ satisfies $va\ne0$. In fact the accepted class-evaluation bound gives $\operatorname{rank}(V\to H_D^6,v\mapsto va)\ge6$, so such $v$ form a nonempty open.

Set $C=zv$. Formula (10) implies $Ca\ne0$, and hence

$$
\boxed{\ \ker\mu_B\cap\ker\mu_C=0
\quad\text{on }H_\delta^5.\ }
\tag{16}
$$

This proves an actual jointly injective primary pair. Its coefficients are not independently prescribed matrices. The two actions are independent modulo the global primary-action kernel: a dependence would make $C$ a scalar multiple of $B$ as a map, contradicting its nonzero action on $K_B$.

One primary cannot do better here. The Frobenius pairing identifies every quadratic primary with the alternating form

$$
([a],[b])\longmapsto\operatorname{top}_{12}(aBb)
\quad\text{on }H_\delta^5.
\tag{17}
$$

The sign is $(-1)^{5\cdot5}=-1$, and the dimension is $243$, so its kernel is always nonzero. The constructed first primary has the minimum possible kernel dimension one.

On the good twelve-variable locus the cohomology dimensions are constant and the primary maps are algebraic bundle maps. Therefore joint injectivity is open in the full product of the good-old locus and $(\Lambda^2\mathbb C^{12})^2$. The witness (16) shows that this open is nonempty and dense. This is a full-coefficient statement, not a genericity claim inside the special spectator family alone.

The accepted exact two-variable criterion now implies that

$$
\delta+xB+yC+xyE
\tag{18}
$$

has support $[6,8]$ for every actual $E\in\Lambda^1\mathbb C^{12}$: its joint primary kernel is already zero, so the secondary and odd terms have no domain left to repair. In particular $E=0$ works. Dimension fourteen was already accepted, and (18) adds no RC range.

## Weighted sufficient theorem

Assume (5) and that the strong open (6) is nonempty in the full space $\mathcal B^q$. Put

$$
e=s-\ell-q+2=\ell-2r+3.
\tag{19}
$$

Suppose $e>0$ and a nonempty open in the full space

$$
\bigl(R_r\otimes\Lambda(V\oplus\mathbb Cz\oplus\mathbb Cx)\bigr)^q
$$

has

$$
h_\Gamma^\ell\le e.
\tag{20}
$$

Then there exist a good even block $\delta$ on $V\oplus\mathbb Cz$ and two actual degree-$(q-1)$ coefficients $B,C$ whose joint primary map on $H_\delta^\ell$ is injective. One can take $C=zE$ with $E\in\mathcal B^{q-2}$.

To prove this, the coefficient restriction onto $\mathcal B^q$ is surjective. Intersect (20) with the pullback of the nonempty strong open and use (7)--(11). We obtain a good $\delta$ and a primary $B$ with

$$
K=\ker\mu_B,\qquad \dim K=h_\Gamma^\ell\le e.
\tag{21}
$$

Apply the accepted coefficient-evaluation bound to $D$ on its $s-1$ exterior variables. For every nonzero $a\in H_D^\ell$,

$$
\operatorname{rank}\bigl(\mathcal B^{q-2}\to H_D^{\ell+q-2},
\ E\mapsto Ea\bigr)
\ge (s-1)-\ell-q+3=e.
\tag{22}
$$

Identify $K$ with its image in $H_D^\ell$. The bad incidence

$$
\{([a],E)\in\mathbb P(K)\times\mathcal B^{q-2}:Ea=0\}
$$

has dimension at most $\dim K-1+\dim\mathcal B^{q-2}-e$, strictly below the coefficient dimension. Its coefficient image is closed because $\mathbb P(K)$ is projective. A nonempty open of actual $E$ is therefore injective on $K$. Formula (10) proves the assertion. If $K=0$, no incidence argument is needed.

For the standard block parameters $q=2h+3$, $s=2k$, and $\ell=k-h+r-2$, the threshold is

$$
e=k-h-r+1.
\tag{23}
$$

If this sufficient input can be witnessed for every required $r$, the finitely many resulting nonempty support opens can be intersected in the common full coefficient space, as in the accepted exact two-variable criterion. The theorem does not assume independent coefficient choices for different truncations.

The stronger finite-dimensional statement behind this proof is useful when (22) is not positive: if the actual family $\mathcal B^{q-2}$ has zero common kernel on $H_D^\ell$, then a one-dimensional $K$ can always be removed. More generally, a uniform class-evaluation rank at least $\dim K$ suffices. Neither replacement is assumed to hold in every weighted block.

## Strong-base parity gate

The strong-base hypothesis cannot be silently supplied at every odd auxiliary dimension. Let

$$
a=\ell-1\ge0,\qquad c_j=\dim\mathcal B^j
=\sum_{b=0}^{r-1}\binom{s-1}{j-2b}.
$$

If (6) holds, vanishing of cohomology below $\ell$ recursively forces the degree-$a$ differential rank to be

$$
R_a=\sum_{j\ge0}(-1)^j c_{a-jq}.
\tag{24}
$$

By (5), the source and target of $D:\mathcal B^a\to\mathcal B^{a+q}$ are paired dual spaces. Its bilinear form has symmetry $(-1)^a$. Therefore a necessary condition when $a$ is odd is

$$
\boxed{\ R_a\equiv0\pmod2.\ }
\tag{25}
$$

For example, for an ordinary cubic on nine variables, $a=3$ and $R_a=\binom93-\binom90=83$, so strong support $[4,5]$ is impossible. This parity gate concerns the auxiliary strong premise, not a violation of RC.

The other essential missing input is (20). RC does not bound the tied zero-index endpoint at an odd effective dimension. Even knowing the closed central-window support of $\Gamma$ would permit an arbitrarily large endpoint pair subject to the available dimensions. Thus the weighted theorem isolates a concrete sufficient mechanism but does not prove a universal induction.

## Exact restricted cubic pencil

The longer deformation suggestion in the handoff admits an exact formula, but the source theorem above does not prove this smaller coefficient family succeeds. The following computation fixes its signs and domain.

Choose $0\ne v\in V$, a complement $W$ of dimension ten, and write a strong cubic as

$$
D=F+vQ,\qquad F\in\Lambda^3W,\quad Q\in\Lambda^2W.
$$

The incoming-aware cone and duality give

$$
\operatorname{supp}H_F\subseteq[4,6],
\qquad \mu_Q:H_F^4\xrightarrow{\sim}H_F^6,
\qquad vH_F^5\hookrightarrow H_D^6.
\tag{26}
$$

For $A\in\Lambda^2W$ and $u,w\in W$, set

$$
\delta=F+vQ+zA,
\qquad B=zv,\qquad C=zw+vu.
\tag{27}
$$

The kernel of $B$ on $H_\delta^5$ identifies with $H_F^4$ by (9) and the one-vector restriction theorem. For a cycle $\alpha\in\Lambda^4W$, choose a cycle $\gamma$ representing $\mu_Q^{-1}\mu_A[\alpha]$ and a form $\eta\in\Lambda^3W$ with

$$
A\alpha-Q\gamma=F\eta.
$$

Then $D(\gamma-v\eta)=vA\alpha$, so an actual $\delta$-cycle lifting the corresponding bottom class is

$$
a=v\alpha+z(\gamma-v\eta).
$$

Direct exterior multiplication gives

$$
Ba=0,\qquad Ca=zv(u\gamma-w\alpha).
\tag{28}
$$

Use (26) and the top endpoint identification in (9). Vanishing of the second class is exactly vanishing of the class of $u\gamma-w\alpha$ in $H_F^5$. Hence

$$
\boxed{\
\ker\mu_B\cap\ker\mu_C
\simeq
\ker\left(
\mu_u\mu_Q^{-1}\mu_A-\mu_w:H_F^4\to H_F^5
\right).
\ }
\tag{29}
$$

This is a map from dimension $81$ to dimension $162$, with the displayed actual coefficient restrictions. Its injectivity has not been proved here. In particular the cubic-thirteen argument uses an unrestricted other quadratic primary, potentially with a $\Lambda^2W$ component, so it does not prove that (27) contains the successful pair. For $q>3$, the coefficient $zv$ has the wrong degree; inserting an extra degree-$(q-3)$ factor changes its kernel, and (29) cannot be imported unchanged.

## Source binding and review boundary

The unit entry, input guide, pause checkpoint, exact two-variable criterion, accepted multivector restriction source, deferred handoff, and archived all-hyperplane audit were read completely. The strong-eleven existence and its two-degree support are imported only at their accepted scope. The external endpoint calculation is cited as a published theorem; its proof is not replaced by a new numerical check.

| Local source | SHA-256 | Used scope |
| --- | --- | --- |
| [Multivector restriction and cubic repair](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` | Restriction identity, coefficient-evaluation bound, accepted strong-eleven premise |
| [Exact two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` | Actual coefficient stack, support equivalence, common coefficient open |
| [Strong hyperplane audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-hyperplane-jordan-audit.md) | `ce559bbf8071972b54e7c737c8dbae1c192ec6d36e3c7e0a132fc01f3c8b7f73` | Cone support and endpoint isomorphism in (26) |
| [Deferred handoff](two-primary-resumption-handoff.md) | `cf1d927e7d15d13704f9097799e2224b5d8ee10c61c92f7ff9a8cd713aede694` | Question to investigate only; no premise |

Contributor `/root/primary_deformation/weighted_pencil` independently checked the weighted cone identifications, incidence criterion, and parity gate while exploring possible improvements to the coefficient bound. That collaboration is not a fresh whole-source review. Any separate sharper weighted-socle proposal is outside this theorem and cannot replace (22) without its own proof and review. All new conclusions in this file remain unaccepted pending a fresh complete review.
