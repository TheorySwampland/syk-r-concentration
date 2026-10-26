# Secondary almost Lefschetz injection

Date: 2026-10-27. Author: Lacia research team.

## Result

In the secondary dimension $N=3q-3$, generic actual coefficients satisfy the full quotient injection one Lefschetz power before the mirror degree. This holds in every degree from $q-1$ through $N/2-2$, and one full-coefficient open works for every symplectic form. For a fixed symplectic form, the injection and the ordinary lower gap also hold together on a nonempty open of primitive coefficients.

Consequently, the remaining secondary kernel is confined to the Lefschetz string type $[q+1,2q-6]$, paired by duality with $[q+3,2q-4]$. The multiplicity of that type is not shown to vanish.

The proof extends the dimension parameter of [shifted symplectic transfer](shifted-symplectic-transfer-20261025.md) to $-1$. It retains the actual multiplication tensor, verifies every primitive source coupling, and gives a uniform rank-stratum slope below $1/8$. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let

$$
q=2s+3\ge5,\qquad N=3q-3=6s+6=2n,
\qquad n=3s+3.
\tag{1}
$$

For a symplectic form, write $L$ for exterior multiplication by that form. For $0\le t\le s-1$, put

$$
a=q-1+t,\qquad k=s-t=n-1-a,
\qquad r=q-4-t=a+2k-q.
\tag{2}
$$

**Theorem.** There is a nonempty Zariski-open subset of full actual coefficients $\eta\in E^q=\Lambda^qW$ such that, for every symplectic $L$ and every $t$ in (2),

$$
\boxed{
L^kx\in\eta E^r,\quad x\in E^a
\quad\Longrightarrow\quad
x\in\eta E^{t-1}.
}
\tag{3}
$$

We use $E^{-1}=0$. Equivalently, all the full boundary-quotient maps

$$
\boxed{
L^{n-1-a}:E^a/\eta E^{a-q}
\lhook\joinrel\longrightarrow
E^{N-2-a}/\eta E^{N-2-a-q},
\qquad q-1\le a\le n-2,
}
\tag{4}
$$

are injective. No cycle condition or ordinary lower-gap assumption is required for (3)–(4). Restriction to cycles gives the corresponding cohomology injections.

For each fixed $L$, a nonempty open in its actual primitive coefficient space $P_L^q$ satisfies every map in (4). Section [Primitive lower gap](#primitive-lower-gap) proves that this open can also satisfy the ordinary lower gap. The all-symplectic-form assertion concerns full coefficients and does not require one coefficient to be primitive for every form.

## Actual quotient tensor

Fix $L$ and $t$. The relevant pieces of $E/(L^k)$ are

$$
\begin{aligned}
\mathcal S_t
&=E^r/L^kE^{t-1}
\cong\bigoplus_{j=1}^{k}L^{k-j}P^{t+2j-1},\\
\mathcal T_t
&=E^{r+q}/L^kE^a
\cong L^{k-1}P^{a+2}
=L^{k-1}P^{q+t+1}.
\end{aligned}
\tag{5}
$$

The target has exactly one primitive component: $a+k=n-1$, and the primitive string of degree $a+2$ has length $k-1$. Its top vector is the unique string component not covered by $L^kE^a$.

Restricting the coefficient to the primitive subspace gives the actual equivariant tensor

$$
P^q\otimes\mathcal S_t\longrightarrow\mathcal T_t,
\qquad(\eta,c)\longmapsto[\eta c].
\tag{6}
$$

Its slot dimensions are

$$
\begin{aligned}
A&=\binom Nq-\binom N{q-2},\\
B_t&=\binom N{q-4-t}-\binom N{t-1},\\
T_t&=\binom N{q+t+1}-\binom N{q+t-1}.
\end{aligned}
\tag{7}
$$

All spaces and projections in (5) retain their relation to the same symplectic multiplier and actual exterior coefficient.

## Every primitive source couples

Choose Darboux coordinates $e_i,f_i$, with $L=\sum e_if_i$. A highest source in the $j$th summand of (5) is

$$
c_j=L^{k-j}e_1\cdots e_{t+2j-1}.
\tag{8}
$$

Let $I$ be this set of $t+2j-1$ indices, choose $J\subset I$ of size $j-1$, and let $Z$ be the symplectic span of the complementary pairs. Set $d=k-j$. Then

$$
\operatorname{rank}_{\rm Sp}Z=s+t+4+2d,
\qquad q-j+1=s+t+4+d.
\tag{9}
$$

The coefficient space $f_JP_Z^{q-j+1}$ lies in $P_W^q$ and is irreducible under $\operatorname{Sp}(Z)$. Its actual multiplication by $c_j$ is nonzero. Indeed, choose an isotropic monomial $e_T$ of degree $q-j+1$ in $Z$, and take

$$
\eta=f_Je_T,\qquad v=e_{I\setminus J}e_T.
$$

The form $v$ is primitive of degree $q+t+1=a+2$. Its complement consists of the $j-1$ pairs already filled by $e_Jf_J$ and the remaining $d$ pairs. The power $L^d$ fills precisely those remaining pairs, giving

$$
c_j\eta=\text{a nonzero scalar}\cdot L^{k-1}v
\ne0\quad\text{in }\mathcal T_t.
\tag{10}
$$

The restriction to $f_JP_Z^{q-j+1}$ is therefore injective by irreducibility. Inside $Z$, take a symplectic subspace of rank $s+t+4$ and $d$ independent isotropic vectors in its complement. Wedging their volume embeds the middle primitive representation of that subspace into $P_Z^{q-j+1}$. Consequently

$$
\operatorname{rank}(P^q\xrightarrow{c_j}\mathcal T_t)
\ge R_t:=\operatorname{Cat}_{s+t+5},
\qquad \operatorname{Cat}_u=\frac1{u+1}\binom{2u}{u}.
\tag{11}
$$

Every nonzero vector of $\mathcal S_t$ has a projective symplectic degeneration to one of the highest lines (8). Take its largest nonzero primitive summand, make the highest coordinate nonzero by a generic translate, and use a regular dominant one-parameter subgroup. Rank cannot increase in this specialization. Thus

$$
\boxed{
\operatorname{rank}(P^q\xrightarrow{c}\mathcal T_t)\ge R_t
\quad(c\ne0).
}
\tag{12}
$$

In particular, no primitive source summand is omitted from the actual coupling.

## Balanced rank-stratum estimate

We give the scalar-marginal argument used in the earlier transfer theorem. Choose invariant Hermitian metrics for a compact symplectic subgroup. The coefficient and target representations in (6) are irreducible, while the source is a multiplicity-free sum of irreducibles. Equivariance makes the tensor marginal operators scalar on the first and third slots and scalar on each source summand. Every source scalar is positive by (10). Rescaling the source-summand metrics makes these source scalars equal; the other two marginal operators remain scalar by irreducibility.

After normalizing the tensor norm, its three marginal operators are $I/A$, $I/B_t$, and $I/T_t$. Let $Y$ be a smooth affine stratum where the coefficient-to-target map has rank $\rho$. Differentiating local kernel sections shows that the tensor vanishes on the product of the tangent space $T_cY$, the coefficient kernel, and the target left kernel. These spaces have dimensions $\dim Y$, $A-\rho$, and $T_t-\rho$.

The three orthogonal slot projections commute. Since the tensor has zero component in their common range, the sum of their expectations is at most two. Scalar marginals therefore give

$$
\frac{\dim Y}{B_t}+\frac{A-\rho}{A}
+\frac{T_t-\rho}{T_t}\le2.
$$

Hence every affine rank stratum satisfies

$$
\boxed{
\dim Y\le\vartheta_t\rho,
\qquad \vartheta_t=B_t\left(\frac1A+\frac1{T_t}\right).
}
\tag{13}
$$

The corresponding projective dimension is at most $\vartheta_t\rho-1$. This estimates the actual rank strata of (6), without substituting an unconstrained matrix family.

## Uniform slope

For the present dimension family,

$$
\boxed{\vartheta_t<\frac18\qquad(0\le t\le s-1).}
\tag{14}
$$

At $t=0$, adjacent-binomial ratios give

$$
\frac{\binom N{q-4}}A
=\frac{(q-2)(q-3)}{2(2q+1)(3q-2)}<\frac1{12},
\tag{15}
$$

$$
\frac{\binom N{q-4}}{T_0}
=\frac{(q-2)(q-1)(q+1)}
{2(2q-1)(2q+1)(3q-2)}<\frac1{24}.
\tag{16}
$$

The first comparison reduces to $29q>38$. The second reduces to $16q^2+9q-22>0$. Both hold throughout $q\ge5$.

The first source binomial decreases with $t$. For the target ratio, put $Q_t=T_t/\binom N{2s-1-t}$. Direct cancellation gives, for $0\le t\le s-2$,

$$
\frac{Q_{t+1}}{Q_t}
=\frac{4s+4-t}{2s+5+t}
\frac{s-t-1}{s-t}
\frac{4s+8+t}{2s-1-t}>1.
\tag{17}
$$

The factors are respectively greater than one, at least one half, and greater than two. Thus both ratios needed in (13) are bounded by their $t=0$ estimates, proving (14).

## Actual coefficient incidence

For a projective rank-$\rho$ stratum, $[\eta c]=0$ imposes $\rho$ independent linear conditions on the primitive coefficient. Equations (12)–(14) show that the bad coefficient image has codimension at least

$$
(1-\vartheta_t)R_t+1
>\frac78\operatorname{Cat}_{s+t+5}+1.
\tag{18}
$$

The source direction is projective, so the bad image is closed. This proves injection of (6) on a nonempty primitive-coefficient open. The same actual primitive witnesses show that the full-coefficient bad incidence is proper, with at least the same codimension bound: restriction to the primitive coefficient slot already supplies the rank used above.

If $L^kx=\eta c$, quotient injection forces $c=L^kv$ for some $v\in E^{t-1}$. Then $L^k(x-\eta v)=0$. Since $a+k=n-1$, the ambient Lefschetz map is injective on $E^a$, giving $x=\eta v$. This proves (3)–(4) for fixed $L$. Intersecting the finitely many coefficient opens gives one open for every indicated degree.

Scaling $L$ does not affect the implication. Its symplectic parameter space has dimension $\binom N2-1$. The codimension in (18) absorbs that moving parameter cost for every $s\ge1$, because

$$
\frac78\operatorname{Cat}_{s+5}>\binom{6s+6}{2}.
\tag{19}
$$

For a uniform scalar verification, the Catalan successive ratio is
$2(2s+11)/(s+7)>3$. The successive ratio of the binomial expression is less than three, since

$$
3(6s+6)(6s+5)-(6s+12)(6s+11)
=72s^2+60s-42>0.
$$

The initial scalar comparison is $7\operatorname{Cat}_6>8\binom{12}{2}$. Thus (19) holds for all $s\ge1$. All symplectic forms are linearly equivalent, so the fixed-form estimate is uniform. The incidence of full coefficients bad for some symplectic form has closure of dimension strictly smaller than the coefficient space. Removing that closure and intersecting over $t$ proves the all-symplectic-form assertion.

## Primitive lower gap

There is a genuine same-family lower-gap witness. For each fixed $L$, generic primitive $\eta\in P^q$ satisfies

$$
\boxed{\eta:E^{q-2}\hookrightarrow E^{2q-2}.}
\tag{20}
$$

To prove it, project the actual multiplication to the high Lefschetz component dual to $P^{q-1}$:

$$
P^q\otimes E^{q-2}\longrightarrow (P^{q-1})^*,
\qquad(\eta,c)\longmapsto
\bigl[h\mapsto\int\eta ch\bigr].
\tag{21}
$$

The coefficient and target are irreducible. The source decomposes as
$E^{q-2}=\bigoplus_{j=0}^{s}L^{s-j}P^{2j+1}$, and every summand couples nontrivially. Explicitly, use $c_j=L^{s-j}e_I$ with $|I|=2j+1$, choose $J\subset I$ with $|J|=j+1$, and choose an isotropic $e_T$ of degree $q-j-1=2s+2-j$ in the complementary pair space. This is possible because that complement has symplectic rank $3s+2-2j$, exceeding the required degree by $s-j$.

For $\eta=f_Je_T\in P^q$, the primitive form $v=e_{I\setminus J}e_T$ has degree $q-1$. The same pair-filling argument gives

$$
c_j\eta=\text{a nonzero scalar}\cdot L^{s+1}v.
\tag{22}
$$

This is a nonzero component dual to $P^{q-1}$, proving the required actual coupling.

Let $S=\binom N{q-2}$ and $T=\dim P^{q-1}$. The two exact slot ratios are

$$
\frac AS=\frac{3q-2}{q},\qquad
\frac TS=\frac{(3q-2)(q+1)}{2q(q-1)}.
$$

Thus the same scalar-marginal argument gives the rank-stratum slope

$$
\boxed{
S\left(\frac1A+\frac1T\right)
=\frac{q(3q-1)}{(3q-2)(q+1)}<1.
}
\tag{23}
$$

The strict difference in the denominator is $2q-2>0$. Every nonzero source has nonzero coefficient slice, by highest-weight degeneration or by its positive scalar marginal. Projective rank-stratum incidence therefore supplies a nonempty primitive-coefficient open on which (21) is injective. Actual multiplication is then injective, proving (20).

The open in (20) and the fixed-$L$ primitive opens from (18) are nonempty subsets of the same irreducible space $P^q$, so they intersect. This supplies the claimed primitive coefficient family with both properties. It does not assert that a maximum-rank open for the unresolved quadratic secondary form meets that family. Injection in (20) implies injection in every smaller source degree: a nonzero lower-degree kernel could be multiplied nontrivially to degree $q-2$.

## String center and the remaining secondary type

Impose the ordinary lower gap (20), either on the just-constructed primitive open for fixed $L$ or on a full-coefficient open together with the all-symplectic theorem. Then

$$
H_\eta^d=0\quad(d<q-1),\qquad
\operatorname{supp}H_\eta\subseteq[q-1,2q-2].
\tag{24}
$$

The upper support follows by top-wedge duality. Let $[u,v]$ denote a graded Jordan string for multiplication by $L$, with degree step two. The injections (4) imply

$$
\boxed{N-2\le u+v\le N+2.}
\tag{25}
$$

For the lower inequality, a string with $u\le n-2$ starts in the covered range by (24), so it must reach degree $N-2-u$. A string starting at $u\ge n-1$ already has $u+v\ge N-2$. Duality reflects strings by $[u,v]\mapsto[N-v,N-u]$ and gives the upper inequality. Thus their centers are exactly among $n-1,n,n+1$.

Return to the secondary notation $q=2p+5$, so $s=p+1$, $N=6p+12$, and $H=L^p$. For $p\ge2$, the case $t=2$ gives the new full quotient injection

$$
\boxed{
L^{p-1}:E^{q+1}/\eta W
\lhook\joinrel\longrightarrow
E^{2q-6}/\eta E^{q-6}.
}
\tag{26}
$$

This leaves only one Lefschetz power before the secondary middle pairing
$L^p:H_\eta^{q+1}\to H_\eta^{2q-4}$.

Every kernel vector of this last map belongs to a string containing degree $q+1$ and ending at $2q-6$, by (26) and degree parity. The lower bound in (25) then forces its starting degree to be exactly $q+1$. Hence

$$
\boxed{
\ker\bigl[L^p:H_\eta^{q+1}\to H_\eta^{2q-4}\bigr]
\text{ consists exactly of the strings }[q+1,2q-6]
\text{ at their starting degree}.
}
\tag{27}
$$

Their dual partners are $[q+3,2q-4]$. In particular, strings that started at $q-1$ already reach degree $2q-4$ and cannot contribute to this kernel.

On the lower-gap open, the actual secondary-kernel quotient is identified with the cohomological kernel in (27), as in [cubic cohomology output injection](cubic-cohomology-output-injection.md#actual-middle-form-pairing). Thus (27) isolates the exact remaining defect type for the same coefficient. It does not show its multiplicity to be zero. The primitive quotient used here becomes zero at the final ambient middle isomorphism, so the last pairing still requires an additional argument.
