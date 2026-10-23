# Symplectic and commutator continuation

Date: 2026-10-23. This general-theory batch follows [the principal continuation](continuation-20261023-principal.md) and commit 98722ac. The unit entry was read in full on resumption. The exact all-$q$, all-$N$ RC proposition remains neither proved nor refuted, and the established RC coverage is unchanged. No finite exterior instance, enumeration, numerical multiplication-rank certificate, or independent mathematical audit was performed.

## Almost Lefschetz injection

Let $q=2s+3\ge5$, $m=3q-1=6s+8$, and $n=m/2$. The [symplectic theorem](symplectic-almost-lefschetz.md) gives one nonempty open of full coefficients $\beta\in\Lambda^qW$ such that, for every symplectic form $\omega$ and every $0\le t\le s-1$,

$$
\omega^{s-t}a\in\beta\Lambda^{2s-t}W,
\quad a\in\Lambda^{q+t}W
\quad\Longrightarrow\quad
a\in\beta\Lambda^tW.
$$

The implication retains the actual boundary space and does not require $a$ to be a cycle. Thus

$$
\omega^{n-1-p}:H_\beta^p\hookrightarrow H_\beta^{m-2-p}
\qquad(q\le p\le n-2)
$$

simultaneously for every symplectic form. Its proof balances the primitive quotient multiplication tensor. Each nonzero source slice contains a complementary irreducible primitive representation of dimension at least $\operatorname{Cat}_{s+t+5}$. The rank-stratum slope is less than $1/4$, and the resulting bad coefficient codimension is greater than $(3/4)\operatorname{Cat}_{s+t+5}+1$. This absorbs the whole symplectic parameter space throughout odd $q\ge5$.

The refined [single row theorem](symplectic-row-injectivity.md) has the sharper slope $5/24$ and codimension greater than $(19/24)\operatorname{Cat}_{s+5}+1$. Its simultaneous moving-form assertion is consequently extended from $q\ge17$ to every odd $q\ge5$. All intermediate powers from $H_\beta^q$ are injective as well.

The almost Lefschetz theorem is one power short of the middle map. At the missing exponent the ambient target quotient used by the proof is zero, so the same incidence argument cannot establish that last injection.

## Middle defect and tangent separation

The [cohomology string calculation](cohomology-lefschetz-center.md) combines the new injection with perfect duality. Every graded $\mathbb C[\omega]$ string $[a,b]$ on $H_\beta$ has

$$
m-2\le a+b\le m+2.
$$

Its center is therefore $n-1,n,$ or $n+1$, with reflected strings $[m-b,m-a]$ occurring in equal multiplicities. For $q\le p<n$, the kernel of the exact middle map $\omega^{n-p}$ consists precisely of strings $[p,m-2-p]$. In the cubic-extension column degree $p=q+1$, these are $[q+1,2q-4]$, of length $s$, paired with $[q+3,2q-2]$.

On $B=\Lambda^{q-2}W$, set $D=\omega^s$ and

$$
S_\beta=\beta D^{-1}\beta:B\longrightarrow\Lambda^{2q+1}W.
$$

This is a symmetric quadratic operator with forced kernel $DW$, and the column kernel is exactly $\ker S_\beta/(DW)$. It has the exact coefficient invariance $S_{\beta+D\gamma}=S_\beta$ for every cubic $\gamma$. At a maximal-rank multiplier, the middle kernel also satisfies the literal weighted identity $\omega^{n-p-1}K_pK_p=0$. At a maximal-rank coefficient, kernel parameters and their associated cycles satisfy $ba'+b'a=0$. Neither identity proves the required minimal corank $m$ of $S_\beta$.

There is nevertheless a collective improvement. The [tangent-column theorem](symplectic-tangent-column-separation.md) proves that

$$
\omega^{s-1}\Lambda^2W
$$

separates $H_\beta^{q+1}$ on the same generic coefficient open. A common kernel would give unique principal primitives $T(uv)$; lower-gap injection forces them to be divisible by $uv$, and the two-form primitive identity makes $T(uv)=uvh$ for one $h$. The new factor injection then makes the original class a boundary. At $q=5$ the common factor is the identity, so this case is included.

For a Darboux monomial basis $\eta$ of $\Lambda^2W$, all $\omega+\eta$ are symplectic and the $\binom m2$ actual powers $(\omega+\eta)^s$ span that tangent space. Restricting to a symplectic subspace of dimension $2q-2$, and including the base power, further lowers the sufficient number of actual columns to

$$
1+\binom{2q-2}{2}.
$$

The number is quadratic in $q$, replacing the previous exponential separating bound. It remains larger than the four columns available in the [exact witness](four-variable-cubic-extension.md). The separate four-term row condition still requires exclusion of cancellations between distinct multipliers.

## Degenerate form and binary pencil

The [corank-two row theorem](corank-two-row-injectivity.md) proves the same boundary alignment for powers of a two-form of rank $m-2$. For each fixed such form it holds for all odd $q\ge5$; the bad coefficient codimension is greater than $(13/24)\operatorname{Cat}_{s+4}+1$. This absorbs any fixed family of at most three parameters. An improved primitive-block estimate makes one generic coefficient work for every form of rank at least $m-2$ when $q\ge7$.

This does not handle arbitrary linear combinations of powers. The same note proves that every multiplier divisible by a decomposable quadric has a nonzero degree-$q$ cohomology kernel for every $\beta$. It excludes common-star perturbations and all four-power constructions whose perturbations lie in one fixed four-plane. A single pencil with direction of rank at most eight also fails for all sufficiently large odd $q$. These are restrictions on construction families, not generic RC counterexamples.

The [binary-pencil note](binary-pencil-low-sector-injection.md) proves an auxiliary positive theorem. In $\mathbb C[z_1,\ldots,z_\ell]/(z_i^2)$, put $L_0=\sum z_i$ and $L_1=\sum\lambda_i z_i$, with pairwise distinct complex parameters. Every nonzero binary degree-$s$ form $f$ acts injectively by $f(L_0,L_1)$ from degree $j=0,1$ whenever $\ell\ge2j+s+1$. The degree-one proof turns the kernel equations into rigidity of a complete graph on the points $(\lambda_i,w_i)$ and then uses interpolation. An exact divided-difference matrix covers every $j$, but injectivity for $j\ge2$ remains unproved. No actual four-multiplier witness follows yet.

## Full transverse incidence

There is an independent exclusion using all higher lift equations. For odd $q\ge51$, the [commutator incidence theorem](commutator-lift-incidence.md) gives one generic full coefficient on dimension $3q+3$ such that every actual independent zero-product triple $\langle\beta,h,u\rangle$ on every moving two-plane quotient obeys

$$
\dim\ker[A_h,A_u]>\frac25\binom{3q-2}{q-1}
$$

on every balanced further three-plane quotient. Such balanced quotients exist by the accepted restriction-core theorem. This exclusion has no FKN threshold and does not use the principal raw-kernel cap.

For its proof, on $R$ of dimension $3q-2$ define the actual cross-relation module $T_j=\{(z_i):b_iz_k=b_kz_i\}$ and write $t_j=\dim T_j$. Its exterior shadow gives

$$
t_{q-2}\le\frac{q-1}{2q}t_{q-1},\qquad
t_{q-3}\le\frac{q-2}{2q+1}t_{q-2},\qquad
t_{q-1}=\dim\ker[A_h,A_u].
$$

The base triple tangent bound and the successive affine lift fibers give total dimension at most

$$
3\binom{3q-2}{q}-3\binom{3q-2}{q-2}
+3t_{q-1}+4t_{q-2}+t_{q-3}.
$$

All inhomogeneous second- and third-order equations retain their original shared coefficients. If $t_{q-1}\le(2/5)\binom{3q-2}{q-1}$, the incidence dimension is at most $M-(q-4)M/[15(3q+1)]$, with $M=\binom{3q+1}{q}$. The deficit exceeds the combined moving cost $15q-4$. This proves the displayed exclusion. The branch where every balanced quotient has a larger commutator kernel remains uncontrolled.

## Principal generation and product constraint

The [principal conormal note](principal-conormal-quotient-cap.md#small-product-and-isotropic-subspace) now proves that, for odd $q\ge17$, the actual constraint $\dim(KA)\le2(3q+1)$ implies $\dim K^2\le6$, where $K=\operatorname{Ann}(\beta)^q$ and $A=\operatorname{Ann}(\beta)^{q+1}$. The shadow of seven degree-$2q$ products already exceeds that dimension allowance. Hence an actual pairwise zero-product subspace through $\beta$ has dimension at least $\lceil(\dim K+6)/7\rceil$.

On a balanced quotient of dimension $3q-2$, the [lift note](balanced-transverse-lift.md#balanced-principal-generation) also proves that $\operatorname{Ann}(b)$ is generated in degree $q$. Unique primitives rule out principal-quotient socle degrees at most $2q-3$, and exterior duality gives the generation statement. The common-annihilator degree-$(q+1)$ generator quotient is then exactly a relative linear-relation quotient. The three dual surface maps are expressed through the same operators $[A_z,A_i]c_j$, modulo their actual principal relation space.

This connects large zero-product families to simultaneous commutator constraints. It still does not establish the sufficient bound $g_A\le\tfrac12\binom{3q-1}{q-2}$ at any admissible general quotient. The [higher-coefficient family](higher-transverse-kernel-cap.md) illustrates why the numerical raw cap is not a first-order statement: an actual coefficient $b+x_1x_2x_3\omega^s$ has raw degree-$q$ kernel below $M/27$ and zero first and second transverse coefficient layers. No appropriate zero-product triple or failure on every general quotient is established, so this family is not a counterexample to the criterion.

## Next target

The first uniform missing group is still $H_C^{q+1}$ on dimension $3q+3$, and the all-$N$ proposition requires more than that first wall. The positive construction route now has injection one power before the middle, exact descriptions of the middle defect, and a quadratic number of separating actual columns. Its next task is to control four actual multiplier combinations on the principal cohomology, including the row cancellation condition.

The quotient route now forces every surviving independent triple into a large-commutator-kernel branch on every balanced quotient. The most concrete remaining estimate is still the half-$D$ bound for the three actual transverse maps, using principal generation, the bounded product space, and all higher lifting constraints together. The raw cap alone and generic matrix replacements are insufficient. The local polynomial-transfer investigation still leaves its actual hook obstruction; extending free adjacent terms does not remove it, and no new depth vanishing is claimed in this batch.

These are research deductions awaiting independent review. The full research goal remains active and unresolved.
