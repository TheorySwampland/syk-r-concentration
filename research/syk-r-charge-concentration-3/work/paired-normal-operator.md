# A complete normal-response operator for the square lift

Date: 2026-10-28. Status: the paired-root identities and the resulting complete normal-response formula below are proved. They retain every derivative of the canonical square-coordinate lift. They do not prove that these normal responses vanish for an actual rectangle kernel.

The accepted setup is the square-coordinate isomorphism $\alpha_n:S_n\to R_{2n}$ and the complete relation lift $\Theta_h$ in [binary-form-theorem-bridge.md](binary-form-theorem-bridge.md). The [square-equation continuation](square-equation-intersection.md) records its conormal interpretation. Here a first-order interaction operator supplies an exact expression for every normal correction in that interpretation. The entry was reread in full; no finite parameter enumeration or numerical rank was used.

## Pairing map and interaction operator

Write $Z=(Z_1,\ldots,Z_{2n})$ and $Y=(Y_1,\ldots,Y_n)$, and define

$$
\kappa_2 g(Y)=g(Y_1,Y_1,\ldots,Y_n,Y_n).
$$

For any polynomial $f(t)$ with scalar coefficients, put

$$
\mathcal S_f^{(m)}
=\sum_{1\le a<b\le m}
\frac{f(Z_a)\partial_{Z_a}-f(Z_b)\partial_{Z_b}}{Z_a-Z_b}.
\tag{1}
$$

This is a polynomial operator on symmetric polynomials: the numerator vanishes when $Z_a=Z_b$. The same notation with $Y$ denotes its $n$-variable version.

For a symmetric polynomial $g(Z)$, let $q=\kappa_2g$. Introduce paired-root coordinates

$$
Z_{2i-1}=Y_i+\varepsilon_i,\qquad
Z_{2i}=Y_i-\varepsilon_i.
$$

The polynomial is even in each $\varepsilon_i$. Define

$$
h_i(Y)=\left.\partial_{\varepsilon_i}^2g(Y_1+\varepsilon_1,Y_1-\varepsilon_1,\ldots)\right|_{\varepsilon=0}.
$$

**Proposition.** On the full symmetric polynomial ring,

$$
\boxed{
\kappa_2\mathcal S_f^{(2n)}g
=2\mathcal S_f^{(n)}q
+\frac12\sum_i f'(Y_i)\partial_{Y_i}q
+\frac12\sum_i f(Y_i)h_i.}
\tag{2}
$$

For a term joining distinct pairs, each root derivative restricts to one half of the corresponding $Y$ derivative. There are four such terms, giving $2\mathcal S_f^{(n)}q$. Within pair $i$, one has

$$
\frac{f(Y_i+\varepsilon_i)\partial_{Z_{2i-1}}-f(Y_i-\varepsilon_i)\partial_{Z_{2i}}}{2\varepsilon_i}
=\frac{f(Y_i+\varepsilon_i)-f(Y_i-\varepsilon_i)}{4\varepsilon_i}\partial_{Y_i}
+\frac{f(Y_i+\varepsilon_i)+f(Y_i-\varepsilon_i)}{4\varepsilon_i}\partial_{\varepsilon_i}.
$$

Its limit on the even polynomial $g$ is $\tfrac12f'(Y_i)\partial_{Y_i}q+\tfrac12f(Y_i)h_i$. This proves (2), including all derivatives in the retained roots.

## Folding the Dunkl Laplacian

For the convention used in [rectangle-theorem-bridge.md](rectangle-theorem-bridge.md), the Dunkl Laplacian on symmetric polynomials is

$$
\Delta_\gamma^{(m)}=\sum_a\partial_{Z_a}^2+2\gamma\mathcal S_1^{(m)}.
$$

The ordinary second derivative restricts as

$$
\kappa_2\sum_a\partial_{Z_a}^2g
=\frac12\sum_i\partial_{Y_i}^2q+\frac12\sum_i h_i.
$$

Combining this with (2) gives, for every scalar $\gamma$,

$$
\kappa_2\Delta_\gamma^{(2n)}g
=\frac12\Delta_{4\gamma}^{(n)}q
+\left(\gamma+\frac12\right)\sum_i h_i.
\tag{3}
$$

In particular,

$$
\boxed{\kappa_2\Delta_{-1/2}^{(2n)}=\frac12\Delta_{-2}^{(n)}\kappa_2.}
\tag{4}
$$

This identity concerns the actual repeated-root map. It differs from the failed successive-particle intertwining for the fixed rectangle row. Its proof is the direct pair calculation above and does not import a generic Cherednik restriction theorem.

The operator $\Delta_\gamma$ preserves every separate-degree box. For the interaction term this follows by checking a symmetric two-variable monomial pair: division by $Z_a-Z_b$ after differentiation does not increase either separate degree. Therefore the inverse of $\kappa_2$ on its established width-$n$ isomorphism box also obeys (4).

Equation (4) deliberately cancels the normal Hessian. Consequently it does not itself determine the normal derivatives needed in the square-locus argument. Equation (2), before that cancellation, retains precisely those derivatives.

## Exact normal derivative of the canonical lift

Let

$$
F(t)=\prod_{i=1}^{n}(t-Y_i),\qquad
F_i(t)=\frac{F(t)}{t-Y_i}.
$$

Take a homogeneous coefficient polynomial $H(B_0,\ldots,B_{2n})$ of degree $n$, and define

$$
g(Z)=H\!\left(\operatorname{coeff}\prod_{a=1}^{2n}(t-Z_a)\right),
\qquad
q(Y)=H\!\left(\operatorname{coeff}F(t)^2\right).
$$

Then $g$ has separate degree at most $n$, $q=\kappa_2g$ has separate degree at most $2n$, and the established square-power isomorphism makes $g=\kappa_2^{-1}q$ on these complete boxes.

Splitting the $i$th double root changes the degree-$2n$ polynomial to

$$
F(t)^2-\varepsilon_i^2F_i(t)^2.
$$

Thus, if $D_{F_i^2}H$ denotes coefficient directional differentiation at $F^2$ in direction $F_i^2$, with the missing top two coefficients set to zero, one has

$$
h_i=-2D_{F_i^2}H(F^2).
\tag{5}
$$

In homogeneous binary notation the direction is $v^2F_i(u,v)^2$. Substituting (5) in (2) proves the complete normal-response operator

$$
\boxed{
\begin{aligned}
\mathcal N_fq
:={}&-\kappa_2\mathcal S_f^{(2n)}\kappa_2^{-1}q
+2\mathcal S_f^{(n)}q
+\frac12\sum_i f'(Y_i)\partial_{Y_i}q\\
={}&\sum_i f(Y_i)D_{F_i^2}H(F^2).
\end{aligned}}
\tag{6}
$$

This formula is valid for every input $q$ in the full width-$2n$ target box. The inverse is the specified power-map inverse, not an arbitrary polynomial extension. In particular it applies to every $q=h c_r$ in the complete normalization construction.

At distinct roots, the $n$ directions $F_i^2$ form a basis of the normal quotient to the affine square locus. Indeed, the tangent space consists of $2F\dot F$; evaluation at the $Y_i$ kills this space, while $F_i(Y_j)^2$ is diagonal and nonzero for $i=j$. It follows that $\mathcal N_{t^k}q$ for $0\le k<n$ determines every normal derivative by the ordinary Vandermonde inverse. When applying that inverse, its root-dependent coefficients are held fixed; they are not differentiated inside (6).

## Complete response of the descended row equation

Retain an arbitrary homogeneous source $Q$ of coefficient degree $n$ and write its actual incidence pullback as

$$
Q((t-x)F(t))=\sum_{r=0}^{n}f_r(a)x^r,
\qquad
c_r(a)=\frac{(-1)^r f_r(a)}{\binom{2n}{r}}.
$$

For a fixed nonzero homogeneous $h(a)$ of degree $n$, define

$$
H_{h,r}=\alpha_n^{-1}(h c_r),\qquad
\Theta_h(Q)=\sum_{r=0}^{n}B_rH_{h,r}.
$$

Let

$$
A_{f,r}(Y)=\sum_i f(Y_i)[t^{2n-r}]F_i(t)^2.
$$

Differentiating the complete expression for $\Theta_h$, including every $H_{h,r}$, gives

$$
\boxed{
\sum_i f(Y_i)D_{F_i^2}\Theta_h(Q)(F^2)
=h(F)\sum_{r=0}^{n}c_r(F)A_{f,r}(Y)
+\sum_{r=0}^{n}b_r(F)\mathcal N_f(hc_r)(Y).}
\tag{7}
$$

The second term is the exact normal correction from the inverse square map. Formula (6) makes it an explicit transported first-order operator on the complete coefficient data; replacing it by tangent differentiation would change (7).

If $Q$ is an actual fixed-row kernel, then $\Theta_h(Q)\in I_{n+1}$ and all tangent derivatives already vanish along the square locus. Equations (6)–(7) for $f=1,t,\ldots,t^{n-1}$ account for all remaining normal directions. If their right sides were proved zero on the squarefree chart, every first coefficient derivative of $\Theta_h(Q)$ would lie in $I_n$. The inherited no-equation theorem gives $I_n=0$, so all those derivatives would be zero polynomials and the positive-degree polynomial $\Theta_h(Q)$ itself would be zero.

This last implication avoids identifying a symbolic square with the ordinary ideal square. Its missing premise is still the vanishing of the full right side of (7). Symmetric descent and the actual cubic-gauge Wronskian condition have not been shown to force that vanishing. Nor is zero $\Theta_h(Q)$ by itself used here to conclude $Q=0$ without controlling the kernel of the relation lift.

The new result is the exact all-source normal operator (6) and complete correction formula (7), together with the full folding identity (4). The square-power maximal-rank theorem and the earlier source descent criterion remain inherited setup. No complete rectangle injection or RC conclusion is claimed.
