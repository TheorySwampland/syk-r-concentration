# Balanced universal linear syzygy

Date: 2026-10-07. Author: Lacia, `/root/balanced_higher_order_mechanism/universal_ideal_algebra`. Status: analytic handoff; `/root/balanced_higher_order_mechanism/universal_ideal_algebra/universal_volume_class` independently checked the exceptional coefficient argument, restricted graph connectivity, and exterior signs, with no gap found. The unit entry, input guide, fixed conjecture, and balanced-family source were read. The Markdown style skill is applied. No numerical rank trial, coefficient scan, input edit, aggregate edit, or commit was performed.

## Result

Let $q\ge3$ be odd, let $V=U\oplus W$ have dimension $N\ge q$, and put

$$
r=\dim U=\left\lceil\frac{N-q}{2}\right\rceil,
\qquad
\mathcal L=(U)\cap\Lambda^qV.
$$

Choose a basis adapted to $U\oplus W$. Let $\mathcal A$ be the set of $q$-element index sets meeting the $U$ indices, and set

$$
S=\mathbb C[x_I:I\in\mathcal A],
\qquad
\mathcal C=\sum_{I\in\mathcal A}x_Ie_I.
$$

The polynomial degree in $S$ is called coefficient degree. For every $p<r$,

$$
\ker\bigl(\mathcal C\wedge-:S_0\otimes\Lambda^pV
\longrightarrow S_1\otimes\Lambda^{p+q}V\bigr)=0,
\tag{1}
$$

and

$$
\ker\bigl(\mathcal C\wedge-:S_1\otimes\Lambda^pV
\longrightarrow S_2\otimes\Lambda^{p+q}V\bigr)
=\mathcal C\wedge\Lambda^{p-q}V.
\tag{2}
$$

Thus universal cohomology below the balanced degree has no coefficient-degree-zero or coefficient-degree-one class. When $p<q$, the right side of (2) is zero. Any generic lower-degree cohomology class, if one exists, requires a polynomial representative of coefficient degree at least two after clearing rational denominators and removing boundaries.

This is a restricted-family extension of the accepted [full-space linear-syzygy argument](linear-syzygy-audit.md). The extra work is that only $q$-sets meeting $U$ are available: one exceptional coefficient configuration must be removed, and the restricted disjointness graph must be proved connected. Neither (1) nor (2) proves vanishing in higher coefficient degree or over $\operatorname{Frac}(S)$.

## Common annihilator

For arbitrary $\dim U=r$ and $\dim V=N$, the coefficient-independent common annihilator has the exact description

$$
\bigcap_{C\in\mathcal L}\operatorname{ann}_{\Lambda V}(C)
=(\operatorname{vol}_U)+\bigoplus_{p>N-q}\Lambda^pV.
\tag{3}
$$

Here $(\operatorname{vol}_U)=\operatorname{vol}_U\wedge\Lambda W$, with $\operatorname{vol}_U=1$ if $U=0$.

Indeed, multiplication by a fixed monomial $e_I$ sends distinct monomials disjoint from $I$ to distinct monomials. Hence the common annihilator is spanned by those $e_J$ for which every allowed $q$-set $I$ meets $J$. The complement of $J$ contains an allowed $q$-set exactly when it has at least $q$ elements and contains a $U$ index. Failure of these two conditions says respectively $|J|>N-q$ or $J\supset U$, proving (3).

For balanced parameters and $p<r$, neither alternative is possible: $p<r$ excludes $J\supset U$, and $N-p\ge q+1$ whenever there is such a $p$. This proves (1). In particular, the prescribed decomposable cycle $\operatorname{vol}_U$ is the first possible common annihilator in this family. Formula (3) concerns cycles, not their survival modulo incoming boundaries.

## Linear coefficient

A coefficient-degree-one element can be written as $A=\sum_{I\in\mathcal A}x_IT(e_I)$ for a linear map $T:\mathcal L\to\Lambda^pV$. Its cycle equation polarizes to

$$
e_I\wedge T(e_{I'})+e_{I'}\wedge T(e_I)=0
\qquad(I,I'\in\mathcal A).
\tag{4}
$$

Assume throughout this section that $p<r$. The case $r=0$ has no such degree. In the remaining cases,

$$
N-p\ge q+1,
\qquad
\dim W\ge q-1.
\tag{5}
$$

We first prove that every monomial appearing in $T(e_I)$ contains $I$. Suppose instead that the coefficient of $e_J$ is nonzero and $Q=I\setminus J$ is nonempty. For an allowed $q$-set $I'$ disjoint from $J$, the coefficient of $e_{I'\cup J}$ in the second term of (4) isolates this nonzero coefficient. If $I'$ omits an index in $Q$, the first term cannot contain $e_{I'\cup J}$, since it contains all of $I$. Consequently every allowed $q$-set disjoint from $J$ would have to contain $Q$.

The intersection of all allowed $q$-sets in $V\setminus J$ is empty when $U\setminus J$ has at least two indices, and is the singleton $\{u\}$ when $U\setminus J=\{u\}$. To see this, (5) allows omission of any specified index while retaining $q$ indices; one can retain a $U$ index unless the omitted index is the unique available $U$ index. Since $p<r$, at least one $U$ index is outside $J$.

Thus the only configuration not already contradicted is

$$
p=r-1,
\qquad J=U\setminus\{u\},
\qquad Q=\{u\},
\qquad I=\{u\}\cup K,
\quad K\subset U\setminus\{u\},\quad |K|=q-1.
\tag{6}
$$

Choose a $(q-1)$-set $L$ of $W$ indices and put $I'=\{u\}\cup L$. In the coefficient of $e_{I'\cup J}$ in (4), the only possible contribution from the first term comes from the monomial

$$
J'=(J\setminus K)\cup L
$$

in $T(e_{I'})$. But $U\setminus J'=\{u\}\cup K$ has $q\ge3$ indices, so the preceding argument already proved that this coefficient is zero. The second term remains nonzero, a contradiction. This removes (6).

We have proved that $I\subset J$ for every monomial in $T(e_I)$. For $p<q$ this forces $T=0$. Otherwise write uniquely

$$
T(e_I)=e_I\wedge\beta_I,
\qquad
\beta_I=\sum_{\substack{|P|=p-q\\P\cap I=\varnothing}}b_{I,P}e_P.
\tag{7}
$$

For disjoint allowed $q$-sets $I,I'$, oddness of $q$ turns (4) into

$$
e_I\wedge e_{I'}\wedge(\beta_{I'}-\beta_I)=0.
\tag{8}
$$

Fix a $(p-q)$-set $P$. Equation (8) says that $b_{I,P}=b_{I',P}$ whenever $I,I'$ are disjoint, avoid $P$, and meet $U$. The next graph argument shows that these coefficients are all equal.

## Restricted disjointness graph

Let $X$ be a finite set and $D\subset X$ satisfy

$$
|X|\ge2q+1,
\qquad |D|\ge q+1,
\qquad q\ge2.
$$

The graph on $q$-subsets of $X$ meeting $D$, with an edge between disjoint subsets, is connected.

First consider the graph whose edges replace one index at a time while preserving intersection with $D$. It is connected: each vertex can be moved to a fixed $q$-subset of $D$ through such replacements. An adjacent pair $I,I'$ has a common neighbor in the disjointness graph whenever $D$ is not contained in $I\cup I'$: choose a $D$ index outside their union and extend it to a $q$-subset outside that union, using $|X|\ge2q+1$.

The only exceptional replacement edge has $|D|=q+1$ and $I\cup I'=D$. Write $I=D\setminus\{a\}$ and $I'=D\setminus\{b\}$ with $a\ne b$. Choose $c\in D\setminus\{a,b\}$ and $x\in X\setminus D$. Replace this edge by the three replacement edges

$$
I,\quad (I\setminus\{c\})\cup\{x\},
\quad (I'\setminus\{c\})\cup\{x\},\quad I'.
$$

Each successive union omits an index of $D$, so each has the common disjoint neighbor just constructed. Every replacement path therefore induces a path in the disjointness graph.

Apply the lemma with $X=V\setminus P$ and $D=U\setminus P$. Here

$$
|D|\ge r-(p-q)\ge q+1,
\qquad |X|=N-p+q\ge2q+1.
$$

Thus $b_{I,P}$ is independent of $I$ among all allowed $I$ avoiding $P$. Denote it by $b_P$ and put $\beta=\sum_P b_Pe_P$. Equation (7) gives $T(e_I)=e_I\wedge\beta$ for every allowed $I$, hence

$$
A=\mathcal C\wedge\beta.
$$

Conversely every such element is a cycle because $\mathcal C^2=0$. This proves (2), including the actual incoming image. The preimage $\beta$ is unique: a difference lies in the common annihilator (3) in degree $p-q<r$, where that annihilator is zero.

## Scope

This exact result excludes constant or linear universal constructions of a nonboundary below $r$, including all universal syzygies arising from a linear map of the coefficient tensor. It preserves the full balanced ideal family and permits every positive $U$ degree. It does not restrict $\mathcal C$ to the first Koszul page or assume independence of transferred maps.

A class over $\operatorname{Frac}(S)$ can be represented after clearing denominators by a polynomial cycle of arbitrarily high coefficient degree. Equations (1) and (2) therefore leave the generic cohomology question open. In particular, they do not establish that $[\operatorname{vol}_U]$ survives generically, do not prove $b(C)=r$, and do not enlarge the accepted RC range.
