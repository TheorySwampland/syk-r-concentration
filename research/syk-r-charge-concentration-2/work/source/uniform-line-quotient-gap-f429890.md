# A uniform line-quotient gap from two actual coefficient blocks

Date: 2026-10-18. Author: `/root`.

Status: complete construction and full coefficient-open argument. This
supplies uniform line-quotient exactness in incoming degrees, without an
RC premise in those degrees. The coefficient used to prove nonemptiness
is a direct sum, but the asserted property is an open in the unrestricted
coefficient space. It does not assert concentration of that direct sum.

## 1. Statement

Let q>=5 be odd. For every integer t with

    3<=t<=2q-1,       N>=2q+2t+4,

there is a nonempty Zariski open of beta in Lambda^q C^N such that
simultaneously for every line L in C^N,

    H_(beta mod L)^j(C^N/L)=0 for every j<=t.             (1)

All homology here has its actual incoming image. The open is chosen
before the line L. In particular, if

    2q+1<=p<=3q,       N>=2p+q,

then (1) holds with t=p-q-1, since 2q+2t+4=2p+2<=N.
This is precisely the degree of the line-space multiplier in the
[quotient-valued star argument](first-incoming-quotient-koszul-star-rank.md).

A slightly sharper estimate for t=q is N>=4q+2, proved in Section 5.
Section 6 also proves, for every 5<=t<=3q-4, the alternative bound

    N>=2t+3q+2.

Consequently the line-quotient incoming gap is available at every
wall N>=2p+q with 2q+1<=p<=4q-3. These are exactness statements
for line quotients, not yet the higher-degree coefficient-rank theorem.

## 2. A smaller coefficient with injection on every line quotient

For each 1<=k<=q-1, set

    n=q+2k+2,       dim V=n+1.

There is a nonempty open of B in Lambda^q V such that, for every line
L in V, B mod L is injective on Lambda^k(V/L). It is consequently
injective in every degree between zero and k.

We use the accepted actual multiplication-rank-stratum estimate
recorded in Section 1 of
[the secondary-syzygy note](../counterexample-geometry/remaining-generators-secondary-syzygies.md):
for a nonzero a in Lambda^k C^n with r=rank(a:Lambda^q->Lambda^(q+k)),

    dim_aff{a:rank(a)=r}<=theta(n,k) r,
    theta(n,k)=binom(n,k)[1/binom(n,q)+1/binom(n,q+k)],
    r>=binom(n-k,q).                                    (2)

Projectivizing the rank strata and taking the incidence Ba=0 gives
for the bad coefficient locus Z_n,k

    codim Z_n,k >= ceil((1-theta(n,k)) binom(n-k,q))+1.  (3)

No matrix entries in this estimate are varied independently.

We now bound (2) at n=q+2k+2. Its two summands are

    a_k=q!(2k+2)!/[k!(q+k+2)!],
    b_k=(k+1)(k+2)/[(q+k+1)(q+k+2)].                    (4)

The second increases with k. The ratio of consecutive first summands is

    a_(k+1)/a_k=(2k+3)(2k+4)/[(k+1)(q+k+3)].            (5)

The difference of numerator and denominator in (5) is
3k^2+(10-q)k+9-q. For q<=9 it is positive at every k>=0.
For q>=10 its two real roots have opposite signs, so the sequence
first decreases and then increases. Thus its maximum on 1<=k<=q-1
is at an endpoint. Since

    a_1=24/[(q+1)(q+2)(q+3)]<=q/(2q+1)=a_(q-1),

we obtain

    theta(n,k)<=q/(2q+1)+(q+1)/[2(2q+1)]
                 =(3q+1)/(4q+2).

Put kappa=(q+1)/(4q+2). Since n<=3q and
binom(n-k,q)=binom(q+k+2,k+2)>=binom(q+3,3), we have

    kappa binom(n-k,q)>n.                               (6)

At q=5, the lower bound is (6/22)*56=168/11>15>=n.
For odd q>=7, use kappa>1/4 and binom(q+3,3)/4>3q;
the latter is equivalent to (q+1)(q+2)(q+3)>72q, true at
q=7 and increasing thereafter after division by q.

For a fixed L the restriction of coefficient spaces is surjective,
so (3) and (6) give bad codimension strictly larger than n=dim P(V).
The projective incidence over all lines is therefore proper. Its
complement is the desired simultaneous injection open. This argument
is a new application of the accepted estimate (2), not a replay of
its proof or of a finite rank certificate.

The same B is injective in degree k on V itself: a hypothetical
nonzero kernel form remains nonzero on some line quotient. Lower
injections follow by extending a nonzero exterior form to degree k.
Thus its actual cohomology, and that of every line quotient, vanish
in degrees below k+1. These degrees are below q, so no incoming is
present at this particular seed stage.

## 3. Two blocks and every possible line

Choose integers k1,k2 with

    1<=k_i<=q-1,       k1+k2=t-1.

Such a choice exists exactly in the asserted range 3<=t<=2q-1.
Take spaces V_i of dimensions q+2k_i+3 and coefficients B_i
from Section 2. On V=V1 direct_sum V2 set

    beta=B1+B2,       dim V=2q+2t+4.                    (7)

Both original coefficient complexes and each of their line quotients
have bottom homology degree at least k_i+1.

First let L lie in V1. Then beta mod L is the direct sum of B1 mod L
and B2. Kunneth makes its bottom homology degree at least
(k1+1)+(k2+1)=t+1. The same applies when L lies in V2.

If L has nonzero projections to both blocks, choose vectors v_i in V_i
with L=C(v1+v2). After choosing complements to C v_i,

    V/L=(V1/C v1) direct_sum (V2/C v2) direct_sum C w.

In this splitting the actual projected coefficient has the form

    beta mod L=b1+b2+w gamma,                           (8)

where b_i=B_i mod C v_i and gamma has degree q-1. The cohomology
of b1+b2 starts at degree t+1 by Kunneth.

Adding one variable to an odd coefficient never lowers its bottom
homology degree. Indeed for d=b+w gamma, the short exact sequence
of actual complexes

    0 -> w Lambda U -> Lambda(U direct_sum C w)
      -> Lambda U ->0

has end terms the b-complex shifted in ordinary degree by one and
zero. Its long exact sequence identifies H_d^j between a quotient
of H_b^(j-1) and a subspace of H_b^j. Both are zero when j<t+1.
This argument includes every incoming boundary even when j>=q.
Applying it to (8) proves (1) for all remaining lines.

If N is larger, add spectator variables. Lines contained in V are
handled by the same decomposition followed by spectators. A line
with a nonzero spectator component leaves V embedded in the quotient,
where beta is still B1+B2 with spectators. Kunneth again gives (1).
Thus one actual coefficient has the simultaneous property for every
N in the stated range.

## 4. The property extends to a nonempty unrestricted open

Over Lambda^q C^N times P(C^N), exterior powers of the universal
quotient carry the actual complex defined by beta mod L. At each
fixed degree j its homology dimension is upper semicontinuous:

    dim H^j=binom(N-1,j)-rank(d at j)-rank(d at j-q).

The rank sum is the rank of a block diagonal matrix of the two
actual maps. Their composition is zero because q is odd.
Consequently H^j!=0 is a closed incidence condition. There are
only finitely many degrees j<=t, and projection along P(C^N)
is proper. The union of their bad images is closed in the full
coefficient space. Section 3 gives a point outside it, so its
complement is the nonempty open claimed in Section 1.

No assertion is made that the block-sum coefficient is on a full
RC open. Its low uniform gap is the only feature used for this
nonemptiness argument, and the open can subsequently be intersected
with independently available full coefficient-space opens.

## 5. A sharper balanced seed at t=q

Write q=2h+1, h>=2. For degree h one may take the smaller quotient
dimension n=2q=4h+2, hence a seed V_i of dimension 2q+1. In (2),

    theta(2q,h)=a_h+(h+1)/(3h+2),
    a_h=(2h+1)!^2/[h!(3h+2)!].

Here a_2=5/28 and

    a_(h+1)/a_h=4(2h+3)^2/[3(3h+4)(3h+5)]<1.

The second summand is at most3/8. Thus theta<=31/56 and
r_min=binom(3h+2,h+1). The ratio r_min/(4h+2) increases with h:
the increase of the binomial alone is at least
(3h+3)/(h+2)>2, whereas (4h+6)/(4h+2)<2.
Since r_min=56 at h2,

    (1-theta)r_min >=(25/56)r_min >=(5/2)n>n.

The all-line incidence therefore again works. Two such seeds give
bottom degree2(h+1)=q+1 on every line quotient, now in dimension
4q+2. This yields the sharper special assertion without changing
any subsequent incoming-quotient conventions.

## 6. Three smaller seeds reach the next full incoming layer

The all-line seed can be made one dimension smaller when k<=q-2:

    1<=k<=q-2,       dim V=q+2k+2.                      (9)

Set n=q+2k+1 for its line quotient. Now the two summands of theta are

    a_k=q!(2k+1)!/[k!(q+k+1)!],
    b_k=(k+1)/(q+k+1).

The consecutive ratio a_(k+1)/a_k=2(2k+3)/(q+k+2) crosses one
at most once, from below to above. The first summand is therefore
maximal at an endpoint. Its endpoint comparison is

    a_1=6/[(q+1)(q+2)]<=q/[2(2q-1)]=a_(q-2),

valid already for q>=3. The second summand increases with k. Hence

    theta(n,k)<=(3q-2)/(4q-2),
    1-theta(n,k)>=q/(4q-2)>1/4.                         (10)

For k>=2, r_min=binom(q+k+1,k+1)>=binom(q+3,3).
For q>=7, Section 2's elementary bound gives
(1-theta)r_min>3q>n. The remaining q5 cases k2 and3 have
exact margins (1-theta)r_min=25 and35, respectively, exceeding
n10 and12. At k1 one can compute directly, for every q>=5,

    (1-theta(n,1)) r_min=(q+3)(q-2)/2>q+3=n.           (11)

Thus (3) again beats the whole projective line space, proving (9).

Take three such seeds with 1<=k_i<=q-2 and sum k_i=t-2.
This choice exists for exactly 5<=t<=3q-4. Their dimensions sum to

    N0=3q+2 sum k_i+6=2t+3q+2,

and their bottom homology degrees sum to sum(k_i+1)=t+1.
For any line L, let I be the set of blocks with nonzero projection
of L. First quotient each active block by its projected line. The
quotient V/L is an extension of that direct sum by |I|-1 extra
variables. Every projected seed and every unchanged seed has its
required bottom gap; Kunneth gives bottom at least t+1. Adding the
|I|-1 variables one at a time cannot lower it, by Section 3's actual
long exact sequence. Spectators are harmless by the same argument.
The proper-incidence argument of Section 4 then yields a nonempty
open in the unrestricted coefficient space.

At t=p-q-1, N0 is exactly 2p+q. Thus this three-seed construction
supplies the whole incoming line-quotient gap up to p=4q-3 at its
actual wall, with no extra variables. The highest seed degree q-1
was deliberately not used in (9): estimate (10) was proved only
through q-2. No four-seed extension at the same wall is claimed.
