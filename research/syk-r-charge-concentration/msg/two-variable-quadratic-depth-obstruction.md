# The quadratic cone advances support but loses the required depth

Date: 2026-10-06. Author: Lacia, `/root/upstream_map/linear_auxiliary_scope`. Status: analytic contributor result, awaiting fresh whole-source review. The parent proposed testing an extended quadratic-depth invariant for induction in even auxiliary dimension. The author and contributor `cone_extension` derived the maximal-string failure; the author derived the general same-restriction correction test and cubic example, and the contributor independently checked both. Neither contributor is an uninvolved reviewer. No numerical trial, rank certificate, aggregate edit, or earlier source edit was performed.

## Conditional support advance

Let $M=R_r\otimes\Lambda X$ be a block from the [two-variable criterion](two-variable-auxiliary-induction-criterion.md), with $\dim X$ even, odd differential degree $q=2h+3$, and cohomology

$$
U=H(M,\delta),\qquad
\operatorname{supp}U\subseteq[\ell,\ell+2h+2].
$$

Set $m=h+1$, and let $Q\in M^2$ be an actual quadratic, for example $Q=t+\lambda$. Suppose

$$
Q^m:U^\ell\longrightarrow U^{\ell+2m}
\quad\text{is injective}.
\tag{1}
$$

By Frobenius duality this map is an isomorphism. The stronger proposed invariant requires every centered power

$$
Q^{m-j}:U^{\ell+j}\xrightarrow{\sim}
U^{\ell+2m-j},\qquad 0\le j\le m.
\tag{2}
$$

Adjoin $x,y$ and define

$$
\delta'=\delta+xQ^m,
\tag{3}
$$

with $y$ a free spectator. This is an allowed coefficient: when $Q=t+\lambda$, the term $t^{h+1}$ in $Q^m$ vanishes in every $R_r$ with $r\le h+1$.

The exact bottom stack of the preceding criterion is $(Q^m,0,0)$. Hence (1) proves

$$
\operatorname{supp}H(M\otimes\Lambda(x,y),\delta')
\subseteq[\ell+1,\ell+2m+1].
\tag{4}
$$

No full Lefschetz assumption beyond (1) is needed for this support advance. In particular this is a conditional support construction, not yet a repeatable depth construction.

## The natural quadratic cannot inherit the invariant

Assume $U^\ell\ne0$. The ordinary cone sequence for $\delta+xQ^m$ injects

$$
xU^\ell\hookrightarrow H^{\ell+1}(M\otimes\Lambda(x),\delta+xQ^m),
\tag{5}
$$

because its preceding source is $U^{\ell+1-q}=0$. Adjoining the free $y$ preserves this injection. For an old cycle $a$ representing a nonzero bottom class, the injected class is represented by $xa$.

For the natural enlarged quadratic $Q'=Q+xy$, one has the literal identity

$$
(Q')^m(xa)=xQ^m a=\delta'a.
\tag{6}
$$

Thus its critical power kills every class in the nonzero space (5). The first map required by the new version of (2),

$$
(Q')^m:H^{\ell+1}_{\delta'}\longrightarrow
H^{\ell+2m+1}_{\delta'},
$$

is not injective. This failure holds whenever the old bottom is nonzero, even when the old coefficient satisfies the entire invariant (2).

The computation is at chain level and retains incoming boundaries. It needs neither a model over $\mathbb C[Q]$ nor any choice of homotopy. In particular it does not confuse $xQ^m a$, which is now a boundary, with a nonzero endpoint class.

For comparison, on a maximal old $Q$-string of length $m+1$ starting at $\ell$, the cone removes the differential pair $1\mapsto xQ^m$ and its $y$-multiple. Its surviving $x$-string starts at $\ell+1$ and has length $m$, while its surviving $yQ$-string starts at $\ell+3$ and also has length $m$. Their centers are the old center $\ell+m$ and $\ell+m+2$, respectively. Neither is centered at the required new center $\ell+m+1$. This is the primitive-string form of (6), not an additional assumption in its proof.

## Necessary condition for every quadratic correction

Allow any quadratic restricting to the same old $Q$:

$$
Q''=Q+xu+yv+cxy,
\qquad u,v\in X,\quad c\in\mathbb C.
\tag{7}
$$

There are no other new terms of total degree two. For an old bottom cycle $a$, all terms containing $x$ vanish on $xa$, so binomial expansion gives

$$
(Q'')^m(xa)
=xQ^m a+mxyQ^{m-1}va.
$$

The first summand is the boundary in (6). Consequently

$$
\boxed{(Q'')^m[xa]=m[xyQ^{m-1}va].}
\tag{8}
$$

The sign is positive with the new variables on the left: $(yv)x=xyv$. In particular, if $\mu_v[a]=0$ in $U^{\ell+1}$, then (8) vanishes. An old boundary $va=\delta b$ gives the new boundary $xyQ^{m-1}va=\delta'(xyQ^{m-1}b)$.

Therefore a necessary condition for any same-restriction quadratic correction to satisfy the new critical depth is

$$
\mu_v:U^\ell\longrightarrow U^{\ell+1}
\quad\text{injective for some actual }v\in X.
\tag{9}
$$

This is only necessary; it is not asserted sufficient. The archived quintic two-spectator analysis already shows that every linear multiplier has a bottom kernel for its GCW36 input. Equation (8) explains the analogous obstruction for the present cone family without assuming that archived parameter or its parity calculation.

## A complete old-depth example with no corrected inheritance

Take $q=3$, $r=1$, and $X=A\oplus B$, where $A,B$ have dimension three. Choose bases $a_i,b_i$, and put

$$
\delta=a_1a_2a_3+b_1b_2b_3,
\qquad Q=\sum_{i=1}^3a_ib_i.
\tag{10}
$$

Each volume complex has cohomology only in degrees one and two, so Künneth gives

$$
\operatorname{supp}U=[2,4],\qquad
U^2=A\otimes B,\qquad
U^4=\Lambda^2A\otimes\Lambda^2B.
$$

Multiplication by $Q$ gives an isomorphism $U^2\to U^4$. One elementary check uses the volume identifications of the two second exterior powers with dual three-spaces. The coefficient array $P=(p_{ij})$ of a cross form maps, up to harmless orientation signs, to

$$
P\longmapsto\operatorname{tr}(P)I-P^{\mathsf T}.
$$

If this is zero, then $P^{\mathsf T}=\operatorname{tr}(P)I$. Taking traces gives $\operatorname{tr}(P)=3\operatorname{tr}(P)$, hence $P=0$ over $\mathbb C$. This is a symbolic wedge identity, not a numerical rank trial. Thus (2) holds completely here: for $m=1$ its only nontrivial condition is this isomorphism.

Nevertheless every old linear multiplier has a nonzero bottom kernel. Write $v=a+b$ with $a\in A,b\in B$. When both are nonzero, the nonzero class $ab\in U^2$ is killed by $v$. When only one is nonzero, wedge it with any nonzero vector from the other summand. The case $v=0$ is immediate. These degree-two cross classes have no incoming cubic boundary.

The cubic $\delta' =\delta+xQ$ with free $y$ therefore satisfies concentration on eight variables, with support in $[3,5]$, by (4). But (8)--(9) show that **no quadratic restricting to the particular old $Q$ in (10) can satisfy the full centered-depth invariant on its output**. This excludes every correction in (7), not only $Q+xy$.

The example establishes a failure of fixed-quadratic inheritance. It does not exclude a different output quadratic whose restriction is not $Q$, perturbing the old coefficient, or adding unrestricted mixed coefficients to (3).

## Scope

The proposed highest-power cone is sufficient to advance the support bound by one, but it does not preserve the same full centered-depth invariant through the natural quadratic extension. A general correction requires a new linear-action property not supplied by the old power injections; the explicit cubic example shows that property can fail even when all old centered powers are isomorphisms.

The parent is separately examining index and alternating-pairing restrictions on the invariant itself. Those conclusions are not imported here. This note establishes the conditional cone behavior and its exact inheritance obstruction without index arithmetic, numerical rank tests, or a universal nonexistence claim.
