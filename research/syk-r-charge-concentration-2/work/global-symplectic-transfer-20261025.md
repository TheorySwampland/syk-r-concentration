# Symplectic transfer beyond the first wall

Date: 2026-10-25. Author: Lacia research team. Status: new general algebraic deduction, awaiting independent review. The unit entry, exact RC statement, and input authority record were read in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note does not establish a new RC range.

The [almost Lefschetz theorem](symplectic-almost-lefschetz.md) proves its first-wall boundary alignment by injectivity of an actual primitive quotient multiplication map. There is a precise obstruction to extending that proof unchanged to all dimensions: the same map is necessarily noninjective once its source degree reaches the coefficient degree. The correct global replacement is a quadratic secondary map on the cohomology of the symplectic quotient, with incoming boundaries retained.

## General setup

Let $V$ have even dimension $2n$, let $\omega\in\Lambda^2V$ be symplectic, and let $L$ denote multiplication by $\omega$. Fix an odd $q\ge3$ and an integer $k\ge1$. Put

$$
p=n-k-1,\qquad r=p+2k-q=n+k-q-1,
\qquad Q=\Lambda V/(L^k).
\tag{1}
$$

Assume $p,r\ge0$. Write $d=\beta\wedge-$ for an arbitrary $\beta\in\Lambda^qV$. Since $\beta$ is odd and $L$ is even, $d$ defines square-zero differentials on $\Lambda V$, on $Q$, and on $K=\ker L^k$. All quotient and kernel spaces below are the spaces of these actual operators.

Symplectic Hard Lefschetz makes

$$
L^k:\Lambda^pV\longrightarrow\Lambda^{p+2k}V
\tag{2}
$$

injective, since $p+k=n-1$. The two quotient spaces used by the ambient injection argument are

$$
\mathcal B=Q^r
=\frac{\Lambda^rV}{L^k\Lambda^{r-2k}V},
\qquad
\mathcal T=Q^{r+q}
=\frac{\Lambda^{p+2k}V}{L^k\Lambda^pV}.
\tag{3}
$$

The actual map is $d:\mathcal B\to\mathcal T$. The target is the single primitive summand $L^{k-1}P^{p+2}$, as in the earlier argument. The source generally has several primitive summands and, once $r\ge q$, incoming $\beta$-boundaries.

## Universal injection obstruction

**Proposition 1.** If $r\ge q$ and $Q^r\ne0$, multiplication by an odd $\beta$ cannot be injective on $Q^r$, for any coefficient $\beta$.

This is a statement about every coefficient, rather than a dimension estimate on a generic matrix.

**Proof.** If $\beta Q^{r-q}\ne0$, this nonzero space lies in the kernel of $\beta:Q^r\to Q^{r+q}$ because $\beta^2=0$. If $\beta Q^{r-q}=0$, use that $Q$ is generated in exterior degree one. Its multiplication map $Q^{r-q}\otimes Q^q\to Q^r$ is surjective: every degree-$r$ exterior monomial factors into degrees $r-q$ and $q$, and this remains true after passage to the quotient. Thus $\beta Q^r=0$, and the map again cannot be injective. $\square$

For the bottom-degree almost Lefschetz map on a putative even-dimensional RC coefficient, take

$$
q\ge5,\qquad k=\frac{q-3}{2},\qquad
p=n-\frac{q-1}{2},\qquad r=p-3.
\tag{4}
$$

Here $p$ is the bottom permitted degree for RC in dimension $2n$, and $L^k$ is one power short of the middle map. The inequality $r\ge q$ is exactly

$$
2n\ge3q+5.
\tag{5}
$$

In this range $0\le r<n$, so $Q^r\ne0$. Consequently the primitive quotient injection used in the first-wall proof is impossible in every dimension (5), for every coefficient and every symplectic form. This does not disprove almost Lefschetz injection on the actual principal cohomology. It rules out the stronger intermediate injection after its incoming image has ceased to vanish.

## Canonical secondary map

The missing cycle condition can be retained exactly. Let $Z^r(Q,d)$ be the quotient cycle space. For $[b]\in Z^r(Q,d)$, choose a lift $b\in\Lambda^rV$. The cycle condition says that there is an $a\in\Lambda^pV$ with

$$
\beta b=L^ka.
\tag{6}
$$

Equation (2) makes $a$ unique. Applying $\beta$ gives

$$
L^k(\beta a)=0,
\qquad \beta(\beta a)=0.
\tag{7}
$$

Define

$$
\boxed{\quad
\mathsf S_\beta:H^r(Q,d)\longrightarrow
Z^{p+q}(K,d),
\qquad [b]\longmapsto\beta a.
\quad}
\tag{8}
$$

Here the target consists of literal exterior cycles lying in $\ker L^k$; it is not an unspecified generic vector space. The map is linear in the source and quadratic in $\beta$ before the cycle and boundary quotients are taken.

To check well-definedness, replacing $b$ by $b+L^kc$ changes $a$ to $a+\beta c$ and does not change $\beta a$. Replacing a quotient cycle by a quotient boundary adds $\beta v$ to a representative, possibly together with an $L^k$ term. The $\beta v$ term does not change (6), while the $L^k$ term has just been handled. Thus (8) descends to the actual quotient cohomology.

**Theorem 2.** There is a natural exact sequence

$$
H_\beta^r
\longrightarrow\ker\mathsf S_\beta
\xrightarrow{\ \delta\ }
\ker\left[L^k:H_\beta^p\to H_\beta^{p+2k}\right]
\longrightarrow0,
\qquad \delta([b])=[a].
\tag{9}
$$

In particular, if $H_\beta^r=0$, then

$$
\boxed{\quad
\ker\left[L^k:H_\beta^p\to H_\beta^{p+2k}\right]
\cong\ker\mathsf S_\beta.
\quad}
\tag{10}
$$

**Proof.** If $\mathsf S_\beta[b]=0$, then $a$ from (6) is a $\beta$-cycle, and (6) makes its $L^k$ multiple a boundary. The preceding representative changes alter $a$ only by a $\beta$-boundary, so $\delta$ is well-defined. Conversely, any class in the last kernel has a representative satisfying (6) for some $b$ and is therefore in the image of $\delta$.

If $\delta[b]=0$, write $a=\beta c$. Equation (6) gives $\beta(b-L^kc)=0$. The quotient class $[b]$ therefore comes from a class in $H_\beta^r$. Conversely, a literal $\beta$-cycle $b$ has $a=0$, so its quotient class lies in $\ker\delta$. This proves exactness and (10). $\square$

Under (4), the lower-gap hypothesis $H_\beta^j=0$ for $j<p$ supplies $H_\beta^r=0$, since $r=p-3$. Thus the actual induction target is injectivity of (8) on the quotient homology, rather than injectivity of $d:\mathcal B\to\mathcal T$. This statement includes incoming boundaries and the literal second equation $\beta a=0$. Discarding either returns an invalid stronger target once (5) holds.

For comparison, the earlier [middle-defect model](cohomology-lefschetz-center.md#actual-primitive-model) has an ambient Lefschetz isomorphism and a quadratic operator on one full primitive-parameter space. Equation (8) instead allows a nonzero target quotient and arbitrary incoming $\beta$-boundaries. It is the corresponding general-dimension reduction; no rank assertion about it is being assumed.

## Size of the ambient relation space

There is an additional quantitative obstruction even before the incoming image is considered. For fixed $q,k$ and $n\to\infty$, the source and target dimensions in (3) satisfy

$$
\begin{aligned}
b_n&=\binom{2n}{n+k-q-1}
-\binom{2n}{n-k-q-1},\\
c_n&=\binom{2n}{n-k+1}
-\binom{2n}{n-k-1},\\
\frac{b_n}{c_n}&\longrightarrow q+1.
\end{aligned}
\tag{11}
$$

The dimension formulas use the injectivity of the relevant $L^k$ maps below the middle, and exterior duality for the first term of the target. To prove the limit directly, for any fixed integer $a$ one has

$$
\frac{\binom{2n}{n-a}}{\binom{2n}{n}}
=\prod_{i=1}^{|a|}\frac{n-i+1}{n+i}
=1-\frac{a^2}{n}+O_a(n^{-2}).
\tag{12}
$$

In the first difference of (11), the squared shifts differ by $4k(q+1)$; in the second they differ by $4k$. Therefore

$$
b_n=\binom{2n}{n}\left(\frac{4k(q+1)}n+O_{q,k}(n^{-2})\right),
\qquad
c_n=\binom{2n}{n}\left(\frac{4k}n+O_k(n^{-2})\right).
\tag{13}
$$

For every coefficient,

$$
\dim\ker(d:\mathcal B\to\mathcal T)\ge b_n-c_n
=\left(\frac{q}{q+1}+o(1)\right)b_n.
\tag{14}
$$

This is not a lower bound on $H^r(Q,d)$: incoming boundaries may account for some or all of this forced kernel. Nor is it a lower bound on the principal cohomology defect in (10). It shows exactly why an ambient relation count cannot be used as that defect without taking the actual boundary quotient and the secondary map.

## Consequence for a global proof

The first-wall primitive tensor method has a genuine finite range as an injection argument. The transition occurs for the structural reason $\beta^2=0$, not because an estimate has been optimized poorly. An all-$N$ symplectic continuation can instead try to prove that the actual secondary map (8) has zero kernel, after the lower gap and all quotient boundaries are retained. Equations (9)–(10) identify this as a sufficient and necessary condition for the desired almost Lefschetz injection under the stated lower gap. No theorem proving that rank condition in every dimension is available in this note.

Together with the independent [equivariant-extension obstruction](global-recurrence-20261025.md) and [cohomological-strength theorem](global-literature-20261025.md), this separates three issues in a global route: extra data are needed to create mixed coefficients; fixed-cutoff tensor-functor control loses the moving center; and the first-wall primitive injection must be replaced by a genuine homological transfer once incoming boundaries appear. None of these results is a generic RC counterexample.
