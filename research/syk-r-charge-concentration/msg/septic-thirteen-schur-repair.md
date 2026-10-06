# A cubic perturbation repairs the thirteen-variable septic criterion

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: complete actual-pencil proof and exact bounded Schur diagnostic, frozen for fresh independent reconstruction and whole-source review. The parent requested repair outside the obstructed torus, proposed using a single existing opposite-weight block, read the complete analytic plan, and authorized exactly its four rational bilinear scalars. The author derived the signed Schur criterion and selected the four declared directions; `conormal_counterexample` independently checked that analytic plan. These participants are contributors, not fresh reviewers. No new coefficient candidate, reseeding, full-rank trial, or dense length-three matrix was evaluated.

## Result and actual pencil

There is a nonempty coefficient open of actual triples $(\sigma,\rho,\Psi)$ on a thirteen-dimensional $X$ for which all three septic auxiliary maps in (2) below are invertible. Starting with the originally retained integer triple, it is enough to change only the cubic coefficient along the explicit rational pencil

$$
\boxed{\Psi(\varepsilon)=\Psi_0+
\varepsilon(e_0e_1e_2+e_{10}e_{11}e_{12}),\qquad
\sigma(\varepsilon)=\sigma_0,\quad\rho(\varepsilon)=\rho_0.}
\tag{1}
$$

All but finitely many rational values of $\varepsilon$ work. No particular value of $\varepsilon$ has been tested or is required for the existence proof.

The accepted old strong depth-two septic seeds in dimensions seventeen, nineteen, and twenty-three then give generic GCW and fixed RC in dimensions thirty, thirty-two, and thirty-six, respectively. Their closed support bounds are $[12,18]$, $[13,19]$, $[15,21]$. The new application of this source is dimension thirty-six; the first two overlap previously accepted constructions. This claim is ready for promotion only after the new independent audit of the previously unreviewed fifty-five nonzero original blocks, the exact Schur calculation, and this complete assembly passes.

## Exact auxiliary criterion and old-seed consequence

The complete thirteen-variable criterion was already proved and reviewed in `septic-thirteen-fifteen-auxiliary-extension.md` and its complete passing review. With $R_r=\mathbf Q[t]/(t^r)$ and $|t|=2$, put $\delta=\sigma+t\rho+t^2\Psi$. The three entire maps are

$$
\begin{aligned}
T_1:&\ \Lambda^3X\longrightarrow\Lambda^{10}X,
&&\alpha\longmapsto\sigma\alpha,\\
T_2:&\ \Lambda^4X\oplus t\Lambda^2X
\longrightarrow\Lambda^{11}X\oplus t\Lambda^9X,
&&(\alpha,\beta)\longmapsto(\sigma\alpha,\rho\alpha+\sigma\beta),\\
T_3:&\ \Lambda^5X\oplus t\Lambda^3X\oplus t^2X
\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X\oplus t^2\Lambda^8X,
&&(\alpha,\beta,\gamma)\longmapsto
(\sigma\alpha,\rho\alpha+\sigma\beta,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{2}
$$

The dimensions are $286,793,1586$, and the source-top pairings are alternating, symmetric, alternating. Each matrix represents the whole square map, including every displayed $t$ component. All three maps use the same actual triple.

For a strong depth-two septic $D$ on $2m+5$ old variables, supported in $[m,m+5]$, depth and duality restrict the quadratic strings to

$$
(m,3),(m+1,3),(m+1,2),(m+2,2),(m+2,1),(m+3,1).
$$

The accepted exact one-even-operator theorem models the actual septic

$$
F_\varepsilon=D+\sigma_0+L\rho_0+L^2\Psi(\varepsilon)
\tag{3}
$$

on these strings by the same $\delta(\varepsilon)$. Maximal offsets required to eliminate physical degrees through $m+5$ are $3,4,5$, precisely (2). Lower offsets follow by auxiliary right-wedging. Every incoming physical degree is at most $m-2<m$, so no incoming model boundary is omitted. Thus simultaneous invertibility gives vanishing through $m+5$. Exterior duality on $N=2m+18$ gives

$$
\operatorname{supp}H_{F_\varepsilon}\subseteq[m+6,m+12],
\tag{4}
$$

the exact integer GCW. This argument uses an exact cohomology model, not an unproved first-order transfer.

## Fixed candidate and complete rank premise

Use the actual integer triple in `septic-auxiliary13-torus.json`, whose coefficient recipe is restated below for independent reconstruction. All its coefficients have weight zero for $w(e_j)=j-6$, and $t$ has weight zero. The top pairing at length $r$ is

$$
B_r(u,v)=[t^{r-1}e_0\cdots e_{12}](u\delta_0v).
\tag{5}
$$

It pairs only opposite source weights. At lengths one, two, three, retain respectively weights $0,\ldots,15$; $0,\ldots,18$; $0,\ldots,20$. The recorded trial has nonzero determinants in the following fifty-five blocks:

* All sixteen length-one blocks.
* All nineteen length-two blocks.
* All twenty positive-weight length-three blocks.

These blocks contain $65072$ entries. Their largest size is $90$; the length-two maximum is $49$ and the length-one maximum is $18$. Their nonzero determinants imply that $T_1,T_2$ are invertible and that any radical of the full length-three pairing lies in its zero-weight block. These original blocks were not part of the prior successful fifteen-variable audit or the bounded zero-block review. Independent reconstruction of precisely these fifty-five blocks is a new necessary premise audit for this positive result; it must not be assumed completed from those earlier reviews.

The length-three zero block has size $92$. Its separately accepted exact diagnostic and complete review prove rational rank $90$ and nullity two. In its retained basis, use the two exact primitive integer kernel columns

$$
K=\langle\alpha,\beta\rangle,\qquad\alpha=e_4e_5e_6e_7e_8,
\tag{6}
$$

where $\beta$ is exactly the second column in `septic-thirteen-zero-block-diagnostic.json`. Its $\alpha$ coordinate is zero. The independent review proves rank at least ninety from a fixed principal minor of determinant $61646$ modulo $65521$ and verifies both columns by integer multiplication. No new replay of that ninety-dimensional minor is needed here.

Combining that accepted zero-block result with the fifty-five newly audited nonzero blocks gives full length-three radical exactly (6). The uniform monomial proof explains why the unperturbed torus family cannot be fixed by choosing a different seed within it: $\alpha$ annihilates every weight-zero septic, quintic, and cubic. It also gives $\alpha\wedge E_0=0$ for the entire weight-zero source, so first-order restriction of any coefficient variation to this two-dimensional radical vanishes.

## Exact second-order calculation

Write $E=\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$, and use $\lambda=[t^2e_0\cdots e_{12}]$. The perturbing coefficients in (1) are

$$
\nu_+=t^2e_{10}e_{11}e_{12},\qquad
\nu_-=t^2e_0e_1e_2,
\tag{7}
$$

of auxiliary weights $15$ and $-15$. They are actual changes of the cubic form; no independent entries in different blocks are varied. Let

$$
A=B_0|_{E_{15}\times E_{-15}},\qquad
P_+=B_{\nu_+}|_{K\times E_{-15}},\qquad
P_-=B_{\nu_-}|_{K\times E_{15}}.
\tag{8}
$$

Here $B_\nu(u,v)=\lambda(u\nu v)$ and the ordered kernel basis is $(\alpha,\beta)$. The existing opposite-weight block $A$ has size $8$ and recorded determinant $46224$ modulo $65521$. Each of $E_{15},E_{-15}$ consists of seven degree-five monomials and one $t$ times degree-three monomial. The order is increasing $t$ power, then lexicographic exterior support, exactly as retained in the original certificate.

On $E_{15}\oplus E_{-15}$, the original alternating block and its inverse are

$$
J=\begin{pmatrix}0&A\\-A^{\mathsf T}&0\end{pmatrix},\qquad
J^{-1}=\begin{pmatrix}0&-A^{-\mathsf T}\\A^{-1}&0\end{pmatrix}.
$$

For $\delta_{a,b}=\delta_0+a\nu_++b\nu_-$, its first-order row from $K$ to this ordered sum is $(bP_-,aP_+)$. The kernel-first skew Schur complement therefore has quadratic term

$$
ab\,S,
\qquad
S=P_+A^{-1}P_-^{\mathsf T}-P_-A^{-\mathsf T}P_+^{\mathsf T}.
\tag{9}
$$

Its upper-right scalar is

$$
s=(P_+)_{\alpha}A^{-1}(P_-)_{\beta}^{\mathsf T}
-(P_+)_{\beta}A^{-1}(P_-)_{\alpha}^{\mathsf T}.
\tag{10}
$$

This is the complete second-order term. The kernel restriction vanishes at first order. Weight conservation rules out the $a^2$ and $b^2$ terms. At second order the first-order kernel rows couple only to weights $\pm15$, so only $A^{-1}$ occurs; variations of the complementary inverse contribute order three and higher. No inverse on the full $1586$-dimensional space is computed or needed.

The authorized exact calculation reconstructs the integer $8\times8$ block and all pairing rows directly from the retained actual coefficients and literal wedge signs. Rational Gaussian elimination solves its four specified right-hand sides using Python `Fraction` arithmetic. Every solution is checked by direct exact multiplication. The simplest cubic/cubic scalar (10), in the specified primitive integer kernel basis, is

$$
\boxed{
s=\frac{308164418237076898522769552764689603098290757164703725777654324524255970118523748323326952771016011}{268550846059727}\ne0.
}
\tag{11}
$$

The denominator is positive and the displayed numerator is a nonzero positive integer. Its size reflects the chosen exact primitive integer kernel column and has no mathematical significance beyond nonvanishing. Rescaling $\beta$ rescales $s$ by the same nonzero factor.

The same authorized calculation evaluated the other three predeclared cubic/quintic pairings at weights $\pm15$; all three are nonzero as well and are retained. Only (11) is needed for the actual pencil (1). No further coefficient direction, weight, or diagnostic was tried.

## Polynomial nonvanishing and shared-coefficient openness

Choose a rational complement $U$ of $K$ on which the original length-three alternating pairing is nondegenerate. The original weight decomposition and accepted radical description guarantee such a complement. Its perturbed pairing remains invertible as a rational formal power series near zero, since its constant determinant is nonzero.

Set $a=b=\varepsilon$. The kernel Schur form from (9) is

$$
\varepsilon^2\begin{pmatrix}0&s\\-s&0\end{pmatrix}+O(\varepsilon^3).
$$

Thus its determinant has nonzero leading term $\varepsilon^4s^2$. Multiplying by the nonzero constant complementary determinant proves that the determinant of the full length-three pairing is a nonzero rational polynomial in $\varepsilon$. This is a direct determinant identity, not an assertion that a formal truncated vector already solves the full perturbed equation.

The first two maps in (2) are in fact unchanged by (1): $t^2\Psi$ vanishes in both $R_1$ and $R_2$. They were already invertible at the original actual coefficient triple. Hence every rational $\varepsilon$ outside the finite zero set of the nonzero third determinant gives simultaneous invertibility for the same actual triple. The weaker openness argument would also suffice; here constancy makes the shared-coefficient conclusion immediate.

Each determinant in (2) is a polynomial on the full actual triple space. The rational pencil proves their common nonvanishing open is nonempty without evaluating a new full matrix or listing a specific good parameter. Combining any such auxiliary triple with each accepted old strong-depth pair gives the actual septic (3). Vanishing in each forbidden physical degree is open in the full physical septic coefficient space, so the constructed witnesses establish generic GCW there.

The uniform old-seed applications are

| Old strong dimension | Old bottom $m$ | New dimension | Closed GCW support |
| --- | --- | --- | --- |
| $17$ | $6$ | $30$ | $[12,18]$ |
| $19$ | $7$ | $32$ | $[13,19]$ |
| $23$ | $9$ | $36$ | $[15,21]$ |

The accepted fixed-parameter GCW-to-RC implication applies to all three. The dimension-thirty-six conclusion uses only the previously accepted strong-depth pair at twenty-three, the exact auxiliary criterion, and this repaired pencil; it does not depend on the newer strong-seventeen seed. No all-dimensional recursion or new strong odd-dimensional seed is asserted.

## Independent reconstruction recipe

The unperturbed thirteen-variable coefficients are nonzero exactly for supports $K$ of degrees $7,5,3$ with $\sum_{j\in K}j=6|K|$. Their counts are $94,73,18$. For mask $M=\sum_{j\in K}2^j$, take the first eight bytes of SHA-256 of the ASCII string

```
septic-auxiliary-torus-v1:13:3213:<degree>:<mask>
```

big-endian, reduce modulo $200$ to $z$, and set the integer coefficient to $z-100$ if $z<100$, otherwise $z-99$. Fields are unpadded decimal integers, with no trailing newline. This fixes the same $185$ actual coefficients for every old block.

For a length-$r$ source, put $d=r+2$ and order labels $(i,I)$ first by $i=0,\ldots,r-1$, then by lexicographic support $|I|=d-2i$, within each specified weight. Pair row weight $w$ with column weight $-w$. If row and column supports intersect or $i+j>r-1$, the entry is zero. Otherwise the unique coefficient support is the exterior complement $K$ of their union, of degree $7-2(r-1-i-j)$, and the entry is the coefficient times the sign of the literal concatenation $(I,K,J)$.

For the Schur rows, replace that coefficient by one of the actual monomials (7), or the two additional authorized quintic directions

$$
t\,e_3e_9e_{10}e_{11}e_{12},\qquad
t\,e_0e_1e_2e_3e_9.
$$

Pair with each term in the exact retained kernel column. Extraction requires the sum of the three $t$ powers to equal two; exterior supports must be pairwise disjoint and cover all thirteen coordinates. The literal ordered-tuple sign gives each integer contribution. These declarations specify every matrix entry, right-hand side, solve, and scalar independently of the author's implementation.

## Frozen artifact and review boundary

| Source or artifact | SHA-256 |
| --- | --- |
| Original complete auxiliary criterion and coefficient recipe | `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358` |
| Its complete passing fifteen-variable/criterion review | `5cb3dd514cc0eb60793968763b072c0fb9cdd4c33d4731b7750d05be7b5e3f04` |
| `septic-auxiliary13-torus.json` | `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6` |
| Original shared generator `septic-odd-auxiliary-torus.py` | `933309b3a9cb0dc8c69f365896868b143df76dc323b1e65d6a692bb7db9f2017` |
| Exact zero-block diagnostic source | `9222180a1be6e66cc7d8eaf0b9e539d15cef6fc87dc4ebdebe45eaef6b1f54a9` |
| Exact kernel output | `af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e` |
| Complete zero-block/torus-obstruction review | `39ea34048e9187d15463d1a5f1dc9e644e23f96c783bb3d61bb275d9c2a4875e` |
| Independent accepted zero-block output | `b4404327c30511c9ed5b001114efbe7fb6c5f77d7969f6e9c4b1bbf05fda30f1` |
| Pre-diagnostic Schur plan | `3e81d6686943d1fb9209ce6d69e9fae6238b742d88c83935da4125b222d53178` |
| Contributing analytic Schur check | `1ed9026eaba24a262fa34dfe472f4fd8ce1d24413ac1a1bcb7941c6492b289d1` |
| `septic-thirteen-opposite-weight-schur-diagnostic.py` | `7d7151b1128ca344e64b1ef280dfec90dcd76faad01eb59d512f04899248bf10` |
| Its complete matrix/RHS/solve/scalar JSON | `cd474c4af615eb36f9727f7e77b84dcca93857baac3cb376e768514bf8b60250` |

The exact four-scalar calculation took $0.008320$ seconds, reported peak process memory $24657920$ bytes, and retained a $9227$-byte JSON. These are execution measurements. It solved only one existing $8\times8$ block and evaluated no new coefficient candidate. The retained output includes all four rational scalars, the exact integer matrix and pairing rows, every right-hand side and solution, pivot history, source and input hashes, and direct exact solution checks.

The completed zero-block and obstruction review were read in full before this positive source was frozen. The accepted one-operator, old-depth, strong-seed, and GCW-to-RC premises are imported through the complete reviews already bound in the auxiliary criterion source. They are not replayed. The new fresh review must independently reconstruct the previously unreviewed fifty-five nonzero blocks and the four declared rational Schur scalars, then audit this entire actual-pencil proof and its full old-seed application scope. Historical accepted certificates and a new full perturbed pairing are not required.
