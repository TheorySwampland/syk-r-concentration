# Inhomogeneous degree transfer and the limit of quadratic homogenization

Date: 2026-10-06. Author: Lacia, `/root/upstream_map`. Status: analytic contribution, frozen for fresh whole-source review. The parent proposed the lower-degree inhomogeneous differential as a possible cross-order mechanism. The author checked its finite transfer, developed the homogeneous parameter and truncation interpretation, and identified the primitive summand and simultaneous-concentration counterexample below. Contributor `/root/upstream_map/even_auxiliary_index` checked the main degree and example arguments. These participants are contributors, not fresh reviewers. No differential matrix, numerical rank trial, certificate replay, aggregate edit, or earlier source edit was performed.

## Target and prior boundary

The target remains the full fixed `conj:RC`: every odd interaction order and every admissible dimension, with genericity in the entire exterior coefficient space. Its accepted equivalence with all-dimensional GCW permits working with central support. A finite auxiliary size or a single sparse-family failure does not settle that target.

The bounded archive check found three relevant established limitations. The source `degree-raising-six-variable-joint-annihilator.md` already excludes the specific six-variable join $D\omega+A\rho$ by common literal annihilators. The source `cubic-contraction-descent.md` already explains why cubic exactness after contraction neither lifts the resulting primitive to a higher-order boundary nor gives a statement uniform in a cycle-dependent quotient. Accepted result 46 supplies the exact two-variable mixed-action criterion and rules out recycling positive-even-auxiliary one-quadratic outputs as strong seeds. None of those results establishes the inhomogeneous transfer statement below; none should be counted as a new result of this note.

## Exact collapse at the smaller odd degree

Let $q\ge5$ be odd, let $V$ have dimension $N\ge q$, and choose actual forms

$$
E\in\Lambda^{q-2}V,\qquad C\in\Lambda^qV.
$$

Assume $E$ satisfies GCW at interaction order $q-2$. Thus its homogeneous cohomology is supported in an integer interval of width at most $q-2$. The inhomogeneous multiplier $E+C$ is odd, so it defines a square-zero differential on the ordinary parity-graded exterior space.

Choose a normalized homogeneous contraction of multiplication by $E$ onto $H_E$, with homotopy $H_E^{\mathrm{ctr}}$ of degree $-(q-2)$. Multiplication by $C$ followed or preceded by that homotopy raises ordinary degree by two. The perturbation series is therefore finite on the finite exterior algebra. Its $k$-th transferred component has ordinary degree

$$
kq-(k-1)(q-2)=q+2k-2,
\qquad k\ge1.
\tag{1}
$$

Every degree in (1) is strictly larger than the support width of $H_E$. All transferred components consequently vanish. The exact finite perturbation equivalence proves

$$
\boxed{H(\Lambda V,\mu_{E+C})\cong H_E}
\tag{2}
$$

as parity-graded vector spaces, for **every** actual $C$, not only generic ones. The same conclusion holds after multiplying $C$ by any scalar. The corrected representatives mix ordinary exterior degrees separated by two; (2) is not an equality of homogeneous charge profiles for a degree-$q$ supercharge.

Reversing the calculation over the homogeneous $C$-complex gives a different finite transfer. If $(i_C,\pi_C,H_C^{\mathrm{ctr}})$ is a normalized contraction, its components are

$$
\Delta_k=(-1)^{k-1}\pi_C\mu_E
\bigl(H_C^{\mathrm{ctr}}\mu_E\bigr)^{k-1}i_C,
\qquad
\deg\Delta_k=q-2k.
\tag{3}
$$

Here the composite with the homotopy lowers ordinary degree by two, so finiteness is again exact. Components of negative ordinary degree may occur. Formula (2) controls the homology of the **entire** transferred differential (3); it gives no license to discard $k\ge2$ or to infer injectivity of its first component on a selected homogeneous piece.

## A homogeneous parameter retains the missing data

Let $R=\mathbb C[t]$, with $|t|=2$, and form the actual homogeneous polynomial differential

$$
\mathcal M=(R\otimes\Lambda V,\ d=\mu_{C+tE}),
\qquad |d|=q.
\tag{4}
$$

After inverting $t$, use $tE$ as the base differential and $t^{-1}H_E^{\mathrm{ctr}}$ as its homotopy. The same degree calculation as (1) makes the transfer zero. Consequently

$$
H(\mathcal M)[t^{-1}]
\cong\mathbb C[t,t^{-1}]\otimes H_E.
\tag{5}
$$

Thus the smaller-order concentration theorem determines the free rank after localization. It does not determine the integral lattice of free generators or the $t$-torsion of $H(\mathcal M)$. The homology is a finitely generated graded $R$-module. Its torsion, if present, is supported at $t=0$, and its homogeneous cyclic torsion summands have the form $R/(t^e)$ with degree shifts. The inhomogeneous specializations at nonzero $t$ do not detect them.

The role of this data is exact, without any assertion of formality. Multiplication by $t^r$ gives the short exact sequence of homogeneous complexes

$$
0\longrightarrow\mathcal M[-2r]
\xrightarrow{t^r}\mathcal M
\longrightarrow\mathcal M/(t^r)\longrightarrow0.
$$

For each ordinary total degree $p$, its long exact sequence gives

$$
\begin{aligned}
0\longrightarrow&\operatorname{coker}
\bigl(t^r:H^{p-2r}(\mathcal M)\to H^p(\mathcal M)\bigr)\\
\longrightarrow&H^p(\mathcal M/(t^r))\\
\longrightarrow&\ker
\bigl(t^r:H^{p+q-2r}(\mathcal M)\to H^{p+q}(\mathcal M)\bigr)
\longrightarrow0.
\end{aligned}
\tag{6}
$$

The connecting degree is $q-2r$: lift a quotient cycle, apply the degree-$q$ differential, and divide by $t^r$. This retains every incoming boundary. In particular, the desired cohomology of a truncated homogeneous model depends on exactly the kernel and cokernel information absent from (5). Replacing (6) by generic localized rank is invalid.

## A primitive summand survives every symplectic homogenization

Let $S$ have dimension $2d>0$, let $\omega$ be a symplectic quadratic on $S$, and consider the genuine homogeneous degree-$q$ exterior form

$$
F=C+\omega E\in\Lambda^q(V\oplus S).
\tag{7}
$$

The ordinary symplectic Lefschetz decomposition of $\Lambda S$ contains nonzero primitive length-one strings in exterior degree $d$. Write their multiplicity space as $P^dS$. Multiplication by $\omega$ is zero on this direct summand. Therefore the full physical complex has the direct subcomplex

$$
P^dS\otimes(\Lambda V,\mu_C),
$$

and, on cohomology, the direct summand

$$
\boxed{P^dS\otimes H_C[d]\ \subseteq\ H_F.}
\tag{8}
$$

No first-page spectral sequence is being substituted here: each Lefschetz string is preserved by (7), so this is a direct decomposition of the original finite complex. Its multiplicity is positive since

$$
\dim P^dS=\binom{2d}{d}-\binom{2d}{d-2}>0.
$$

The degree shift in (8) gives the necessary implication

$$
\boxed{\mathrm{GCW}_{N+2d,q}(F)
\quad\Longrightarrow\quad
\mathrm{GCW}_{N,q}(C).}
\tag{9}
$$

Indeed, $|2(p+d)-(N+2d)|=|2p-N|$. This applies to arbitrary $C,E$ and all $d\ge1$, without assuming either old form concentrates. At $d=1$, the summand is simply $xH_C\oplus yH_C$ for $\omega=xy$.

Thus quadratic homogenization cannot use (2) to bypass the higher-order old coefficient. Even perfect knowledge of the smaller-order inhomogeneous limit leaves the old degree-$q$ concentration problem inside the homogeneous model. The accepted primitive-block framework already supplies the decomposition technique; the point here is its exact consequence for the proposed cross-order inference.

## Both old concentration hypotheses still do not force the first action

There is an actual example at $q=5$, $N=10$ in which both $E$ and $C$ concentrate but the bottom action of $E$ fails.

Fix a symplectic quadratic $Q$ on a ten-dimensional space. The accepted single-cubic eight-auxiliary corollary, at $h=1$, supplies a cubic $E_0$ for which

$$
C_0=QE_0
$$

has injective multiplication through degree two and therefore quintic GCW with support in $[3,7]$. This witnesses a nonempty open of cubics $E$ for which $QE$ has that quintic support. Independently, accepted cubic GCW in dimension ten supplies a nonempty open of cubics with support $[4,6]$. Both opens lie in the same irreducible full cubic coefficient space, so they intersect. Choose $E$ in their intersection and put $C=QE$.

Then $E\ne0$, $CE=QE^2=0$, and there is no incoming degree-five boundary in degree three. Hence

$$
0\ne[E]\in H_C^3,
\qquad
\mu_E[E]=[E^2]=0.
\tag{10}
$$

Both homogeneous concentration hypotheses hold, and (2) holds, but the first action $\mu_E:H_C^3\to H_C^6$ is not injective. On two added variables the actual homogenization is

$$
C+xyE=(Q+xy)E.
$$

Its nonzero cubic cycle $E$ is still not a boundary. Quintic GCW on twelve variables requires support in $[4,8]$, so this homogenization fails. This gives a concrete counterexample to the pointwise inference from the two old concentration statements to the needed bottom injection. The chosen pair is correlated; it does not disprove existence of successful pairs in the full independent pair space.

In this example the negative-degree terms in (3) are genuinely necessary. There are no $C$-boundaries in degree three, so every homogeneous inclusion of the class $[E]$ represents it by $E$ itself. Since $E^2=0$, every transferred component kills $[E]$, and the perturbed inclusion still sends it to $E$. But the finite even inverse of $1+Q$ gives

$$
E=(E+C)(1+Q)^{-1}.
$$

Thus the nonzero vector $[E]\in H_C^3$ must be a boundary for the complete transferred differential. The support of $H_C$ starts at degree three. Its positive-degree transfer components, of degrees three and one, cannot hit that degree. The only possible incoming components are consequently $\Delta_3:H_C^4\to H_C^3$ and $\Delta_4:H_C^6\to H_C^3$, of degrees minus one and minus three. At least one must contribute nontrivially. This proves the need for negative-degree transfer terms without choosing a contraction or computing a matrix.

## What a cofinal two-parameter induction would still require

For even $N$, suppose $C$ already satisfies GCW at order $q$, with bottom

$$
\ell=\frac{N-q+1}{2}.
$$

The accepted exact two-variable criterion specializes, for $F=C+xyE$, to

$$
\mathrm{GCW}_{N+2,q}(F)
\quad\Longleftrightarrow\quad
\mu_E:H_C^\ell\to H_C^{\ell+q-2}
\text{ is injective}.
\tag{11}
$$

This is a legitimate possible staircase premise: at each higher odd order, start in its proved short range and establish the actual action open (11) at every subsequent even old dimension. Together with the all-dimensional lower-order theorem, it would permit selecting $E$ that also concentrates. But the nonemptiness in (11) is the missing assertion; it has not been deduced here from the smaller-order theorem.

The quantifier distinction can be stated exactly. For a fixed good $C$, injectivity in (11) defines an open $\mathcal I_C$ in the full $E$-space. If the lower-order GCW open $\mathcal G$ is nonempty, irreducibility gives

$$
\mathcal I_C\cap\mathcal G\ne\varnothing
\quad\Longleftrightarrow\quad
\mathcal I_C\ne\varnothing.
\tag{12}
$$

Lower-order concentration therefore makes a successful action compatible with a good lower-order coefficient once that action is known to exist. It does not itself establish the new action open. The higher terms in (3), or equivalently the torsion and degree data in (6), cannot be omitted to fill this gap.

Adding independent auxiliary-linear or other mixed terms can escape (8) and (10). Those terms require their actual simultaneous coefficient actions; the exact mixed criterion of result 46 remains the relevant open problem. No universal degree-raising step or fixed-low-degree reduction is proved or ruled out in that unrestricted family.

## Frozen dependency

The exact homogeneous framework and two-variable criterion are accepted in the complete result-46 package:

* `msg/two-variable-auxiliary-induction-criterion.md`, SHA-256 `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb`.
* `msg/even-auxiliary-induction-review.md`, SHA-256 `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`.

The actual example uses these accepted sources and their complete bound reviews:

* `msg/eight-auxiliary-single-cubic-corollary.md`, SHA-256 `d6aa1c50bfc893e3f219edc69221d2aaa69a322df80f5d215d74867703cbbcd7`; its combined complete review is `msg/bounded-primitive-block-injection-review.md`, SHA-256 `7f66e977fd2683a1a4b4af768a811987a9862e3dc9d6bcab9f2a1547c2e9ece2`.
* `msg/odd-q-ten-auxiliary-extension.md`, SHA-256 `e6026bb1743e04633386b20d73f388057c33e3002614bdce55bfda016f21b1cc`; complete review `msg/odd-q-ten-auxiliary-extension-review.md`, SHA-256 `6e080e633df8be6ff009e0c91175b1d0122943215e91bcddeef62aab5b48813a`. Its explicitly bound accepted cubic dimension-ten open is the only imported conclusion used here.

Those complete direct sources and reviews were read previously and rechecked at the relevant applications; their hashes are unchanged. The perturbation and parameter arguments are proved in this note. The archive pointers in the opening are scope comparisons, not premises for the new proofs. Fresh uninvolved whole-source review remains required before promotion.
