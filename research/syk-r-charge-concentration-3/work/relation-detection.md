# Relation detection and derivation lifting

Date: 2026-10-28. Status: complete structural arguments below, awaiting independent review. Full RC remains unresolved. The unit [entry](../ENTRY.md) was reread in full. No finite parameter enumeration or numerical rank calculation is used.

The [quadratic relation action](uniform-construction.md) gives coefficient-ring-linear maps that raise physical degree by $q$. This continuation proves that a class invisible to all those maps cannot have a lift of its associated quotient derivation. A first-order exterior-operator identity supplies an explicit nonzero scalar obstruction. The statement applies in every degree $p$ with $N\ge p+q+1$, including both the first lower wall and its dual upper wall. Quotient lifting remains a separate condition.

## Quadratic presentation

Let $E=\Lambda V$, $A=E_q$, and

$$
F=\bigoplus_{k\ge0}E_{kq}\subset E,
\qquad
\mathcal R=\ker(\Lambda^2A\longrightarrow E_{2q}),
$$

with $q$ odd and all degrees in this note measured in the original exterior grading. Then

$$
F\cong\Lambda(A)/(\mathcal R).
\tag{1}
$$

For an elementary proof, take the $q$-fold exterior monomials as generators. A product containing two generators with overlapping supports is zero by a quadratic relation. Every remaining product consists of disjoint $q$-sets. Two partitions of the same support into $q$-sets can be connected by exchanging elements between two blocks at a time. Each such exchange is a quadratic relation, with the sign given by exterior multiplication. Thus all products with a fixed support are proportional with exactly their exterior signs. Supports of size $kq$ give the basis of $E_{kq}$, proving (1).

Let $S=\operatorname{Sym}(A^*)$, $C=\sum_i c_i a_i$, and $Q=(S\otimes E)/(C)$. As before, $\mathcal H^p=\operatorname{Ann}(C)^p/(C)^p$ embeds in $Q^p$.

## Quotient derivation from an invisible class

Let $\alpha\in S_d\otimes E_p$ be a homogeneous polynomial cycle. Suppose

$$
\kappa_r[\alpha]=0\quad\text{in universal cohomology for every }r\in\mathcal R.
\tag{2}
$$

Define an $S$-linear map on the generators of $F$ by

$$
\phi_\alpha(D)=[\partial_D\alpha]\in Q^p,
\qquad D\in A.
\tag{3}
$$

**Proposition.** Equation (3) extends to a superderivation

$$
\phi_\alpha:F\otimes S\longrightarrow Q
\tag{4}
$$

of physical degree $p-q$, with coefficient degree $d-1$. It satisfies

$$
\phi_\alpha(C)=d[\alpha].
\tag{5}
$$

Indeed, a map from the odd generators $A$ extends uniquely to a superderivation of $\Lambda(A)$. For $r=D\wedge_A E$, its value on the quadratic relation is

$$
\phi_\alpha(DE)
=(-1)^{p+1}[D\partial_E\alpha-E\partial_D\alpha].
\tag{6}
$$

For a linear combination of relations this vanishes by (2). Presentation (1) proves (4), and coefficient Euler proves (5).

The full derivative identity is retained before taking the quotient:

$$
C\partial_D\alpha=-D\alpha
\qquad(D\in A).
\tag{7}
$$

This is stronger than the derivation property (4). In particular, arbitrary quotient derivations need not arise from cycles in this way.

Changing $\alpha$ by a polynomial boundary changes the quotient derivation only by a restriction from $E$. In fact, if $\alpha$ is replaced by $\alpha+C\beta$, the change in (3) is $D\mapsto D\beta$. This is the restriction of the physical-degree-$(p-q)$ derivation of $E$ whose value on $e_i$ is $e_i\beta/q$. This observation concerns representatives; coefficient differentiation is still not an $S$-linear operation on classes.

## First-order exterior operator

**Lemma.** Let $1\le q$, $0\le p$, and $N\ge p+q+1$. Suppose $B_i\in E_{p+1}$ and $a\in E_p$ satisfy

$$
\sum_i B_i\iota_iD+aD=0
\qquad\text{for all }D\in E_q,
\tag{8}
$$

where $\iota_i$ contracts the basis vector $e_i$. Then

$$
B_i=-\frac1q a e_i
\qquad\text{for every }i.
\tag{9}
$$

**Proof.** Consider a coefficient of $B_i$ on a $(p+1)$-set $J$ not containing $i$. Choose a $(q-1)$-set $K$ disjoint from $J\cup\{i\}$, possible because $N\ge p+q+1$. Apply (8) to $D=e_i e_K$ and extract the coefficient on $J\cup K$. This output omits $i$, so no other summand in (8) contributes. The chosen coefficient is zero. Hence $B_i=e_i b_i$ with $b_i\in E_p$ supported away from $i$.

Fix a $p$-set $J$. For each $q$-set $I$ disjoint from $J$, equation (8) gives

$$
(-1)^p\sum_{i\in I}(b_i)_J+a_J=0.
$$

There are at least $q+1$ coordinates outside $J$. Comparing two $q$-sets that differ in one coordinate proves that $(b_i)_J$ is independent of $i\notin J$, and equals $(-1)^{p+1}a_J/q$. Consequently $B_i=(-1)^{p+1}e_i a/q=-a e_i/q$, proving (9). $\square$

This lemma is a statement about the complete operator on $E_q$, not just its value on the single coefficient $C$.

## Scalar obstruction to a lift

**Theorem.** Assume $N\ge p+q+1$, and let $\alpha$ satisfy (2). If the associated quotient derivation $\phi_\alpha$ extends to a superderivation

$$
E\otimes S\longrightarrow Q,
$$

then $[\alpha]=0$. The same conclusion holds after localization in the coefficient ring: a lift over $\operatorname{Frac}S$ forces the generic class of $\alpha$ to vanish.

**Proof.** Choose lifts $\eta_i\in E_{p-q+1}$ of the images of the generators $e_i$. They define a superderivation $\Theta$ of $E$ with values in $E$, over the chosen coefficient ring, by

$$
\Theta(e_i)=\eta_i,
\qquad \Theta=\sum_i\eta_i\iota_i.
$$

If $p-q+1<0$, every $\eta_i$ is zero, and the argument remains valid. Since the restrictions of $\Theta$ and $\phi_\alpha$ agree modulo $(C)$, for each $D\in A$ there is a $\beta(D)$ such that

$$
\partial_D\alpha=\Theta(D)+C\beta(D).
\tag{10}
$$

Multiplying by $C$ and using (7) gives

$$
\sum_i C\eta_i\iota_iD=-D\alpha=-(-1)^p\alpha D
\qquad(D\in E_q).
\tag{11}
$$

Apply the lemma with $B_i=C\eta_i$ and $a=(-1)^p\alpha$. It gives the literal identities

$$
C\eta_i=-\frac1q e_i\alpha.
\tag{12}
$$

Contract (12) by $\iota_i$ and sum over $i$. Since $q$ is odd and $\iota_iC$ has even degree,

$$
\sum_i\iota_i(C\eta_i)
=\Theta(C)-C\sum_i\iota_i\eta_i.
$$

On the other side, $\sum_i\iota_i(e_i\alpha)=(N-p)\alpha$. Therefore

$$
\Theta(C)
=C\operatorname{div}\Theta-\frac{N-p}{q}\alpha,
\qquad
\operatorname{div}\Theta=\sum_i\iota_i\eta_i.
\tag{13}
$$

Equation (5) and the assumed lift also give $[\Theta(C)]=d[\alpha]$. Combining with (13),

$$
\boxed{\quad(qd+N-p)[\alpha]=0.\quad}
\tag{14}
$$

The scalar is strictly positive because $d\ge0$ and $N-p\ge q+1$. Over characteristic zero it is invertible. Thus $[\alpha]=0$. Every step is valid over the fraction field as well. $\square$

In particular, the proof does not require a theorem about arbitrary odd vector fields satisfying only $C\Theta(C)=0$. It uses the stronger all-$D$ equation (11), which comes from the actual coefficient derivatives of the cycle.

## Passage to generic cohomology

Let $\mathcal K^p\subset\mathcal H^p$ be the simultaneous kernel of the finitely many maps $\kappa_r$ for a basis of $\mathcal R$. All these maps are $S$-linear, so

$$
\mathcal K^p\otimes_S\operatorname{Frac}S
=\bigcap_{r\in\mathcal R}\ker\kappa_r
\quad\text{on generic cohomology}.
\tag{15}
$$

If the right side is nonzero, a nonzero homogeneous element of the finite graded module $\mathcal K^p$ survives localization. It has a homogeneous polynomial cycle representative $\alpha$. Therefore (14) proves the following necessary condition:

$$
\boxed{\quad
\text{Every nonzero generic class invisible to all relation maps, with }
N\ge p+q+1,
\text{ produces a nonliftable derivative-origin quotient derivation.}
\quad}
\tag{16}
$$

This conclusion keeps universal torsion separate from generic cohomology. If one starts with rational cycle sections instead, clearing denominators and then killing the finitely many torsion relation images leads to the same finite-module argument; a nonzero specialization alone does not establish a generic class.

## Unquotiented extension

The separate [general extension theorem](veronese-derivation-extension.md) proves, for every integer physical shift $t$,

$$
N\ge2q+t+1
\quad\Longrightarrow\quad
\operatorname{Der}^{t}(F,E)
\cong\operatorname{Der}^{t}(E,E).
\tag{17}
$$

For $t\ge-1$ the right side is $\operatorname{Hom}(V,E_{t+1})$; for $t<-1$ both sides are zero. The dimension threshold is sharp for every $t\ge-q$: nonextendable weight derivations occur at $N=2q+t$. The proof uses the quadratic presentation and a torus-weight classification, with overlapping-pair relations excluding all weights with at least two negative coordinates.

Writing $p=q+t$, the range of (17) is exactly $N\ge p+q+1$, the same range as the first-order scalar argument. In particular, it covers the upper-wall shift $t=q+2$, $N=3q+3$, with equality.

The same note proves the exact minimum nonzero restriction rank

$$
\min_{\Theta\ne0}\operatorname{rank}(\Theta:E_q\to E_{q+t})
=\binom{N-t-2}{q-1}
\qquad(t\ge-1).
$$

At $t=1$ this exceeds $N$, making restriction $\operatorname{Der}^{1}(E,E)\to\operatorname{Der}^{1}(F,E/(C))$ injective for every $C$. Neither that injection nor (17) proves surjectivity into the quotient. The relation equations in $E/(C)$ are weaker, and the missing lift is precisely what (16) detects.

## First-wall consequence

At the first uniform missing wall, $N=3q+3$. The inherited lower gap $H_C^j=0$ for $j\le q$ gives, by top-wedge duality, $H_C^j=0$ for $j\ge2q+3$. Consequently the entire dual defect group

$$
H_C^{2q+2}\cong(H_C^{q+1})^*
$$

is invisible to every relation map: its image would lie in degree $3q+2$, where cohomology is zero. The scalar theorem applies at equality

$$
p=2q+2=N-q-1,
\qquad N=p+q+1.
$$

Thus lifting the **actual derivative-origin** quotient derivations of physical degree $q+2$ attached to this upper defect would force $H_C^{2q+2}=0$ and remove the first lower defect as well.

Lifting arbitrary quotient derivations at this degree is too strong. On the known linear-injection open, $Q^{p+q}=Q^{N-1}=0$, so every linear map $A\to Q^p$ satisfies the quadratic derivation relations. The [relation-string continuation](relation-string-consequence.md) retains the derivative identities and the distinction between lower detection and upper-socle vanishing. The quotient-lifting calculation identifies a forced obstruction to arbitrary lifting and shows why that forced part annihilates actual derivative-origin data.

The [complete quotient calculation](quotient-derivation.md) shows that, after removing that forced part, its residual contraction map is

$$
B_C:A\otimes H_C^{q+1}\longrightarrow V\otimes H_C^{2q},
\qquad
D\otimes[h]\longmapsto\sum_i e_i\otimes[(\iota_iD)h].
\tag{18}
$$

It necessarily has the canonical kernel

$$
C\otimes H_C^{q+1}\subseteq\ker B_C,
\tag{19}
$$

because contraction of $Ch=0$ gives $(\iota_iC)h=C\iota_i h$. Its canonical lift to the full obstruction is

$$
J_C(h)=C\otimes h+\frac1q\sum_i\iota_i h\otimes Ce_i.
$$

For an upper cycle $\alpha$ of coefficient degree $d$, the actual derivative-origin derivation pairs with this lift as

$$
\langle\phi_\alpha,J_C(h)\rangle
=\left(d+\frac{q+1}{q}\right)\operatorname{top}(\alpha h).
\tag{20}
$$

Perfect generic duality makes (20) nonzero for some $h$ whenever $[\alpha]\ne0$. Thus the lifting obstruction already contains the complete unknown defect, with its exact nonzero scalar. Requiring the residual kernel to vanish would require the desired first-wall vanishing. The contraction formulation alone is not an independently easier sufficient condition. Any further advance through it must constrain the actual derivative pairing or the excess kernel using additional structure, while retaining (19)–(20).

Detection of a lower off-window class alone would not prove RC: a nonzero relation image in its nonzero-index residue would instead disprove RC. The upper-defect application above avoids that logical gap because the relevant action is already zero by the established lower gap. No unconditional quotient-lifting theorem, first-wall vanishing theorem, or new complete RC range is claimed here.
