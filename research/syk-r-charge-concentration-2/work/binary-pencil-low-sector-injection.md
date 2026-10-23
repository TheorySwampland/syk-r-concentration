# Binary-pencil injection in the first two sectors

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theorem for source degree zero and one, together with an exact divided-difference reformulation in every source degree; not independently reviewed. The assertion for arbitrary binary forms in source degree at least two remains unproved here. No new RC range is claimed.

The unit [entry](../ENTRY.md) was reread in full. No finite parameter instance, numerical multiplication rank, or enumeration was used. This is an auxiliary result for diagonal pencils; it does not remove the actual cycle and boundary constraints in the [four-variable construction](four-variable-cubic-extension.md).

## Statement

Let

\[
R_\ell=\mathbb C[z_1,\ldots,z_\ell]/(z_1^2,\ldots,z_\ell^2),
\qquad
L_0=\sum_i z_i,
\qquad L_1=\sum_i\lambda_i z_i,
\tag{1}
\]

where the \(\lambda_i\in\mathbb C\) are pairwise distinct. Give each \(z_i\) degree one.

**Theorem.** For every nonzero homogeneous binary form \(f(X,Y)\) of degree \(s\ge0\), multiplication by \(f(L_0,L_1)\) is injective in both of the following ranges:

\[
\begin{aligned}
(R_\ell)_0&\longrightarrow(R_\ell)_s
&&\text{if }\ell\ge s+1,\\
(R_\ell)_1&\longrightarrow(R_\ell)_{s+1}
&&\text{if }\ell\ge s+3.
\end{aligned}
\tag{2}
\]

In particular, the requested boundary \(\ell=2j+s+1\) holds for every \(s\) when \(j=0\) or \(j=1\). The parameter points need not be real or generic beyond pairwise distinctness.

## Binary interpolation

For

\[
f(X,Y)=\sum_{r=0}^s c_rX^{s-r}Y^r,
\]

define the linear functional \(\mathcal L_f\) on \(\mathbb C[t]_{\le s}\) by

\[
\mathcal L_f(t^{s-r})=(-1)^r(s-r)!r!c_r.
\tag{3}
\]

For an \(s\)-subset \(U\), the coefficient of \(z_U\) in \(f(L_0,L_1)\) is exactly

\[
\mathcal L_f\!\left(\prod_{i\in U}(t-\lambda_i)\right).
\tag{4}
\]

Indeed, the coefficient of \(z_U\) in \(L_0^{s-r}L_1^r\) is \((s-r)!r!e_r(\lambda_U)\), which gives (4).

**Interpolation lemma.** For every \(0\le d\le\ell-1\), the substitution

\[
\mathbb C[X,Y]_d\longrightarrow(R_\ell)_d,
\qquad g\longmapsto g(L_0,L_1),
\tag{5}
\]

is injective.

To prove this, retain any \(d+1\) variables and put \(P(t)=\prod_{i=1}^{d+1}(t-\lambda_i)\). The \(d+1\) polynomials \(P(t)/(t-\lambda_i)\) form a basis of \(\mathbb C[t]_{\le d}\): evaluation at the distinct points gives a diagonal matrix with nonzero entries. Formula (4) therefore detects every nonzero functional \(\mathcal L_g\), proving (5). This proves the first line of (2).

## Divided-difference reformulation

Now fix arbitrary \(j\ge0\) and the exact relation

\[
\ell=2j+s+1.
\tag{6}
\]

Write \(P(t)=\prod_{i=1}^{\ell}(t-\lambda_i)\). Extend \(\mathcal L_f\) arbitrarily to \(\mathbb C[t]_{\le\ell-1}\), set

\[
w_i=\mathcal L_f\!\left(\frac{P(t)}{t-\lambda_i}\right),
\tag{7}
\]

and let \(w(t)\) be the unique polynomial of degree at most \(\ell-1\) taking these values at the \(\lambda_i\). For distinct nodes, use the convention

\[
w[\lambda_U]
=\sum_{i\in U}
\frac{w_i}{\prod_{a\in U\setminus\{i\}}(\lambda_i-\lambda_a)}.
\tag{8}
\]

For \(|U|=2j+1\), partial fractions give the exact identity

\[
\frac{P(t)}{\prod_{i\in U}(t-\lambda_i)}
=\sum_{i\in U}
\frac{1}{\prod_{a\in U\setminus\{i\}}(\lambda_i-\lambda_a)}
\frac{P(t)}{t-\lambda_i}.
\tag{9}
\]

Applying the extended functional shows that the original multiplier coefficient on the complementary \(s\)-subset is \(w[\lambda_U]\).

The top-degree pairing identifies \((R_\ell)_{j+s}\) with \((R_\ell)_{j+1}^*\). In the squarefree bases, the multiplication matrix is consequently

\[
\boxed{\qquad
M_f(T,S)=
\begin{cases}
w[\lambda_{S\cup T}],&S\cap T=\varnothing,\\
0,&S\cap T\ne\varnothing,
\end{cases}
\quad |S|=j,\ |T|=j+1.
\qquad}
\tag{10}
\]

This includes all factorial normalizations through (3).

Changing the extension in (7) changes \(w\) by a polynomial of degree at most \(2j-1\). Conversely, that is the entire ambiguity: vanishing of every divided difference on \(2j+1\) nodes forces the interpolating values to come from a polynomial of degree at most \(2j-1\). Thus (7) identifies the binary coefficient space with

\[
\mathbb C[t]_{\le\ell-1}/\mathbb C[t]_{\le2j-1},
\tag{11}
\]

where the denominator is zero when \(j=0\). In particular, \(f\ne0\) corresponds to a nonzero class in (11). One can also see injectivity directly by fixing \(2j\) excluded indices and applying the interpolation lemma to the remaining \(s+1\) points.

## Degree-one proof

Take \(j=1\), so \(\ell=s+3\), and suppose

\[
h=\sum_i h_i z_i,
\qquad f(L_0,L_1)h=0.
\]

By (10), for every pair \(a\ne b\),

\[
\sum_{c\notin\{a,b\}}h_c\,w[\lambda_a,\lambda_b,\lambda_c]=0.
\tag{12}
\]

Put

\[
T_a=\sum_{c\ne a}h_c\,w[\lambda_a,\lambda_c].
\tag{13}
\]

The divided-difference recursion applied to (12) gives

\[
T_a-T_b=(h_b-h_a)w[\lambda_a,\lambda_b].
\]

Equivalently,

\[
(\lambda_a-\lambda_b)(T_a-T_b)
+(w_a-w_b)(h_a-h_b)=0
\qquad(a\ne b).
\tag{14}
\]

Let \(p_a=(\lambda_a,w_a)\in\mathbb C^2\) and \(v_a=(T_a,h_a)\in\mathbb C^2\). Then (14) says

\[
(p_a-p_b)\mathbin{\cdot}(v_a-v_b)=0
\tag{15}
\]

for the nondegenerate bilinear dot product over \(\mathbb C\). Since \(f\ne0\), (11) says that the values \(w_a\) are not affine functions of \(\lambda_a\). The points \(p_a\) therefore affinely span \(\mathbb C^2\).

We use the following elementary complete-graph rigidity fact: if points \(p_a\) affinely span \(\mathbb C^2\) and velocities satisfy (15) for every pair, then

\[
v_a=v_*+A p_a
\]

for a skew-symmetric linear operator \(A\). To verify it, translate one point and its velocity to zero, and choose two independent point differences as a basis. The equations for these two points and their pair make the linear map sending them to their velocities skew-symmetric. The equations against that basis then determine every remaining velocity by nondegeneracy of the dot product. This proof is algebraic and does not use positivity or a real ordering of the nodes.

Consequently, for constants \(b,c\in\mathbb C\),

\[
h_a=b-c\lambda_a,
\qquad h=bL_0-cL_1.
\tag{16}
\]

If \(h\ne0\), the formal binary form \((bX-cY)f(X,Y)\) is nonzero and has degree \(s+1=\ell-2\). The interpolation lemma says its value at \((L_0,L_1)\) is nonzero, contradicting the assumed relation. Hence \(h=0\), proving degree-one injectivity at the exact boundary.

For \(\ell>s+3\), a nonzero \(h\) remains nonzero after retaining a suitable \(s+3\)-subset of the variables. Projecting a hypothetical relation to that squarefree subalgebra contradicts the boundary case. This proves the second line of (2).

## Remaining condition

For \(j\ge2\), the exact unresolved assertion is that (10) has zero kernel for every nonzero class \([w]\) in (11). The degree-one reduction turns its kernel equations into ordinary complete-graph rigidity; an exact higher-degree rigidity argument has not been obtained.

The theorem proves two infinite source-degree families and supplies the full divided-difference matrix in every degree. It does not establish the all-\(j\) binary-pencil claim, a uniform four-multiplier row theorem, or an exclusion of actual nonboundary \(\beta\)-cycle tuples.
