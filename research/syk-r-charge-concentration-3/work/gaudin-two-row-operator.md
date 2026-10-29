# Explicit terminal Jack operator and a signed bulk minor

Date: 2026-10-28. Status: the complete two-row operator and the asymptotic negative-minor theorem below are proved; independent review pending. They do not determine the boundary-to-interior observation required for gamma.

The terminal structure in [gaudin-residual-observation.md](gaudin-residual-observation.md) is an actual pentadiagonal block, not a formal truncation. This note evaluates it by uniform Jack ladder formulas. They also show that a straightforward totally nonnegative factorization is unavailable, including after the saved boundary Schur correction.

## The exact two-row norm and ladder

Let \(\mathsf P_{a,b}\) denote the monic Jack polynomial of parameter \(1/2\), with partition \((a,b)\), \(a\ge b\ge0\). Put \(m=a-b\), and define

\[
u(m)=\frac{m(m+3)}{(m+1)(m+2)}.
\]

Use the stable Fock norm, restricted to the orthogonal span of diagrams having at most two rows. The exact norm is

\[
\boxed{
\|\mathsf P_{a,b}\|_{1/2}^2
=\frac{m+3}{(a+3)(m+1)(b+1)}.
}
\tag{1}
\]

The input is the leading-coefficient and norm product in
[Stanley, Theorems 5.6 and 5.8](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf).
For these two rows, its quotient telescopes as

\[
\prod_{j=1}^{b}\frac{a-j+3}{a-j+4}\,
\prod_{j=b+1}^{a}\frac{a-j+1}{a-j+2}\,
\prod_{j=1}^{b}\frac{b-j+1}{b-j+2},
\]

which is (1). Empty products are one.

Write \(S=x+y\), \(V=xy\) in two variables, and denote compressed multiplication by these polynomials by \(\mathsf S,\mathsf V\). Then

\[
\boxed{
\begin{aligned}
\mathsf S\mathsf P_{a,b}
&=\mathsf P_{a+1,b}+u(m)\mathsf P_{a,b+1},\\
\mathsf V\mathsf P_{a,b}
&=\mathsf P_{a+1,b+1}.
\end{aligned}}
\tag{2}
\]

Invalid partitions are omitted; in particular \(u(0)=0\) handles the equal-row boundary. One proof uses
\(\mathsf P_{a,b}(x,y)=V^bq_m(x,y)/(m+1)\), where

\[
\sum_{r\ge0}q_r(x,y)t^r=(1-St+Vt^2)^{-2}.
\]

The full-column Pieri rule proves the factor \(V^b\), and the one-row normalization fixes \(m+1\). Differentiating this generating function gives

\[
(m+1)q_{m+1}=(m+2)S q_m-(m+3)Vq_{m-1},
\]

hence (2).

Taking the actual stable Fock adjoints using (1) yields

\[
\boxed{
\begin{aligned}
\mathsf S^*\mathsf P_{a,b}
&=
u(m)\frac{a+2}{a+3}\mathsf P_{a-1,b}
+\frac b{b+1}\mathsf P_{a,b-1},\\
\mathsf V^*\mathsf P_{a,b}
&=
\frac{(a+2)b}{(a+3)(b+1)}
\mathsf P_{a-1,b-1}.
\end{aligned}}
\tag{3}
\]

These rules include every wall by the same zero-coefficient/invalid-partition convention. All nonzero coefficients are positive and at most one.

## Every retained channel of the actual block

The complete symmetric and elementary doubled-alphabet polynomials in two variables are

\[
\begin{array}{c|c|c}
r&q_r=h_r[2X]&E_r=e_r[2X]\\ \hline
0&1&1\\
1&2S&2S\\
2&3S^2-2V&S^2+2V\\
3&4S^3-6SV&2SV\\
4&5S^4-12S^2V+3V^2&V^2.
\end{array}
\tag{4}
\]

One has \(E_r=0\) in two variables for \(r>4\).

For fixed total degree \(p\), let \(C_p\) be the principal block of the actual \(T_{p-1}\) on diagrams with exactly two rows. Then

\[
\boxed{
C_p
=
\left.
\sum_{r=0}^{\min(4,p-1)}
\binom{2p-2}{r}^{-1}
E_r(\mathsf S,\mathsf V)\,
q_r(\mathsf S^*,\mathsf V^*)
\right|_{\text{exactly two rows}}.
}
\tag{5}
\]

The same parameter \(p\) is retained in every coefficient; it is not lowered in intermediate degrees.

Formula (5) is exact. Horizontal Jack removal never increases row count, so \(d_r=h_r^\perp\) sends a two-row Jack vector into the at-most-two-row span. On this span it is the stable-Fock adjoint of compressed multiplication by \(q_r\), which is precisely the second factor in (5). Subsequent multiplication by \(E_r\), followed by projection to two-row diagrams, is its ordinary two-variable multiplication. Higher-row terms cannot re-enter during multiplication. Thus no projection defect was discarded.

Label the basis by \(\lambda(s)=(p-s,s)\), \(1\le s\le\lfloor p/2\rfloor\). The operator is pentadiagonal: an output row gains at most two boxes from \(E_r\), while the intermediate partition is contained in the input. Since the total degree is unchanged, both row changes lie between \(-2\) and \(2\).

## Exact bulk limits

Take the symbolic family \(p=4m\) and indices \(s=m+O(1)\), with a fixed bounded integer offset. Both row lengths and their gap tend to infinity. Every nonzero ladder coefficient in (2)--(3) then tends to one.

Consequently the actual entries satisfy

\[
\boxed{
\begin{aligned}
(C_p)_{s,s}&=1+O(p^{-1}),\\
p(C_p)_{s,s\pm1}&\longrightarrow2,\\
p^2(C_p)_{s,s\pm2}&\longrightarrow\frac32.
\end{aligned}}
\tag{6}
\]

The limits include all channels in (5). For displacement one, the leading term is the \(r=1\) contribution
\(4\binom{2p-2}{1}^{-1}\mathsf S\mathsf S^*\).
For displacement two, the leading term is the \(r=2\) contribution: the two removals occur in one row and the two additions in the other, giving coefficient
\(3\binom{2p-2}{2}^{-1}\).
Channels \(r=3,4\) have bounded ladder coefficients and scalar size \(O(p^{-3})\), \(O(p^{-4})\), so they remain in the exact formula and disappear only in these stated leading limits. There are no farther bands.

## A negative actual minor

Consider the \(5\times5\) shifted minor with rows

\[
s,s+1,s+2,s+3,s+4
\]

and columns

\[
s+1,s+2,s+3,s+4,s+5,
\qquad s=m,\quad p=4m.
\]

Multiply its entry in row offset \(i\), column offset \(j\), by \(p^{j-i+1}\). The determinant is multiplied by \(p^5\). Equation (6) makes the scaled matrix converge to the tridiagonal matrix with diagonal \(2\), superdiagonal \(3/2\), and subdiagonal \(1\). All deeper lower entries tend to zero, and all entries above the superdiagonal are zero.

If \(d_k\) is the determinant of its leading \(k\times k\) piece, then

\[
d_0=1,\qquad d_1=2,\qquad
d_k=2d_{k-1}-\frac32d_{k-2}.
\]

This gives \(d_5=-5/2\). Therefore

\[
\boxed{
p^5\det(C_p)_{\{s,\ldots,s+4\},\,\{s+1,\ldots,s+5\}}
\longrightarrow-\frac52.
}
\tag{7}
\]

In particular this actual minor is negative for all sufficiently large members of the symbolic family \(p=4m\). No finite-\(p\) matrix or numerical rank was evaluated.

The exact canonical two-row tail pivot is

\[
D_p=C_p-u\,t^{-1}v^{\mathsf t},
\]

where the correction is supported only at the two boundary shapes
\((p-1,1)\), \((p-2,2)\), as proved in the residual-observation note. The bulk minor in (7) avoids those rows and columns for all sufficiently large \(m\), so it is identical for \(D_p\). Thus (7) retains the actual boundary Schur correction.

This proves that neither the original terminal block nor that canonical pivot is totally nonnegative in the natural two-row ordering. Positive diagonal row or column gauges cannot change the sign of the minor. A factorization into totally nonnegative matrices, including nonnegative bidiagonal factors, is therefore unavailable in those coordinates.

## Scope of the obstruction

The argument does not assert singularity of \(C_p\), \(D_p\), or the critical map. Both terminal blocks retain their accepted accretivity and invertibility. It excludes a specific ordinary total-positivity route to their inverse signs.

The companion [two-row Green-function theorem](gaudin-two-row-green.md) uses the same complete operator to control every fixed-distance interior inverse entry. Neither result computes the boundary-to-interior observation at distance growing with \(p\), which is what the full gamma recurrence needs. A different signed cone, a non-diagonal factorization, or a nonlocal boundary formula remains possible.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
