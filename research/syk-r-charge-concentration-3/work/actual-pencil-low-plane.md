# Mixed-slot decomposable source planes in the actual pencil

Date: 2026-10-28. Status: the exact mixed-slot evaluation formula, nested-carrier correction, and uniform incidence exclusion below have complete arguments; independent review remains pending. They do not classify arbitrary source planes.

The unit [entry](../ENTRY.md) was read in full. This note uses the actual pencil of [joint-column-separation.md](joint-column-separation.md) and the pinned line reduction already recorded there. It concerns distinct source slots, separately from the parent's two-decomposable-plane theorem inside the critical even slot. No finite parameter enumeration, numerical rank calculation, or generic replacement of the target is used.

## Fixed base and source stratum

Put $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, and $D=L_W^{p/2}$. Let

$$
T=(E/(D))_{2p},\qquad J=CZ\subset T,\qquad\overline T=T/J,
$$

where C is an actual injective base. Fix C in the established [uniform one-carrier open](carrier-source-incidence.md#full-injection-after-one-decomposable-carrier). Thus

$$
J\cap\operatorname{im}(u:E_p\to T)=0
\tag{1}
$$

for every decomposable critical $p$-form u. No uniform two-carrier assertion is used.

The source is

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}\oplus E_{p-1}\oplus E_{p-2}.
$$

Consider the plane H spanned by a nonzero decomposable u in the first slot and a nonzero decomposable v in one other slot. Write $\deg v=p-\delta$, where $\delta=1$ for either middle slot and $\delta=2$ for the last slot. These source vectors are independent because their slots differ. The class of u modulo D is nonzero: a decomposable form squares to zero, whereas $D^2\ne0$.

Let $R_u,R_v\subset\overline T$ be their actual coefficient-evaluation images, using coefficient degrees p and $p+\delta$, respectively. Put $r_u=\dim R_u$, $r_v=\dim R_v$.

## Exact evaluation and column space

The two coefficient slots vary independently. Therefore, in the indicated ordered basis of H,

$$
\boxed{E_H=R_u\oplus R_v\subset\overline T^2.}
\tag{2}
$$

Consequently

$$
\boxed{e(H)=r_u+r_v,\qquad
c(H)=\dim(R_u\cap R_v).}
\tag{3}
$$

The second identity follows directly from the full-column condition: both $(z,0)$ and $(0,z)$ must belong to (2). The exact three-row coefficient rank is thus

$$
\boxed{2e(H)-c(H)=2r_u+2r_v-\dim(R_u\cap R_v)
\ge2r_u.}
\tag{4}
$$

All images in (2)–(4) use the same fixed quotient by J. In particular, no assertion about independent positions of $R_u,R_v$, or J enters the formula.

## Exact D loss for a decomposable source

For a decomposable v of degree $p-\delta$, let $R_v^T$ denote its coefficient image before quotienting by J. There is an exact formula

$$
\boxed{
\dim R_v^T=
\binom{2p+2+\delta}{p+\delta}
-\binom{2p+2+\delta}{\delta},
\qquad \delta=0,1,2.}
\tag{5}
$$

**Proof.** The raw wedge image has dimension $\binom{N-(p-\delta)}{p+\delta}$. If $Dx$ lies in this image, each vector in the support of v annihilates $Dx$. But

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
$$

is the central Lefschetz isomorphism, so each such vector also annihilates x. Hence $x\in vE_\delta$. Conversely $D(vE_\delta)$ lies in the raw image. Since D is injective on $E_p$, this intersection has dimension $\binom{N-(p-\delta)}{\delta}$. Subtracting gives (5). $\square$

In particular, with $H_p=\binom{2p+2}{p}$, equations (1) and (5) give

$$
\boxed{r_u=H_p-1.}
\tag{6}
$$

For the lower-degree source the actual formula is instead

$$
r_v=\dim R_v^T-\kappa_v,
\qquad \kappa_v=\dim(R_v^T\cap J).
\tag{7}
$$

The one-carrier theorem in (1) is not being transferred to v.

## A forced base correction and an exact nested case

The correction in (7) is necessarily nonzero. If $\delta=1$, the base image $a_0v$ belongs to $R_v^T\cap J$, and is nonzero by C-injectivity. Thus $\kappa_v\ge1$.

If $\delta=2$, restrict the actual base source to

$$
(vE_1)\oplus\mathbb Cv\oplus\mathbb Cv\oplus0\subset Z.
$$

Its dimension is $(N-p+2)+2=2p+6$. Every image has v as a factor, while C remains injective on this subspace. Therefore

$$
\boxed{\kappa_v\ge1\quad(\delta=1),\qquad
\kappa_v\ge2p+6\quad(\delta=2).}
\tag{8}
$$

Thus setting the lower-slot base correction to zero would be false, even for an injective generic base.

There is an exact nested family. Suppose $\operatorname{supp}(v)\subset\operatorname{supp}(u)$, so u is v wedged with $\delta$ extra vectors. Then $R_u^T\subset R_v^T$, and the inclusion persists in the common quotient. Consequently

$$
\boxed{
c(H)=H_p-1,\qquad
e(H)=H_p-1+\dim R_v^T-\kappa_v,}
$$

$$
\boxed{2e(H)-c(H)=H_p-1+2(\dim R_v^T-\kappa_v)
\ge3(H_p-1).}
\tag{9}
$$

This is an actual formula with the mandatory correction retained. The last inequality follows from $R_u\subset R_v$, not from treating J as a random subspace.

## Uniform exclusion of the whole mixed decomposable stratum

The family of planes with a decomposable first-slot vector and a decomposable vector in one fixed other slot has dimension at most

$$
\dim\operatorname{Gr}(p,W)+\dim\operatorname{Gr}(p-\delta,W)
\le p(2p+2)+(p-1)(2p+3).
\tag{10}
$$

An ordered independent pair up to common scalar contributes three further dimensions. Thus the full source-pair stratum has dimension at most $4p^2+3p$.

The required scalar margin is uniform:

$$
H_p-1>4p^2+3p\qquad(p\ge4).
\tag{11}
$$

Indeed binomial unimodality gives $H_p\ge\binom{2p+2}{3}$, and

$$
\binom{2p+2}{3}-1-(4p^2+3p)
=\frac{4p^3-6p^2-7p-3}{3}>0.
$$

For $p\ge4$, its numerator is at least $10p^2-7p-3=(p-1)(10p+3)>0$.

For every fixed C in the uniform open, (4) and (6) give coefficient rank at least $2(H_p-1)$ at every source pair in this stratum. By (10)–(11), this exceeds the stratum dimension. The actual coefficient incidence therefore has dimension strictly below the full two-layer parameter space. Finite rank stratification and closure of its bad projection give a nonempty coefficient open with no such independent linear kernel pair. Intersect the three opens for the two middle slots and the last slot.

Hence a generic pair of actual first layers, after this same fixed base quotient, has no degree-one pencil kernel whose source plane is spanned by a critical decomposable vector in the first slot and a decomposable vector in any other single slot. This conclusion is uniform for every $s\ge2$.

The argument does not exclude arbitrary mixed vectors with several occupied slots, or planes having no decomposable critical source vector. It adds an exact mixed-slot family and a genuine uniform exclusion, while preserving the lower-slot intersection (8).
