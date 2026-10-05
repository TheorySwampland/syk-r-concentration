# Quadratic Lefschetz inheritance and quintic concentration in dimensions 24 and 25

Date: 2026-10-01. Author: `/root/generator_gap`.
Status: complete analytic proof, author-frozen for fresh independent audit.
The proof was found here and independently rediscovered by
`/root/algebraic_models` before either read the other's derivation.
Root and betti gave preliminary conceptual checks; the final source is
assigned to an uninvolved reviewer. No numerical rank probe, custom
skill, remote action, or modification of earlier records was used.

Work over C. All cohomology below is actual principal exterior
cohomology. A strong quintic on N=2m+3 variables has cohomology
supported in degrees m,...,m+3. Fix a quadratic L of maximal rank
N-1. We say it has bottom quadratic injectivity when

    L:H_D^m -> H_D^(m+2) is injective.                 (1)

The new inheritance statement is conditional ONLY on the separate
existence of the next strong dimension. Applying it to the already
proved strong dimensions 5,9,13,17,21 makes (1) true for generic
moving strong D in dimension 21. It then proves GCW and RC in
dimensions 24 and 25. It does not construct a new strong form in
dimension 25 or an all-dimensional quintic closure.

## 1. The elementary four-spectator calculation

Suppose D is strong on V, dim V=2m+3, and L_0 satisfies (1). Put

    U_i=H_D^(m+i),  (dim U_0,dim U_1,dim U_2,dim U_3)=(a,b,b,a).

Since L_0 has even degree, exterior Poincare duality identifies
L_0:U_1 -> U_3 with the transpose, up to a harmless sign, of
L_0:U_0 -> U_2. Thus it is surjective. The square L_0^2 acts as
zero on H_D because it raises degree by four, beyond the width-three
support. Choosing complements to its two images and kernels gives
the following homogeneous direct sum decomposition as a module for
the operator L_0:

- a two-term chains in degrees (m,m+2);
- a two-term chains in degrees (m+1,m+3);
- b-a one-term chains in degree m+1;
- b-a one-term chains in degree m+2.

Each two-term arrow can be normalized to send its first basis
vector to its second. This decomposition uses only (1), duality,
and the support; it is not a claim about the full exterior module.

Let X be a four-dimensional spectator space with a nondegenerate
quadratic omega, so omega^2 is a nonzero volume. On

    H_D tensor Lambda X

consider the actual operator L=L_0+omega. It is injective in the
two degrees

    L:(H_D tensor Lambda X)^(m+2)
                         -> (H_D tensor Lambda X)^(m+4). (2)

Here is a direct check on all four old chain types, avoiding any
assumption of Lefschetz on the principal cohomology beyond (1).

For an old chain u -> v in degrees m,m+2, the source of (2) is
u tensor Lambda^2 X plus C v, and its target is
u tensor Lambda^4 X plus v tensor Lambda^2 X. With coordinates
(alpha,c), its image is

    (omega alpha, alpha+c omega).

If this vanishes, alpha=-c omega and then c omega^2=0, whence
c=alpha=0. For an old chain in degrees m+1,m+3, the source is
u tensor X, and the image of u tensor x has components
u tensor omega x and v tensor x, so is injective. A singleton
in degree m+1 contributes omega:X -> Lambda^3 X, an isomorphism.
A singleton in degree m+2 contributes omega:C -> Lambda^2 X,
which is injective. These exhaust the source. Both L_0 and omega
are even, so the tensor sum has no hidden super sign.

## 2. The weighted cone makes the property open off the strong locus

Regard the same D as a quintic on W=V direct-sum X, with the four
new variables absent from its coefficients. Its cohomology is
exactly H_D tensor Lambda X, supported from degree m onward.
The spectator form on W need not be strong. To express (2) by a
cohomology-vanishing condition in the FULL coefficient space on W,
introduce a formal odd generator eta of assigned degree three.
On the finite weighted exterior algebra

    Lambda W direct-sum eta Lambda W

take the multiplication differential

    delta_{D'}=D'+eta L,        deg(delta)=5,             (3)

where D' ranges over every actual quintic on W and L=L_0+omega
is fixed. This squares to zero: D' and eta are odd, L is even,
D'^2=eta^2=0. Its cone exact sequence in weighted degree p is

    0 -> coker[L:H_(D')^(p-5) -> H_(D')^(p-3)]
      -> H_delta^p
      -> ker[L:H_(D')^p -> H_(D')^(p+2)] -> 0.          (4)

This is the ordinary short exact sequence of the eta summand
and quotient, with its displayed degree shift; it does not
introduce an additional degree-one physical variable.

At the spectator coefficient D'=D and p=m+2, the cokernel in
(4) is zero: its target H_D^(m-1) and source H_D^(m-3) are
both below the spectator cohomology bottom m. The kernel term
is zero by (2). Therefore

                 H_(delta_D)^(m+2)=0.                 (5)

The spaces of the weighted complex are fixed finite-dimensional
spaces, and its matrices depend polynomially on D'. Vanishing
of one cohomology group is Zariski-open (it is the condition
that the adjacent differential ranks sum to the dimension of
the chain space). Consequently (5) supplies a NONEMPTY OPEN
O_L in the full quintic coefficient space on W.

Suppose separately that a strong quintic exists on W, whose
dimension is 2(m+2)+3. Strongness is also a nonempty Zariski-open
condition S on the full coefficient space. The affine space of
all quintics is irreducible, so O_L intersects S. For every D'
in that intersection, the cokernel term in (4) at p=m+2 again
vanishes, now because D' is strong with bottom m+2. Thus

                 L:H_(D')^(m+2) -> H_(D')^(m+4)

is injective. This proves the inheritance proposition:

    bottom quadratic injectivity at a strong N
    + independently known strong existence at N+4
    => bottom quadratic injectivity for a generic moving
       strong form at N+4, for the fixed L_0+omega.      (6)

In particular, (6) does NOT assume the spectator form itself is
strong and does NOT attempt to infer strong existence from (5).
The two open conditions are intersected in the full coefficient
space, not in the restricted spectator family.

If L_0 has maximal rank N-1, then L_0+omega has maximal rank N+3
on the (N+4)-dimensional W. Maximal-rank quadratics on an odd
dimensional complex space form one GL orbit. Therefore each
nonempty-open conclusion holds for any prescribed maximal-rank
quadratic, after a change of coordinates. No simultaneous
assertion for every quadratic at one fixed D is made.

## 3. The base and the already proved strong chain

For a nonzero volume quintic D on five variables,

    H_D=Lambda^1 V direct-sum ... direct-sum Lambda^4 V.

Write V=H direct-sum Ce, dim H=4, and choose a nondegenerate
quadratic L_5 on H. Then L_5:Lambda^1 V -> Lambda^3 V is
injective: on H it is the ordinary four-dimensional symplectic
isomorphism Lambda^1 H -> Lambda^3 H, and on Ce it sends e
to the nonzero element e L_5 in the distinct e summand. Thus
(1) holds at the strong volume-five base.

Strong quintics in dimensions 9,13,17,21 already exist by the
independently accepted sources listed below. Repeated application
of (6), adjoining a four-dimensional Darboux block to the fixed
quadratic each time, therefore gives nonempty full coefficient
opens with both strongness and bottom quadratic injectivity at

    N=5,9,13,17,21.

At N=21 the resulting fixed rank-twenty L satisfies, for generic D
in a nonempty strong coefficient open,

                      L:H_D^9 -> H_D^11 injective.     (7)

This proof requires no relation between the successive previously
certified strong witnesses. Each old witness for the open property
may change when the two opens are intersected. Nor does it require
computing the 171875-by-278125 quadratic matrix.

## 4. Actual quintics on 24 and 25 variables

Choose D and L from (7), and adjoin three ordinary degree-one
variables x,y,z. The actual quintic

                       F=D+xyz L                      (8)

satisfies GCW on 24 variables. Indeed transfer through the old
D-complex on the three-spectator algebra. Every insertion of
xyzL has auxiliary degree three, so two insertions vanish; the
transferred differential is exactly xyz times the actual action
of L on H_D. Its only two nonzero maps are

    H_D^9  -> H_D^11 tensor Lambda^3 span(x,y,z),
    H_D^10 -> H_D^12 tensor Lambda^3 span(x,y,z).

The first is injective by (7), and the second is surjective by
Poincare duality. The old tensor support is [9,15], and precisely
its forbidden degrees 9 and 15 are thereby removed. Thus (8)
has support [10,14], the closed quintic GCW window at N=24.

Using the accepted strong21 profile

    (h9,h10,h11,h12)=(a,b,b,a)=(171875,278125,278125,171875),

the exact two transferred ranks are both a. Consequently

    P_F(t)=t^10 (621875+1628125 t+2012500 t^2
                             +1628125 t^3+621875 t^4). (9)

One further spectator multiplies (9) by 1+t and gives support
[10,15], the closed GCW window at N=25. Upper semicontinuity
then gives generic GCW in both full quintic coefficient spaces.
The frozen residue-index implication of GCW gives RC in these
two dimensions as well. Combined with the previously accepted
finite range, quintic GCW and RC therefore hold for every

                            5<=N<=25.                 (10)

This is an existence/open-locus proof, not an explicit displayed
coefficient list. Since all complex matrices involved are defined
over Q for fixed rational Darboux quadratics, their nonempty
vanishing and strong opens have rational points. No explicit
rational parameters are required by (10).

## 5. Exact scope and frozen inputs

The result closes N=24 and N=25 by an ordinary quadratic port,
independently of the accepted h_5(15)<=6 theorem. It does not
deduce a bound on h_9(23), construct strong25, or supply the next
strong-existence input needed to apply (6) again. In particular
N=26 and all-dimensional quintic concentration remain outside
the claim. No unproved compatibility closure is used.

The accepted strong-existence inputs, with current frozen hashes,
are:

- N=9: `q5-canonical-nine-auxiliary-form.md`, SHA256
  `ef661cbd4cc410a22ab027c075d8838d15861233566da3309e03674a4bb8db0f`.
  Its header preserves the earlier audited pre-status hash and
  the independent review `q5-canonical-nine-auxiliary-independent-review.md`.
- N=13: `q5-restricted-C9-C13.md`, SHA256
  `4e68be223ad95ea26633befdf1ebcd0cbd5d5ade4f0b760409f93aae5ded1c40`.
- N=17: `q5-restricted-C13-C17-existence.md`, SHA256
  `6473f7495ae9d9b681eb4bc723cb6cc75ae568eab284ed0a58e06f36edacfa4f`.
- N=21: `q5-so3-complete-baseline-and-strong21.md`, SHA256
  `b38205550bc6d8b15a8024e5929fc25f19465a2af423cafbf9ba52ca0bda279a`.

The separately accepted three-auxiliary equivalence is
`quintic-three-auxiliary-quadratic-port-criterion.md`, SHA256
`80c3b51b5abe2add0c578e09afd834017b9eb6eefea6b4303e107e7a79d5a23c`,
reviewed in `quintic21-three-reductions-fresh-review.md`, SHA256
`b523a4c47a8f47932988157d09196b7ac5d67ea4642cf12b1f7177764bea2fd4`.
Section 4 includes its needed specialization directly. All previous
source and review bytes remain unchanged.

