# The actual Frobenius radical and odd endpoint

Date: 2026-10-28. Status: the identifications and constraints below are proved; a uniform endpoint upper bound remains open. Independent review is pending. No new finite-instance computation or rank certificate is used.

This note isolates what the even coefficient in the [common-variable induction](mixed-induction.md) must accomplish. Its generic radical is exactly the next odd-dimensional endpoint cohomology. Thus a parity-minimal-rank assertion would impose an additional endpoint selector, which the displayed RC proposition does not require. A symplectic-power specialization converts the same radical into the radical of an explicit quadratic form on the actual quotient by $(C,B)$.

The unit [entry](../ENTRY.md) and the mixed-induction proof were read in full. The Markdown style skill is used.

## Actual coefficient family

Let $q\ge3$ be odd, $N$ even, and let $C\in E_q$, $E=\Lambda V$, be an RC witness. Put

$$
p=\frac{N-q+1}{2},\qquad A=H_C^p,
\qquad H_C^{N-p}=A^*.
$$

For $B\in E_{q-1}$ define

$$
b_B(a,a')=\operatorname{top}(Baa'),\qquad
R_B=\ker(\overline B:A\to A^*).
\tag{1}
$$

Products of cycle representatives in (1) do not depend on representatives: a product containing a changed boundary $C\gamma$ vanishes against the other cycle. The form satisfies

$$
b_B(a',a)=(-1)^p b_B(a,a').
\tag{2}
$$

No independent-matrix model is used for the linear space of forms (1).

The coefficient subspace

$$
\mathcal T_C=\{\iota_\xi C:\xi\in V^*\}\subset E_{q-1}
$$

acts trivially on all cohomology. Indeed the supercommutator identity is

$$
\iota_\xi M_C+M_C\iota_\xi=M_{\iota_\xi C}.
\tag{3}
$$

Thus (1) factors through $E_{q-1}/\mathcal T_C$. On the full odd coefficient $C+yB$, the same quotient has a literal coordinate meaning: a shear of the old variables by multiples of y changes B by an element of $\mathcal T_C$ and leaves C fixed.

## Exact endpoint identification

Add one variable y and put $F=C+yB$. The mapping cone of the even chain map $M_B$ gives, at the old bottom degree,

$$
\boxed{H_F^p\cong R_B.}
\tag{4}
$$

To see this without dropping an incoming term, the relevant cone exact sequence is

$$
\operatorname{coker}\bigl(B:H_C^{p-q}\to H_C^{p-1}\bigr)
\longrightarrow H_F^p
\longrightarrow\ker\bigl(B:H_C^p\to H_C^{p+q-1}\bigr)
\longrightarrow0.
$$

The first space is zero because $H_C^{p-1}=0$. This proves (4). Top-wedge duality identifies the opposite endpoint $H_F^{p+q}$ with $R_B^*$.

The map

$$
E_q\oplus E_{q-1}\longrightarrow
\Lambda^q(V\oplus\mathbb Cy),\qquad(C,B)\longmapsto C+yB
\tag{5}
$$

is an isomorphism of full affine coefficient spaces. Consequently, if the even-dimensional RC open is nonempty, there is a nonempty open of such C for which the generic B-radical dimension equals the generic endpoint multiplicity in the full odd coefficient space:

$$
\boxed{\min_B\dim R_B
=h_{\mathrm{gen}}^{(N+1-q)/2}(N+1,q).}
\tag{6}
$$

Here the minimum is taken for a generic fixed C in the stated open. Indeed intersect the full odd common-rank open with the pullback of the even RC open under (5). The resulting nonempty product-space open has nonempty open B-fibers for a nonempty open set of C. On each such fiber (4) identifies the ranks exactly.

Equation (6) is stronger information than merely relating a structured odd family to generic coefficients: every odd coefficient appears in (5). It also states the correct quantifier order for choosing C before B.

## Boundary of parity-minimal rank

The odd degree p in (4) is the lower endpoint of the closed odd window. Its residue index is zero. Thus RC permits its multiplicity, whereas a universal assertion $\dim R_B\le1$ would restrict that permitted multiplicity.

In fact that assertion is false without an exception. The already cited [Lundqvist–Nicklasson Proposition 4.4](https://arxiv.org/html/1803.03563v1#S4) gives generic endpoint cohomology dimension three for cubic forms on nine variables. Together with (6), the generic even base on eight variables has $\dim R_B=3$ for generic B. This is the published endpoint exception already listed in the unit input, not a new instance computation. It is compatible with RC and shows why parity alone cannot supply the desired corank bound.

The weaker corank threshold proposed in the ongoing column branch still needs an actual endpoint theorem. The common-variable rank problem is not resolved by knowing that B has maximal rank inside its own coefficient family: the maximum can retain an allowed odd endpoint.

## Product constraint at maximal coefficient rank

Fix C and choose B where (1) has its maximum rank as B varies over its full actual coefficient space. Then

$$
\boxed{aa'=0\text{ literally in }E_{2p}
\quad\text{for all }a,a'\in R_B.}
\tag{7}
$$

For a proof, choose a complement to $R_B$ on which $b_B$ is nondegenerate. For any coefficient direction $B'$, the lower-right Schur block of $b_B+t b_{B'}$ has first coefficient $b_{B'}|_{R_B\times R_B}$. Maximality of the original rank forces that coefficient to vanish. Thus

$$
\operatorname{top}(B'aa')=0\qquad(B'\in E_{q-1}).
$$

Since $2p+q-1=N$, the exterior pairing between $E_{2p}$ and $E_{q-1}$ is perfect, proving (7). The argument uses the same actual coefficient family and its full normal equation.

This condition is necessary, but a zero-product subspace by itself is not a contradiction. In particular, it supplies no upper bound on $\dim R_B$ without further structure of the actual cohomology.

## The common radical measures top generation

Let

$$
P_0=\bigcap_{B\in E_{q-1}}R_B,
\qquad U_A=E_{q-1}A\subseteq H_C^{N-p}=A^*.
$$

The perfect top pairing gives the exact identifications

$$
\boxed{P_0=U_A^\perp,\qquad
P_0^*\cong H_C^{N-p}/U_A.}
\tag{7a}
$$

In particular,

$$
\dim P_0=\dim A-\dim(E_{q-1}A).
$$

Thus vanishing of the common radical is equivalent to generation of the top cohomology by the bottom piece. It is weaker than generation of every intermediate degree by A, but it is not a consequence of perfect pairing alone.

If H is generated by its bottom two degrees $A$ and $J=H_C^{p+1}$, then

$$
H_C^{N-p}=E_{q-1}A+E_{q-2}J.
$$

Consequently the entire D family acts faithfully on $P_0$: if $Da=0$ for every $D\in E_{q-2}$ and $a\in P_0$, then a annihilates both summands of the top space and is zero. Equation (7a) therefore isolates the fixed part of every B-radical as an exact top-generation defect, with its actual D repair still required. This supports a stratified column criterion but does not bound $\dim P_0$ generically.

## Symplectic-power Schur form

Write $q=2s+1$, $N=2(p+s)$, choose a symplectic two-form $\omega$, and specialize

$$
B=\omega^s.
$$

Boolean or exterior symplectic Lefschetz theory gives the actual isomorphism

$$
M_B:E_p\xrightarrow{\sim}E_{N-p}=E_{p+q-1}.
\tag{8}
$$

Define the quadratic coefficient operator

$$
S_C=M_C M_B^{-1}M_C:
E_{p-1}\longrightarrow E_{p+q}=E_{N-p+1}.
\tag{9}
$$

It annihilates $(C,B)_{p-1}$: on $C\eta$ the first C vanishes, and on $B\gamma$ one has $B^{-1}CB\gamma=C\gamma$, followed by $C^2\gamma=0$. Its top pairing is $(-1)^p$-symmetric. Indeed

$$
\operatorname{top}(\alpha S_C\beta)
=(-1)^{p-1}\operatorname{top}((C\alpha)B^{-1}(C\beta)),
$$

and the inverse B-pairing on $E_{N-p}$ has symmetry $(-1)^p$.

Thus (9) induces a form $s_C$ on the actual quotient

$$
Q_C=(E/(C,B))_{p-1}.
$$

**Theorem.** If $H_C^{p-1}=0$, then

$$
\boxed{\operatorname{rad}s_C\xrightarrow{\sim}R_B,
\qquad[\beta]\longmapsto[B^{-1}C\beta].}
\tag{10}
$$

If $S_C\beta=0$, the displayed image is a C-cycle and its B-multiple is a C-boundary, so the map is defined. Changing $\beta$ by $(C,B)_{p-1}$ changes that cycle by a boundary. Conversely, a class $[a]\in R_B$ satisfies $Ba=C\beta$ for some $\beta\in E_{p-1}$, and its cycle equation gives $S_C\beta=0$.

Finally, if $B^{-1}C\beta=C\gamma$, then $C(\beta-B\gamma)=0$. The lower-gap hypothesis gives $\beta-B\gamma=C\eta$, so $[\beta]=0$ in $Q_C$. This proves injectivity and (10).

The quotient in (10) depends on the same C that occurs twice in (9). Replacing $s_C$ by a generic form of its symmetry type would discard the problem. Nevertheless, a uniform actual rank theorem for (9) would give a valid sufficient witness family for the B step.

When C has the whole lower gap below p, write $r_j=\operatorname{rank}(C:E_j\to E_{j+q})$, with negative degrees zero. The denominator dimension is

$$
\dim(C,B)_{p-1}=r_{p-q-1}+r_{p-q},
$$

and therefore

$$
\boxed{\dim R_B
=\dim\ker S_C-r_{p-q-1}-r_{p-q}.}
\tag{11}
$$

For the denominator formula, $BE_{p-q}\cap CE_{p-q-1}=BC E_{p-2q}$: multiply an intersection equation by C, use (8), then use the lower gap in degree $p-q$. Taking dimensions and applying exactness there gives the stated expression.

## Remaining actual obligation

The full common-variable column can succeed even when the B-radical exceeds parity minimum. The additional D action must inject that actual radical, and the next seed's generation condition must also be retained. The results above identify the B-radical with a full odd endpoint and supply the exact symplectic Schur form and zero-product constraint; they do not prove a sufficient upper bound on that endpoint or injectivity of the mixed column.

An effective continuation must either bound the actual odd endpoint, control D on its radical without such a bound, or prove rank for the actual quotient form (9). The published cubic exception rules out a blanket corank-one shortcut, while the specified RC proposition itself remains unresolved.
