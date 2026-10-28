# Actual hook differential over the invariant field

Date: 2026-10-28. Status: the descent, division-algebra model, and divisibility theorem below are proved; independent review is pending. They preserve the actual four-term differential. They do not determine its middle rank and do not resolve RC.

The unit [entry](../ENTRY.md) was reread in full. This note continues the accepted [exact determinant-hook detection theorem](matching-superposed-isolation.md#one-determinant-hook-ray-detects-every-first-wall-defect), rather than repeating its multiplicity argument. No finite physical $(q,N)$ enumeration or numerical rank calculation is used.

## Setup and exact hook dictionary

Let $q\ge5$ be odd and put

$$
N=3q+3,\qquad g=\gcd(N,q)=\gcd(3,q),\qquad
d=N/g,\qquad c=q/g.
\tag{1}
$$

Write $V=\mathbb C^N$, $X=\Lambda^qV$, $S=\operatorname{Sym}(X^*)$, $G=\mathrm{SL}(V)$, $R=S^G$, and $K=\operatorname{Frac}R$. The tautological form is $\mathcal C\in S_1\otimes\Lambda^qV$. Its differential is left exterior multiplication,

$$
\delta_p(x)=\mathcal C\wedge x.
\tag{2}
$$

Because $q$ is odd, $\mathcal C\wedge\mathcal C=0$. The complete first-wall strand has four terms, with

$$
p_t=1+q(t+1),\qquad t=-1,0,1,2,
\tag{3}
$$

that is, exterior degrees $1,q+1,2q+1,N-2$. Define its natural-representation covariants

$$
\mathcal B_t=
\bigl(S\otimes\operatorname{Hom}(V,\Lambda^{p_t}V)\bigr)^G.
\tag{4}
$$

The actual operator on (4) is

$$
\boxed{D_t(F)(v)=\mathcal C\wedge F(v).}
\tag{5}
$$

At coefficient degree $j=dk+t+1$, the unique compatible $\mathrm{GL}(V)$ type in the original exterior complex is $\det^{-ck}V$, since

$$
p_t-qj=1-Nck.
\tag{6}
$$

Thus the degree-$k$ strand of (4) is precisely the full hook channel, with all coefficient representations retained. At its middle term, $m_k=1+dk$. Dualizing the original $\mathrm{GL}$ type and multiplying by $\det V$, as required by the accepted odd-$q$ matching dictionary, gives

$$
\nu_k=((ck+1)^{N-1},ck),\qquad
\lambda_k=\nu_k'=(N^{ck},N-1).
\tag{7}
$$

Consequently its middle homology is the actual multiplicity of the Specht module $[\lambda_k]$ in $\widetilde H_{m_k-1}(M_q(qm_k+2q+2);\mathbb C)$. Exterior multiplication in (5) is the original cochain convention; after the accepted duality and total sign twist, it is the matching boundary convention. No unsigned incidence map is substituted.

For sufficiently large $k$, this ray satisfies every accepted restriction: $\lambda_{k,1}=N$, $\ell(\lambda_k)=ck+1\le m_k-q-1$, $m_k\ge6q$, and

$$
\tau_q(\lambda_k)=(N-q)(ck+1)-1\ge7q+2.
\tag{8}
$$

Write

$$
h=\operatorname{rank}_S\mathcal H^{q+1}.
\tag{9}
$$

The accepted first-wall torsionfreeness and one-ray theorem identify $h>0$ with a genuine generic first-wall defect, and with eventual nonzero homology on (7). Our purpose here is to identify the actual finite-dimensional operator over $K$ that computes $h$.

## Generic orbit and its central simple algebra

Use the established generic-stabilizer and closed-orbit result from [the preceding note](matching-superposed-isolation.md#projective-generic-stabilizer): the generic stabilizer on $X$ is $H=\mu_g$, the kernel of the representation. Therefore $\overline G=G/H$ acts generically freely, with a closed generic orbit. The generic quotient fiber

$$
P=X\times_{\operatorname{Spec}R}\operatorname{Spec}K
\tag{10}
$$

is a $\overline G$-torsor. Equivalently one can first restrict to the stable free open set; its generic fiber is the same $P$.

The conjugation representation on $\operatorname{End}(V)$ descends to $\overline G$. Its associated algebra is

$$
\mathscr A=
\bigl(\mathcal O(P)\otimes\operatorname{End}(V)\bigr)^G.
\tag{11}
$$

After a field extension splitting $P$, this is $\operatorname{Mat}_N$, so $\mathscr A$ is a central simple $K$-algebra of degree $N$.

The central group $H$ acts trivially on $\operatorname{Hom}(V,\Lambda^{p_t}V)$: its scalar exponent is $p_t-1=q(t+1)$. Hence (4) descends to the finite-dimensional space

$$
\mathscr C_t=K\otimes_R\mathcal B_t
=\bigl(\mathcal O(P)\otimes
\operatorname{Hom}(V,\Lambda^{p_t}V)\bigr)^G,
\qquad
\dim_K\mathscr C_t=N\binom N{p_t}.
\tag{12}
$$

It is a right $\mathscr A$-module by precomposition, $F\cdot a=F\circ a$. Formula (5) commutes with that action. We have therefore obtained the actual four-term complex

$$
\boxed{
\mathscr C_{-1}\xrightarrow{D_{-1}}
\mathscr C_0\xrightarrow{D_0}
\mathscr C_1\xrightarrow{D_1}\mathscr C_2
\quad\text{of right }\mathscr A\text{-modules}.}
\tag{13}
$$

Localization is exact, and $G$-invariants are exact in characteristic zero. Thus (13) preserves homology from the hook covariant complex. Over an algebraic closure of $K$, evaluate equivariant functions at a point of $P$. The resulting complex is exactly

$$
\operatorname{Hom}\bigl(V,
\Lambda^1V\xrightarrow{\mathcal C\wedge}
\Lambda^{q+1}V\xrightarrow{\mathcal C\wedge}
\Lambda^{2q+1}V\xrightarrow{\mathcal C\wedge}
\Lambda^{N-2}V\bigr).
\tag{14}
$$

Here $\mathcal C$ is the generic orbit representative, and the same $\mathcal C$ occurs in all three arrows. In particular

$$
\dim_K H^0(\mathscr C_\bullet)=Nh.
\tag{15}
$$

This is descent of the actual exterior multiplication matrix, not a replacement by independently generic matrices of the same sizes.

## Exact generic index

**Theorem.** The central simple algebra (11) has

$$
\boxed{\operatorname{ind}(\mathscr A)=g.}
\tag{16}
$$

First, the Brauer class of $\mathscr A$ has period dividing $g$. Indeed a Galois cocycle for $P$ in $\mathrm{SL}_N/\mu_g$ lifts to matrices $u_\sigma\in\mathrm{SL}_N$ whose failure to be a cocycle is a $2$-cocycle in $\mu_g$. Its image in $H^2(K,\mathbb G_m)$ represents (11), up to the harmless opposite-algebra convention. Hence $g[\mathscr A]=0$.

The index of a central simple algebra divides its degree and has the same prime divisors as its period. It is also the least degree of a finite splitting field; these standard facts are recorded in [Morrow, Proposition 7.4 and Lemma 7.9](https://torsor.org/csa/LectureNotes.pdf#page=29). If $g=1$, the algebra splits. If $g=3$, then $3\mid q$, so $N=3(q+1)$ has $3$-adic valuation one. Therefore its index is either $1$ or $3$.

It remains to exclude index one when $3\mid q$. We give the specialization argument, so no rationality of the invariant field is assumed. If $\mathscr A$ split over $K$, the associated $\mathrm{PGL}_N$-torsor of $P$ would be trivial. This gives a $\overline G$-equivariant rational map

$$
X\dashrightarrow\mathrm{PGL}_N,
\tag{17}
$$

where $\overline G$ acts through its natural homomorphism to $\mathrm{PGL}_N$. Restrict to a nonempty invariant open set $U$ on which the map is defined.

For any extension field $F/\mathbb C$ and any $\overline G$-torsor $T/F$, the twist ${}^TX$ is an $F$-vector space, because $X$ is a linear representation of $\overline G$. The twist ${}^TU$ is a nonempty open subset. Since $F$ is infinite, it has an $F$-point. Twisting (17) would then give an $F$-point of the $\mathrm{PGL}_N$-torsor induced from $T$. Thus every such induced algebra would split. This is the elementary twisting form of the versality of a linear representation; compare [Merkurjev, Proposition 2.7](https://www.bourbaki.fr/TEXTES/1101.pdf#page=8).

There is an explicit contrary torsor. Put $n=q+1$ and embed

$$
\mathrm{PGL}_3\longrightarrow\mathrm{SL}_{3n}/\mu_3,
\qquad [u]\longmapsto[u\otimes I_n],
\tag{18}
$$

using lifts $u\in\mathrm{SL}_3$. This is well defined since the center $\mu_3$ maps to the scalar subgroup killed in the target. Over $F=\mathbb C(x,y)$, take the cubic symbol algebra

$$
D=(x,y)_3.
\tag{19}
$$

It is nonsplit: after extension to $E=\mathbb C((x))((y))$, the cyclic extension $E(\sqrt[3]{x})/E$ is unramified of degree three for the $y$-adic valuation. Every norm has $y$-adic valuation divisible by three, while $v_y(y)=1$. The cyclic norm criterion therefore excludes splitting; see [Hanke, equation (3)](https://arxiv.org/pdf/math/0702681#page=2). Since its degree is the prime three, $D$ is a division algebra. The $\mathrm{PGL}_3$-torsor of $D$, extended along (18), induces the degree-$N$ algebra $\operatorname{Mat}_n(D)$, which is nonsplit. This contradicts the consequence of (17). The generic index is therefore three, proving (16).

## A finite-dimensional division-algebra complex

Write

$$
\mathscr A\simeq\operatorname{Mat}_{N/g}(\mathscr D),
\qquad \deg\mathscr D=g,
\tag{20}
$$

where $\mathscr D$ is a central division algebra over $K$. Choose a primitive matrix idempotent $e\in\mathscr A$. The exact Morita functor $M\mapsto Me$ turns (13) into an actual right $\mathscr D$-linear complex

$$
\mathscr C_{-1}e\xrightarrow{D_{-1}}
\mathscr C_0e\xrightarrow{D_0}
\mathscr C_1e\xrightarrow{D_1}\mathscr C_2e,
\qquad
\dim_{\mathscr D}(\mathscr C_te)=\frac1g\binom N{p_t}.
\tag{21}
$$

The arrows remain (5), restricted by $e$; no rank condition has been imposed. A simple right $\mathscr A$-module has $K$-dimension $Ng$. By (15),

$$
\boxed{g\mid h,\qquad
\dim_{\mathscr D}H^0(\mathscr C_\bullet e)=h/g.}
\tag{22}
$$

In particular, when $3\mid q$, a nonzero generic first-wall defect has dimension at least three and is a multiple of three. This is an arithmetic restriction on actual generic homology. It is not a divisibility assertion about each individual finite-degree matching multiplicity.

## A splitting field of degree at most three

There is a field extension $L/K$ of degree $g\le3$ splitting $\mathscr A$. Splitting that algebra need not trivialize the $\overline G$-torsor $P$; a central scalar twist can remain. Nevertheless it can be removed compatibly from this entire four-term complex.

Here is the explicit descent calculation. Work in a finite Galois extension $E/L$ splitting $P$, and choose lifts $u_\sigma\in\mathrm{SL}_N(E)$ of its cocycle. The form $C\in\Lambda^qE^N$ and a cochain $F$ satisfy the descent equations

$$
C=(\Lambda^qu_\sigma)\sigma(C),\qquad
F=(\Lambda^{p_t}u_\sigma)\sigma(F)u_\sigma^{-1}.
\tag{23}
$$

The splitting of $\mathscr A$ means its projective cocycle is a coboundary. Hence, after enlarging $E$ if needed,

$$
u_\sigma=b_\sigma h^{-1}\sigma(h)
\qquad(h\in\mathrm{GL}_N(E),\ b_\sigma\in E^*).
\tag{24}
$$

The failure of the $u_\sigma$ to form a cocycle lies in $\mu_g$, and $g\mid q$. Thus $b_\sigma^q$ is a genuine scalar $1$-cocycle. Hilbert 90 gives $u\in E^*$ with

$$
b_\sigma^q=u/\sigma(u).
\tag{25}
$$

Define

$$
C_0=u^{-1}(\Lambda^qh)C,\qquad
F_0=u^{-(t+1)}(\Lambda^{p_t}h)Fh^{-1}.
\tag{26}
$$

Equations (23)–(25) show that $C_0$ and $F_0$ are defined over $L$. Since $p_t-1=q(t+1)$, the same scaling works at every stage. Moreover

$$
(D_tF)_0=C_0\wedge F_0.
\tag{27}
$$

Thus, after a field extension of degree at most three, the exact hook differential becomes $N$ copies of exterior multiplication by a single $L$-rational $q$-form $C_0$. If $g=1$, this already happens over the invariant field $K$ itself.

## Actual map after endpoint cancellation

The [endpoint compression calculation](matching-hook-differential.md#exact-cancellation-of-both-ends) proves that the fixed discriminant gradient canonically splits both outer arrows after inverting two nonzero invariants. Its projectors $P$ and $Q$ act on the exterior output of $F$ in (5), so they commute with precomposition by $\mathscr A$. Therefore its cancellation also descends through (21).

The remaining actual right $\mathscr D$-linear map is

$$
\boxed{
(P\mathscr C_0)e
\xrightarrow{\;Q D_0 P\;}
(Q\mathscr C_1)e.}
\tag{28}
$$

Its source and target dimensions over $\mathscr D$ are respectively

$$
\frac{\binom N{q+1}-N}{g},\qquad
\frac{\binom N{q+2}-\binom N2}{g},
\tag{29}
$$

and its kernel has dimension $h/g$. Hence first-wall exactness is precisely full column rank for (28). Both the differential and the endpoint projectors are inherited from the same universal form and its actual discriminant gradient. The larger target and the division-algebra structure do not prove that full column rank.

## Precise remaining gap

The quotient does supply a finite-dimensional differential and the new divisibility restriction (22). It does not turn that differential into a matrix with independent entries, nor does its central simple algebra force the middle map to have maximal rank. After splitting and removing the scalar twist, (27) returns the original first-wall rank problem for a generic orbit representative. In that precise sense, invariant-field localization alone is a reformulation of the original obstruction.

The explicit operator refinement in [the hook trace calculation](matching-hook-operator.md) can likewise be applied before the endpoint cancellation. A proof of the remaining rank assertion in (28), or an explicit nonzero class in its actual kernel, is still required. No admissible Specht constituent has yet been proved to survive in homology.
