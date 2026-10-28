# Quadratic duality and the coefficient cancellation

Date: 2026-10-28. Status: the dual-module resolution, the restriction-to-the-commutator-algebra identity, the first-wall homological-dimension statement, and the free-retract obstruction below are proved. The required module-specific cancellation is not proved. Independent review is pending.

The unit [entry](../ENTRY.md) and the exact input proposition were read in full. The [Veronese-relative linearity theorem](coefficient-veronese-literature.md) and the [coefficient BGG regularity table](coefficient-bgg-veronese-interface.md) are inputs. No finite parameter computation or rank enumeration is used.

The main exact reformulation is

$$
\operatorname{reg}_{\Lambda(\Lambda^qV)}(M_a)
=\operatorname{pd}_{U(\mathfrak h)}(Q_a),
\tag{1}
$$

where $Q_a$ is the actual quadratic-dual Veronese module and $\mathfrak h$ is the commutator ideal of the actual quadratic-dual Lie algebra. At the first wall, $\mathfrak h$ has cohomological dimension two. The unresolved assertion is that $Q_2$ has projective dimension one over its enveloping algebra, although the trivial module has projective dimension two. Thus a general freeness or PBW argument cannot remove the distinction.

## The actual quadratic dual

Work over $\mathbb C$, let $q\ge3$ be odd, and put

$$
T=\Lambda^qV,\qquad R=\Lambda T,\qquad
F=\bigoplus_{j\ge0}\Lambda^{jq}V,\qquad S=\operatorname{Sym}(T^*).
\tag{2}
$$

The coarse degree of T is one. Let

$$
K=\ker\bigl(\Lambda^2T\longrightarrow\Lambda^{2q}V\bigr),
\qquad
J=\operatorname{im}\bigl((\Lambda^{2q}V)^*\longrightarrow\Lambda^2T^*\bigr).
\tag{3}
$$

The established quadratic presentation is $F=R/(K)$. Its associative quadratic dual is therefore

$$
A=F^!=\mathrm T(T^*)/(J).
\tag{4}
$$

Here $\mathrm T$ denotes the ordinary tensor algebra. Since J consists of skew tensors, it consists of ordinary commutator relations. Consequently

$$
\mathfrak g=\operatorname{Lie}(T^*)/(J),\qquad
A=U(\mathfrak g),\qquad
\mathfrak h=[\mathfrak g,\mathfrak g]=\bigoplus_{d\ge2}\mathfrak g_d,
\qquad B=U(\mathfrak h).
\tag{5}
$$

The Lie bracket here is ordinary antisymmetric, with an additional internal grading. It is not the super bracket that would make degree-one generators odd. Oddness of the physical q is already responsible for J lying in $\Lambda^2T^*$.

Abelianization gives the actual quotient

$$
A\twoheadrightarrow U(\mathfrak g/\mathfrak h)=S,
\qquad
S=A\otimes_B\mathbb C.
\tag{6}
$$

PBW makes A free as a left and as a right B-module: order a basis of $\mathfrak h$ together with lifts of a basis of $T^*$. The quotient in (6) has the ordered monomials in the latter lifts as its vector-space basis. The characteristic-zero PBW statement, including infinite-dimensional Lie algebras, is verified in [Etingof, Theorem 4.11, Corollary 4.12 and Remark 4.13](https://arxiv.org/pdf/1603.08133#page=16). This use of PBW proves freeness of A over B; it does not make B a free associative algebra.

In degree two,

$$
\mathfrak g_2=\Lambda^2T^*/J\cong K^*.
\tag{7}
$$

Thus the first quadratic relation classes in the change-of-rings sequence are dual to the first graded piece of the commutator ideal. Equation (7) does not describe all generators of $\mathfrak h$ as a Lie algebra.

## The actual dual residue module

For $0\le a<q$, retain

$$
M_a^j=\Lambda^{a+jq}V,\qquad
\mu_j:T\otimes M_a^{j-1}\longrightarrow M_a^j.
$$

Define a graded right A-module by the literal dual multiplication relation

$$
Q_a=
\frac{(M_a^0)^*\otimes A}
{\operatorname{im}(\mu_1^*)A},
\qquad
\mu_1^*:(M_a^1)^*\longrightarrow(M_a^0)^*\otimes T^*.
\tag{8}
$$

This is the quadratic-dual module $M_a^!$. The verified F-linearity of $M_a$ implies that $Q_a$ is A-linear. The needed primary module-duality statement is [Beilinson–Ginzburg–Soergel, Section 2.14, Proposition 2.14.5 and its following discussion, printed pages 495–496](https://pages.uoregon.edu/njp/bgs.pdf#page=23). It identifies the dual module and says that the quadratic dual of a finitely generated Koszul module is Koszul.

In particular the exact minimal right A-free resolution of $Q_a$ has the finite terms

$$
\mathcal K_j(Q_a)=(M_a^j)^*\otimes A(-j),
\qquad 0\le j\le\ell_a=\left\lfloor\frac{N-a}{q}\right\rfloor.
\tag{9}
$$

If $\mu_j^*(\phi)=\sum_I\phi_I\otimes x_I$, its differential is

$$
\partial_j(\phi\otimes a)=\sum_I\phi_I\otimes x_Ia.
\tag{10}
$$

The square of (10) vanishes by the actual relations J. Its exactness uses the module Koszul theorem, not a character calculation. All adjacent maps retain the same exterior multiplication tensor. In particular

$$
Q_0=\mathbb C,
\qquad
Q_2=\frac{\Lambda^2V^*\otimes A}
{\operatorname{im}[\Lambda^{q+2}V^*\longrightarrow\Lambda^2V^*\otimes T^*]A}.
\tag{11}
$$

These formulas specify the coefficient action on the target module; replacing $Q_2$ by a trivial module changes the problem.

## The derived restriction is the universal complex

Tensor (9) over A with S. The resulting complex is

$$
\cdots\longrightarrow(M_a^j)^*\otimes S(-j)
\xrightarrow{\mu_j^*(x)}(M_a^{j-1})^*\otimes S(1-j)
\longrightarrow\cdots.
\tag{12}
$$

Regarded in cohomological degree $-j$, this is exactly $L_R(M_a^\vee)$, using the degreewise-dual module and the standard degreewise signs. Therefore

$$
\operatorname{Tor}_j^A(Q_a,S)
\cong H^{-j}\bigl(L_R(M_a^\vee)\bigr).
\tag{13}
$$

This is a direct chain identification. It does not assume a change-of-rings spectral sequence degenerates.

There is also a direct restriction calculation. By PBW, (9) remains a free right B-resolution of $Q_a$. Tensoring over B with $\mathbb C$ gives the same complex as (12), because $A\otimes_B\mathbb C=S$. Hence

$$
\boxed{
\operatorname{Tor}_j^A(Q_a,S)
\cong\operatorname{Tor}_j^B(Q_a,\mathbb C)
=H_j(\mathfrak h,Q_a).
}
\tag{14}
$$

For the last notation use right Lie-module homology, or convert to a left module by the antipode. No additional hypothesis on the action of $\mathfrak h$ is imposed.

The modules and algebras are connected, locally finite in their internal grading, and bounded below. A minimal graded B-free resolution can be constructed by successively lifting a homogeneous basis modulo $B_+$. Its terms are detected by tensoring with $\mathbb C$. Thus the maximal j with nonzero Tor in (14) is the graded projective dimension. Combining (13) with the already established Tor–BGG formula proves (1).

The analogous Lie interpretation for syzygies of commutative Koszul coordinate algebras is proved in [Gorodentsev–Khoroshkin–Rudakov, Theorem 3.6.1](https://arxiv.org/pdf/math/0602316#page=21). Their stated application has a commutative algebra and a Lie superalgebra. Equations (9)–(14) give the direct module calculation needed here, with the exterior and ordinary-Lie conventions kept explicit; no highest-weight-orbit theorem is transferred to F.

## The exact first-wall group

Now assume $q\ge5$ is odd and $N=3q+3$. The resolution of $Q_2$ has length three. Write $D=\det(V)^*$. Top-wedge duality identifies its S-base change with

$$
S(-3)\otimes V\otimes D
\xrightarrow{\mathcal C}
S(-2)\otimes\Lambda^{q+1}V\otimes D
\xrightarrow{\mathcal C}
S(-1)\otimes\Lambda^{2q+1}V\otimes D
\xrightarrow{\mathcal C}
S\otimes\Lambda^{3q+1}V\otimes D.
\tag{15}
$$

The displayed terms have homological degrees $3,2,1,0$. If $\mathscr H_1^k=H^k(L_R(M_1))$, then

$$
\operatorname{Tor}_j^A(Q_2,S)
\cong\mathscr H_1^{3-j}(-3)\otimes D.
\tag{16}
$$

In particular,

$$
\boxed{
H_2(\mathfrak h,Q_2)
\cong\mathscr H_1^1(-3)\otimes D.
}
\tag{17}
$$

The right side is the full universal physical degree-$(q+1)$ module. Its established torsion-freeness means that (17) vanishes exactly when the full generic first-wall cohomology vanishes. The lower gap gives $H_3(\mathfrak h,Q_2)=0$, while the nonzero central index gives $H_1(\mathfrak h,Q_2)\ne0$. Consequently

$$
\boxed{
H_{\mathrm{gen}}^{q+1}=0
\ \Longleftrightarrow\ H_2(\mathfrak h,Q_2)=0
\ \Longleftrightarrow\ \operatorname{pd}_B(Q_2)=1.
}
\tag{18}
$$

If it fails, $\operatorname{pd}_B(Q_2)=2$. These are exactly the two alternatives for $\operatorname{reg}_R(M_2)$ in the input regularity table.

The internal grading identifies the entire surviving excess-two strand, not just its existence:

$$
\boxed{
H_2(\mathfrak h,Q_2)_{i+2}
\cong
\operatorname{Tor}_i^R(\mathbb C,M_2)_{i+2}^*.
}
\tag{18a}
$$

Here i is also the polynomial coefficient degree of the corresponding physical degree-$(q+1)$ class in (15). Thus the actual incoming differentials from excess one remove the whole excess-two strand of the change-of-rings sequence exactly when the left side of (18a) vanishes in every internal degree. The known low coefficient-degree gap only removes the corresponding initial graded pieces of this Lie-homology module.

## The commutator ideal has dimension two in homology

Apply (1) to $M_0=F$, whose quadratic dual is $Q_0=\mathbb C$. The accepted first-wall value $\operatorname{reg}_R(F)=2$ gives

$$
\boxed{\operatorname{cd}(\mathfrak h)=\operatorname{pd}_B\mathbb C=2.}
\tag{19}
$$

This also follows directly from (9): the trivial A-module has a length-three Koszul resolution, and after restriction the top homology is the universally vanishing physical degree-three group, whereas $H_2(\mathfrak h,\mathbb C)$ identifies with the nonzero central degree-$(q+3)$ universal group, with its determinant and grading shift.

Thus the claim that $\mathfrak h$ is free is false for this actual family. It would force the left side of (19) to be at most one. The general vanishing of $H_2(\mathfrak h,-)$ is also false. The specific coefficient module $Q_2$ must supply any further vanishing in (18).

## A free retract and infinitely many Lie generator degrees

There is a second concrete restriction on a proposed simplification of B. Fix a physical basis coordinate e, and let $W_e\subset T^*$ be spanned by the q-subset generators whose support contains e. Every relation in J has squarefree physical multidegree: it is a signed sum of pairs of disjoint q-subsets. Hence every term uses at most one generator from $W_e$.

Sending every generator outside $W_e$ to zero defines an algebra retraction

$$
A\twoheadrightarrow\mathrm T(W_e),
\qquad\mathrm T(W_e)\hookrightarrow A,
\tag{20}
$$

and the corresponding Lie retraction

$$
\mathfrak g\twoheadrightarrow\operatorname{Lie}(W_e),
\qquad
\mathfrak h\twoheadrightarrow
[\operatorname{Lie}(W_e),\operatorname{Lie}(W_e)].
\tag{21}
$$

The inclusions split these projections. For $N>q$, choose two independent generators x,y in $W_e$ and retract further onto their free Lie algebra. For every $d\ge2$ the element

$$
\operatorname{ad}_x^{d-1}(y)
\tag{22}
$$

is nonzero and belongs to its commutator ideal. It does not belong to the second derived ideal: its multidegree contains exactly one y, while a bracket of two elements of the commutator ideal has at least two y's. A splitting transfers the nonzero abelianization class back to $\mathfrak h$. Therefore

$$
\boxed{
(\mathfrak h/[\mathfrak h,\mathfrak h])_d\ne0
\quad\text{for every }d\ge2.
}
\tag{23}
$$

In particular $\mathfrak h$ is not generated as a Lie algebra by $\mathfrak g_2=K^*$, and is not finitely generated as a Lie algebra. It is generated by $\mathfrak g_2$ as a $\mathfrak g$-ideal; these are different assertions. Adjoint descendants under $T^*$ account for the difference. Thus (23) does not prove that the actual $d_2$ transgression fails; it proves that replacing B by a quadratic algebra generated only by $K^*$ omits real generators.

The same construction shows explicitly that the coefficient action on $Q_2$ is nontrivial. Let $U_e\subset\Lambda^2V^*$ be spanned by two-subset generators containing e. Every relation in (11) is again squarefree, so killing generators outside $U_e$ and $W_e$ gives a split module projection

$$
Q_2\twoheadrightarrow U_e\otimes\mathrm T(W_e).
\tag{24}
$$

It is a projection along the algebra retraction (20). In particular a nonzero $f\in U_e$ satisfies $f[x,y]\ne0$ in $Q_2$ for independent x,y in $W_e$. Treating the $\mathfrak h$-action on $Q_2$ as trivial would erase actual coefficient relations rather than compute (17).

## Why two standard module shortcuts stop

First, S is not a Koszul A-module. The quotient $A\to S$ has no linear kernel, while its quadratic kernel is the nonzero space $\mathfrak g_2=K^*$. Thus

$$
\operatorname{Tor}_1^A(S,\mathbb C)_2\cong K^*\ne0.
\tag{25}
$$

The Tor formula in [VandeBogert, Theorem 6.1](https://arxiv.org/pdf/2302.14086v3#page=40) assumes both input modules are Koszul. Although $Q_2$ satisfies that hypothesis over A, S does not. The theorem therefore does not directly compute the group in (17). The ribbon description of $Q_2$ alone cannot substitute for the missing hypothesis.

Second, physical exterior multiplication supplies a natural embedding, but its direction does not improve the known bound. The exact map

$$
V\otimes M_1\twoheadrightarrow M_2
\tag{26}
$$

uses right exterior multiplication by the physical vector, so it is F-linear without a parity ambiguity. Its kernel is F-linear: before taking the q-Veronese pieces it is a shifted truncation of the linear second E-syzygy of $\mathbb C$, for $E=\Lambda V$. A q-Veronese of any degree-zero E-linear module is F-linear, by applying its E-linear resolution and the same termwise Tor-degree bound used in the literature note. The long exact Ext sequence for (26) therefore splits degreewise into short exact sequences; connecting maps have incompatible diagonal degrees. Its dual begins

$$
0\longrightarrow Q_2\longrightarrow V^*\otimes Q_1.
\tag{27}
$$

But $\operatorname{pd}_B Q_1=2$ in the first-wall table. Equation (27) only bounds $\operatorname{pd}_B Q_2$ by two. Likewise the next physical multiplication gives $Q_3\hookrightarrow V^*\otimes Q_2$, with $\operatorname{pd}_B Q_3=1$; an embedding of that module into the target does not bound the target's projective dimension by one.

## Remaining module-specific obligation

The exact dual mechanism turns the row-one-to-row-two cancellation into (18). It retains the full relation algebra J and the full module relation in (11). Equations (19), (23) and (25) exclude the general free-commutator, finite-quadratic-generator and two-Koszul-input shortcuts for these actual algebras.

A sufficient genuinely new statement would be a B-linear embedding of $Q_2$ into a B-module of projective dimension at most one, with a suitable bound on its cokernel, or a direct injectivity theorem for the second differential after tensoring a minimal B-resolution with $Q_2$. No such map or injectivity theorem is constructed here. Equivalently, one must compute the actual action and bracket terms in $H_2(\mathfrak h,Q_2)$, rather than infer them from PBW dimensions or the ribbon characters.

The coefficient cancellation, and hence the first-wall vanishing, remains unresolved.
