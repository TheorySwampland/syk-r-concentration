# Independent review of the square-zero lex ideal realization

Date: 2026-10-06. Reviewer: Lacia, independent mathematical audit lane `quantum_hilbert_audit`.

## Verdict

**PASS.** For every odd $q\ge3$ and every even $N\ge q$, the reviewed source proves the simultaneous realization it states: an ordinary exterior square-zero monomial ideal $L$, its actual annihilator $K$, the formal RC Hilbert function on $K/L$, the induced exterior-module action and perfect complementary top pairing, and a degree-$q$ square-zero linear differential with image $L$, kernel $K$, and the exact ordinary top-pairing adjoint law.

The proof does not provide an ordinary principal-form differential. For $N\ge q+3$, its nonprincipal image proves that this particular differential cannot satisfy all the ordinary linear-creation anticommutation identities. The source preserves this distinction and the full even-dimensional quantifier correctly.

## Source binding

The complete reviewed source is [square-zero-lex-hilbert-realization.md](square-zero-lex-hilbert-realization.md), read in full with SHA-256

```text
34692107694b1ca1c9adad9adbbc25cfa6d2be869b81273f055b809181bb1ce7
```

Its prerequisite is the independently reviewed [exterior quotient realization](quantum-exterior-hilbert-realization.md), whose source SHA-256 is

```text
84b10d789612a4265095d65a16dd10f242747dcad5240991bbcec9463e59a477
```

That prerequisite's [passing review](quantum-exterior-hilbert-realization-review.md) has SHA-256

```text
2193f4c386300aec33f0f33990c68f7ef596036974a1923b4a2843f3fe3ae54c
```

The present review binds the full strengthening, including its statement, every proof section, its module and pairing claims, and its final methodological limitation. It does not alter the earlier source or review. In particular, the earlier review's limitations describe what the earlier proof established; the additional simultaneous structures are now established by this separate proof.

The fixed meaning of RC is the [frozen baseline](../input/conjectures.baseline.tex), previously read in full in this audit. The mathematical verification is direct and involves no numerical rank experiment. A separately delegated full-source check at the same hash also passed, independently confirming the ideal argument, support-width consequence, differential construction, and scope.

## Lex convention and external input

The required external input is exactly the existence of an exterior lex ideal with the same Hilbert function as a given homogeneous exterior ideal. The convention is the lexicographically **greatest** monomials in each degree, with $e_1>\cdots>e_N$.

This convention was checked directly in Amata–Crupi, *ExteriorIdeals: a package for computing monomial ideals in an exterior algebra*, Definitions 2.3–2.4, printed page 73. The paragraph immediately following Theorem 2.6, printed page 74, explicitly states existence and uniqueness of the lex ideal with the same quotient Hilbert function, attributing the underlying result to Aramova–Herzog–Hibi. [Published primary paper](https://msp.org/jsag/2018/8-1/jsag-v8-n1-p07-p.pdf)

The proof uses this existence statement, not a claim about reverse lexicographic ideals. The distinction is substantive: Crupi–Ferro explicitly contrasts lex existence with the failure of universal revlex existence in the introduction of *Revlex ideals in the exterior algebra*. [Published primary paper](https://www.imar.ro/journals/Mathematical_Reports/Pdfs/2013/3/3.pdf)

The prior theorem already supplies an actual exterior quotient Hilbert function, so the existence theorem's hypothesis is met. No unverified numerical Kruskal–Katona inequality is inserted into this step.

## Formal rank symmetry

Let $P=P^{\mathrm{RC}}_{N,q}$, $B=(1+t)^N$, and $R=\sum_pr_pt^p$. The prerequisite proves

$$
(1+t^q)R=B-P
$$

with actual nonnegative integer ranks. Since $B$ and $P$ are reciprocal of degree $N$, substitution of $t^{-1}$ gives

$$
(1+t^q)t^{N-q}R(t^{-1})=(1+t^q)R(t).
$$

Cancellation yields $r_p=r_{N-q-p}$, with the stated zero conventions. This is a formal consequence of the symmetric profile; it does not require a quantum-algebra adjointness assertion.

Putting $m_p=r_{p-q}$ therefore gives

$$
m_{N-p}=r_p=m_{p+q},\qquad
m_p+m_{N-p}=\binom Np-h_p\le\binom Np.
$$

Both uses of this relation later in the source are valid: the inequality gives top isotropy of the lex ideal, and the equality $m_{N-p}=m_{p+q}$ gives the dimensions needed for the differential.

## Square-zero ideal

Complementation reverses the stated lex order. At the smallest index where two support indicators differ, the lex-greater support contains that index, and its complement does not. Thus complements of the $m_{N-p}$ greatest degree-$(N-p)$ monomials form the $m_{N-p}$ least degree-$p$ monomials.

The greatest segment of size $m_p$ and least segment of size $m_{N-p}$ in a linearly ordered set of size $\binom Np$ are disjoint whenever their sizes sum to at most that number. Hence no monomial of $L_p$ has its complementary monomial in $L_{N-p}$. This proves top isotropy of $L$ by bilinearity, including the middle degree $p=N/2$.

The source correctly upgrades top isotropy to $L^2=0$. If homogeneous $x,y\in L$ had nonzero product, nondegeneracy of the exterior top pairing would supply a homogeneous $z$ such that $xyz$ is nonzero in top degree. Ideal closure gives $yz\in L$, contradicting top isotropy. Therefore every homogeneous product in $L^2$ vanishes, and so does every product of arbitrary elements.

This is an actual multiplication statement in the ordinary exterior algebra. It is stronger than satisfying the complementary dimension inequality separately.

## Annihilator quotient and module

The equality $K=\operatorname{Ann}(L)=L^\perp$ is correct. Multiplicative annihilation implies top orthogonality immediately. Conversely, a nonzero product $xy$ with $y\in L$ can be extended to a nonzero top product $xyz$, and $yz\in L$ then contradicts top orthogonality. The argument works degreewise and hence for the full graded ideal.

Because $L^2=0$, one has $L\subset K$. The bilinear top pairing descends to $K/L$: adding an element of $L$ to either representative changes the pairing by zero against $K$. Its radical is precisely $L$, since $K^\perp=L$, so the quotient pairing is perfect. In each degree,

$$
\dim(K/L)^p=\binom Np-m_{N-p}-m_p=h_p.
$$

Both $K$ and $L$ are ordinary exterior ideals. Consequently the action of $E$ on $K/L$ is well-defined; this assertion needs no compatibility between multiplication and the later linear differential. The pairing is induced by the actual ambient top wedge and has its usual graded adjoint signs for exterior multiplication.

The assertion $\mathfrak m^q(K/L)=0$ also follows. The even-dimensional RC profile is supported in $q$ consecutive integer degrees, with endpoint separation $q-1$. Every element of $\mathfrak m^q$ has degree at least $q$, so it sends each supported homogeneous component outside that support. This is a consequence of the actual graded module and its established Hilbert function.

## Simultaneous linear differential

Write $D=E/K$. The top pairing between $L$ and $D$ is perfect, since $K=L^\perp$. The source establishes

$$
\dim D^p=m_{N-p}=r_p=m_{p+q}=\dim L^{p+q}.
$$

The involution on source degrees is $p^*=N-q-p$. Since $N$ is even and $q$ is odd, it has no fixed integer degree. Thus an arbitrary perfect pairing between $D^p$ and $D^{p^*}$ can be chosen for each unordered pair and extended in reverse order by ordinary symmetry. Their direct sum gives the stated nondegenerate symmetric bilinear form $\beta$ of total degree $N-q$. Zero-dimensional or out-of-range components cause no exception.

For every $u\in E^p$, the rule

$$
B(du,v)=\beta(\bar u,\bar v)
\quad\text{for }v\in E^{N-p-q}
$$

defines a unique element $du\in L^{p+q}$. Indeed the functional on the right descends to $D^{N-p-q}$, and the pairing with $L^{p+q}$ is perfect. Nondegeneracy of $\beta$ makes the induced map $D^p\to L^{p+q}$ an isomorphism. It follows simultaneously that

$$
\ker d=K,\qquad \operatorname{im}d=L,\qquad d^2=0.
$$

For complementary degrees, graded symmetry of the exterior pairing gives

$$
B(u,dv)=(-1)^{p(N-p)}B(dv,u).
$$

For even $N$, the exponent $p+p(N-p)=p(N-p+1)$ is even. Symmetry of $\beta$ therefore gives exactly

$$
B(du,v)=(-1)^pB(u,dv).
$$

For other degrees both sides vanish. This verifies the fixed top-pairing adjoint law with no missing parity condition. The constructed homology is exactly $K/L$, on the same vector space and with these exact image and kernel ideals.

## Principal limitation and quantifier

The prerequisite's generator count applies to this lex ideal: for $N\ge q+3$, its sole degree-$q$ generator has only $N-q$ immediate multiples, while the degree-$(q+1)$ ideal component has dimension $N$. Exactly $q$ additional minimal generators are therefore required. Thus $L$ is nonprincipal in every dimension covered by that assertion. The first even dimension $N=q+1$ is correctly excluded from this nonprincipality claim.

The anticommutation argument is exact. For odd degree $q$, the identities $dM_v+M_vd=0$ for all $v\in V$ force

$$
d(v_1\cdots v_p)=(-1)^p v_1\cdots v_p\,d(1)=d(1)v_1\cdots v_p.
$$

Thus they force ordinary multiplication by the single form $d(1)$ and a principal image. The constructed differential cannot satisfy all these identities when $N\ge q+3$.

The resulting limitation on obstruction methods is consequently justified for the simultaneous structures explicitly realized here. This includes actual ideal multiplication, the annihilator identity, the cohomological exterior-module action, complementary top duality, and the compatible linear differential. The theorem gives no claim that every object with those structures concentrates, and no claim about the generic locus of ordinary $q$-forms. A restriction retaining principality, all creation anticommutators, or shared form coefficients remains outside the construction.

The full reviewed theorem and its stated scope are accepted. It advances the realization of necessary structures while leaving the ordinary principal-form existence problem unresolved.
