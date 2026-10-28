# Actual constraints on the complete Pfaffian family

Date: 2026-10-28. Status: the polynomial square-zero identities, incoming injection, and restricted-source exactness below have complete algebraic proofs; independent review is pending. No obstruction to the entire actual family, and no full first-wall exactness theorem, is claimed.

The unit [entry](../ENTRY.md) was reread in full. This note retains every Pfaffian normal component, uses actual even two-forms on W, and does not tensor scalar homology across a nonflat specialization. It is separate from the derived-transfer investigation. No finite parameter rank calculation or independent audit is used.

## Family and notation

Let $q=2h+1\ge3$, let $\dim U=q$, and let $\dim W=2q+3$. Choose a basis of U and its volume $\omega_U$. For arbitrary actual two-forms $\beta_{ij}\in\Lambda^2W$, put

$$
\Omega=\sum_{i<j}\beta_{ij}\,\iota_{u_j^*}\iota_{u_i^*},
\qquad
P_k=\frac{1}{k!}\Omega^k\omega_U,
\qquad0\le k\le h.
$$

Then

$$
P_k\in\Lambda^{q-2k}U\otimes\Lambda^{2k}W,
\qquad
\Psi=\sum_{k=0}^hP_k,
\qquad C=\eta+\Psi,
\tag{1}
$$

where $\eta\in\Lambda^qW$ is independently variable. Every summand has physical degree q. The parameters of the actual two-forms are ordinary independent scalar coefficients; their values are even elements of the exterior algebra.

## Pairwise Pfaffian identity survives specialization

**Proposition.** For every actual choice of the two-forms,

$$
\boxed{P_kP_l=0\qquad(0\le k,l\le h).}
\tag{2}
$$

In particular, the full one-parameter family $\Psi(t)=\sum_k t^kP_k$ satisfies

$$
\Psi(t)\Psi(s)=0
\quad\text{for arbitrary }t,s.
\tag{3}
$$

**Proof.** First replace the entries by independent scalar variables and pass to their fraction field. A generic odd skew matrix has rank $q-1$ and is congruent to h nondegenerate two-dimensional blocks and one zero direction. In a corresponding U basis,

$$
\Psi=e\prod_{a=1}^h(v_aw_a+b_a),
$$

up to a nonzero overall scalar. Every homogeneous U-degree component has the same exterior factor e, so all pairwise products vanish. Change of U basis preserves these homogeneous components. Hence (2) holds over the scalar fraction field and therefore as a polynomial identity over the scalar polynomial ring, whose exterior modules are free.

Now substitute $b_{ij}\mapsto\beta_{ij}$. The even exterior elements commute, so this is a ring homomorphism into $\Lambda^{\mathrm{even}}W$ and preserves the polynomial identity. No assertion about flatness or about commuting homology with specialization is used. $\square$

The fraction-field factor e in this proof need not specialize to an actual common vector factor. Only the polynomial identities (2) are transferred. They are valid for the complete Pfaffian family even when no fixed U line divides its actual coefficients.

Equation (2) is stronger than the automatic square-zero identity of one odd form. It also illustrates the limitation of this candidate obstruction: for the full coefficient,

$$
C P_k=\eta P_k,
\tag{4}
$$

which does not vanish merely because the Pfaffian components annihilate one another.

## Exact incoming rank

For every $\eta\ne0$ and every choice of the actual two-forms,

$$
\boxed{C\wedge-:V\longrightarrow\Lambda^{q+1}V
\text{ is injective}.}
\tag{5}
$$

Write $v=v_U+v_W$. The component of $Cv$ with U degree q is $\omega_Uv_W$, forcing $v_W=0$ when $Cv=0$. All U degrees of $\Psi v_U$ are even, whereas $\eta v_U$ has U degree one. Thus the U-degree-one component then forces $v_U=0$. This proves (5) without an exterior rank computation.

Every proposed off-window class in this family must therefore survive an incoming space of exactly $3q+3$ dimensions. There is no vector annihilator reducing that denominator.

## A uniform actual witness for component separation

There is a nonempty Zariski-open subset of the actual coefficient parameter space on which

$$
\boxed{
v\longmapsto\eta P_kv
\text{ is injective on }V
\quad(1\le k\le h),}
\tag{6}
$$

and $w\mapsto\eta P_0w$ is injective on W. The latter map vanishes on U because $P_0=\omega_U$.

Here is one uniform symbolic witness for all the maps simultaneously. Split

$$
W=X\oplus T,\qquad \dim X=q,\quad\dim T=q+3,
$$

choose a basis $x_1,\ldots,x_q$ of X, and set

$$
\beta_{ij}=x_ix_j\qquad(i<j).
\tag{7}
$$

Every Pfaffian on an index set I of size $2k$ is

$$
\operatorname{Pf}(\beta_I)=(2k-1)!!\,x_I.
\tag{8}
$$

Indeed, the permutation sign in each matching term cancels the exterior reordering sign, leaving the number of perfect matchings. Consequently, with the consistent complement signs,

$$
P_k=(2k-1)!!
\sum_{|I|=2k}\epsilon_I\,u_{I^c}x_I.
\tag{9}
$$

Choose $\eta\in\Lambda^qT$ having no vector annihilator in T. Such a choice exists uniformly. Under a volume duality on the even-dimensional space T, it is equivalent to a three-form $\vartheta\in\Lambda^3T^*$ whose contraction map on T is injective. Write
$T=\mathbb Ca\oplus\mathbb Cb\oplus T_0$, where $\dim T_0=q+1\ge4$, choose a nondegenerate $\sigma\in\Lambda^2T_0^*$ and an independent $\tau\in\Lambda^2T_0^*$, and take

$$
\vartheta=a^*\sigma+b^*\tau.
\tag{10}
$$

The component in $\Lambda^2T_0^*$ forces the a and b coordinates of any contraction-kernel vector to vanish; the $a^*T_0^*$ component then forces its $T_0$ coordinate to vanish by nondegeneracy of $\sigma$.

For (6), first take $v\in U$. The independent $x_I$ coefficients in (9), even after multiplication by the nonzero T-form $\eta$, show that $\eta P_kv=0$ requires

$$
u_{I^c}v=0\quad\text{for every }|I|=2k.
$$

For $k\ge1$, the intersection of these coordinate subspaces $\operatorname{span}\{u_i:i\notin I\}$ is zero. Hence $v=0$.

For $v=v_X+v_T\in W$, the two pieces have different X degrees and separate. The $v_T$ part vanishes only when $\eta v_T=0$, so $v_T=0$. The $v_X$ part requires $x_Iv_X=0$ for every I of size $2k$. Because $2k<q$, the intersection of the corresponding coordinate subspaces of X is again zero, forcing $v_X=0$. U and W inputs themselves have different U parity in the output and cannot cancel.

The same reasoning at k zero proves the asserted injection on W. Thus all the maps have the required rank at this uniform actual exterior coefficient. Their maximal-rank conditions are open, so their common nonempty open exists in the full actual parameter space. The witness is a symbolic construction for arbitrary odd q, not a finite list of exterior instances.

## Exactness on the natural Pfaffian-generated source

Define the actual source subspace

$$
\mathsf T=\eta V+\sum_{k=0}^hP_kV
\subseteq\Lambda^{q+1}V.
$$

**Theorem.** On the common nonempty open from (6),

$$
\boxed{
\ker(C\wedge-|_{\mathsf T})=CV.}
\tag{11}
$$

**Proof.** Write a vector in this source as

$$
\alpha=\eta v+\sum_{k=0}^hP_kv_k.
$$

Using oddness and (2), its cycle equation is exactly

$$
0=C\alpha
=\eta\sum_{k=0}^hP_k(v_k-v).
\tag{12}
$$

The U degree of $P_k(v_k-v)_U$ is $q-2k+1$, which is even, while that of $P_k(v_k-v)_W$ is $q-2k$, which is odd. These degrees are distinct for every k and for the two types of input. Each component of (12) therefore vanishes separately.

For $k\ge1$, (6) gives $v_k=v$. For k zero, it gives $(v_0)_W=v_W$, while the U difference contributes zero already to $P_0v_0$. Consequently

$$
\alpha=\eta v+\sum_{k=0}^hP_kv=Cv.
$$

The reverse containment is $C^2=0$. $\square$

The result allows arbitrary dependence of the coefficients $v,v_k$ on the actual parameters. In particular, if a polynomial cycle is presented as $\eta v+\sum P_kv_k$ with polynomial vector coefficients, the equalities forced over the parameter fraction field are polynomial identities, and the primitive in (11) is the original polynomial vector v. No coefficient-degree cutoff is used.

Thus the pairwise Pfaffian identities do not create an extra first-wall class from arbitrary combinations of the natural component-vector products. This includes candidates obtained by separating the homogeneous normal pieces of incoming vectors. It does not claim that all cycles in $\Lambda^{q+1}V$ admit such a presentation.

## Remaining whole-family question

The completed [scalar Pfaffian theorem](pfaffian-normal-family.md) concerns homology over independent scalar entries. Its Cohen–Macaulay structure alone does not supply the physical specialized homology, and the polynomial identities (2) do not repair that base-change gap.

The present work obtains an exact constraint on the entire actual family and eliminates a natural all-degree candidate cycle module, but finds no surviving class outside that module. A uniform obstruction would still require a cycle elsewhere in $\Lambda^{q+1}V$, together with a proof that it lies outside the exactly known incoming image (5). Conversely, vanishing would require controlling those remaining source directions and the specialization extension data.

Only the actual family tangent directions may be used in any parameter-differentiation argument: $\Lambda^qW$ variations of $\eta$ and the correlated directions

$$
\delta\beta_{ij}\wedge\iota_{u_j^*}\iota_{u_i^*}\Psi.
$$

Genericity inside this restricted family is not a proof that it meets the generic-rank stratum of the full coefficient space. No full-C annihilator theorem or generator bound is imported here without such a bridge.
