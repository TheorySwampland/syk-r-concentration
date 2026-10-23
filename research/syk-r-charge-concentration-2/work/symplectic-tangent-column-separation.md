# Symplectic tangent column separation

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform collective separation theorem, not independently reviewed. The number of actual symplectic-power columns is quadratic in \(q\). Separation by four columns and RC remain unproved.

The unit [entry](../ENTRY.md) was read in full. No finite exterior-complex instance, enumeration, or numerical rank certificate was used. The argument combines the [almost-Lefschetz injection](symplectic-almost-lefschetz.md) with actual division primitives. It improves the exponential column count in [moving symplectic separation](moving-symplectic-column-separation.md).

## Statement

Let \(q\ge5\) be odd, and put
\[
s=\frac{q-3}{2},\qquad m=3q-1,\qquad n=\frac m2.
\]
There is a nonempty Zariski open of coefficients \(\beta\in\Lambda^qW\), \(\dim W=m\), with the following property. For every symplectic form \(\omega\), choose a Darboux basis
\[
e_1,f_1,\ldots,e_n,f_n,
\qquad \omega=\sum_{i=1}^n e_if_i.
\]
Let \(\eta_1,\ldots,\eta_M\), \(M=\binom m2\), be the decomposable monomial basis of \(\Lambda^2W\) in this ordered basis, and set
\[
D_j=(\omega+\eta_j)^s\qquad(1\le j\le M).
\]
Every \(\omega+\eta_j\) is symplectic. These actual multipliers satisfy the ambient boundary-alignment identity
\[
\boxed{
\left\{a\in\Lambda^{q+1}W:
D_ja\in\beta\Lambda^{q-2}W\ \text{for every }j\right\}
=\beta W.
}
\tag{1}
\]
In particular,
\[
\boxed{
H_\beta^{q+1}\longrightarrow
\bigl(H_\beta^{2q-2}\bigr)^M,
\qquad [a]\longmapsto([D_ja])_{j=1}^M,
\quad\text{is injective}.
}
\tag{2}
\]
A generic tuple of \(M=\binom{3q-1}{2}\) symplectic powers also has this joint injectivity property. The theorem includes \(q=5\), where the shared factor below is the identity.

Since (1) does not assume that \(a\) is a cycle, it gives the stronger ambient quotient injection
\[
\frac{\Lambda^{q+1}W}{\beta W}
\longrightarrow
\left(\frac{\Lambda^{2q-2}W}{\beta\Lambda^{q-2}W}\right)^M.
\tag{2a}
\]
The restricted tangent construction below reduces the number of columns further to \(1+\binom{2q-2}{2}\), with the same ambient conclusion.

## Quadratic division

Assume multiplication by \(\beta\) is injective through degree \(q-1\), as supplied by the accepted lower-gap open. The following actual colon identity is useful independently of the symplectic form:
\[
\boxed{
c\in\Lambda^{2q-4}W,\qquad
c\Lambda^2W\subseteq\beta\Lambda^{q-2}W
\quad\Longrightarrow\quad
c\in\beta\Lambda^{q-4}W.
}
\tag{3}
\]

Indeed, injectivity in degree \(q-2\) gives unique primitives and a linear map
\[
T:\Lambda^2W\longrightarrow\Lambda^{q-2}W,
\qquad c\eta=\beta T(\eta).
\]
For a nonzero decomposable \(\eta=uv\), multiplication by \(u\) or \(v\) gives
\[
\beta\,uT(uv)=\beta\,vT(uv)=0.
\]
The forms following \(\beta\) have degree \(q-1\). Injectivity therefore implies \(uT(uv)=vT(uv)=0\), so \(T(uv)\) is divisible by \(uv\).

This divisibility and linearity force \(T(\eta)=\eta h\) for one \(h\in\Lambda^{q-4}W\). To verify this directly, fix an exterior basis. For each \((q-4)\)-subset \(J\), and each two-subset \(I\) disjoint from \(J\), record the coefficient of \(e_Ie_J\) in \(T(e_I)\), normalized by that wedge order. Divisibility for the decomposable sum \(e_i(e_j+e_k)\) equates these coefficients for two-subsets differing by one exchange, provided all three indices avoid \(J\). The graph of two-subsets avoiding \(J\) is connected. Hence the coefficient depends only on \(J\). These coefficients define the asserted common \(h\).

It follows that \((c-\beta h)\Lambda^2W=0\). Since \(\deg(c-\beta h)=2q-4\le m-2\), multiplication by all two-forms detects this element: otherwise its product with every complementary-degree form would vanish, contradicting the perfect top-wedge pairing. Thus \(c=\beta h\), proving (3). No cycle assumption on \(c\) was used.

## The tangent multiplier space

Choose \(\beta\) in the common nonempty open of the lower-gap theorem and the almost-Lefschetz theorem. When \(q\ge7\), its \(t=1\) ambient assertion gives, for every symplectic \(\omega\),
\[
\omega^{s-1}a\in\beta\Lambda^{q-4}W,
\quad a\in\Lambda^{q+1}W
\quad\Longrightarrow\quad a\in\beta W.
\tag{4}
\]
For \(q=5\), one has \(s-1=0\) and \(q-4=1\), so (4) is the identity implication and requires no additional theorem.

Suppose now that
\[
\omega^{s-1}\eta a\in\beta\Lambda^{q-2}W
\qquad\text{for every }\eta\in\Lambda^2W.
\]
Apply (3) to \(c=\omega^{s-1}a\), then apply (4). This gives
\[
\boxed{
\bigl(\omega^{s-1}\Lambda^2W\bigr)a
\subseteq\beta\Lambda^{q-2}W
\quad\Longrightarrow\quad a\in\beta W.
}
\tag{5}
\]
Thus one tangent multiplier space already separates all nonboundary source forms. In particular, its action remains faithful on the kernel of the base column \(\omega^s\).

## Realization by symplectic powers

Each monomial \(\eta_j\) has square zero, so
\[
(\omega+\eta_j)^s
=\omega^s+s\omega^{s-1}\eta_j.
\tag{6}
\]
Every perturbed form is symplectic. If \(\eta_j=e_if_i\), its coefficient in the Darboux expression doubles, and all other coefficients stay nonzero. For every other basis monomial, \(\omega^{n-1}\eta_j=0\). Consequently
\[
(\omega+\eta_j)^n=\omega^n\ne0
\]
in this second case, proving nondegeneracy directly.

The base multiplier is already in the span of these \(M\) powers: summing (6) over the \(n\) Darboux-pair monomials gives
\[
\sum_{i=1}^n(\omega+e_if_i)^s
=(n+s)\omega^s.
\tag{7}
\]
Since \(n+s\ne0\), equations (6) and (7) yield the exact spanning identity
\[
\operatorname{span}\{D_1,\ldots,D_M\}
=\omega^{s-1}\Lambda^2W.
\tag{8}
\]
Equation (5) now proves (1); the reverse inclusion in (1) follows because the multipliers have even degree. Restriction to cycles proves (2).

For fixed \(\beta\), joint injectivity is an open rank condition on the tuple of symplectic forms. The explicit tuple above makes that open nonempty, so a generic tuple of the stated length also works. The coefficient hypotheses are a common nonempty open and hold simultaneously for every symplectic \(\omega\), rather than only after choosing a new coefficient for each form.

## Restricted tangent corollary

In fact,
\[
\boxed{\qquad 1+\binom{2q-2}{2}\quad\text{actual symplectic-power columns suffice}.\qquad}
\tag{9}
\]
Fix any subspace \(U\subset W\) of dimension \(2q-2\), choose a basis \(u_1,\ldots,u_{2q-2}\), and use the base column \(D_0=\omega^s\) together with
\[
D_{ij}=(\omega+t_{ij}u_i u_j)^s,
\qquad i<j.
\]
Choose each \(t_{ij}\ne0\) so that its perturbed two-form is symplectic. Such choices exist: the top power of \(\omega+t u_i u_j\) is affine in \(t\) and nonzero at \(t=0\), so at most one scalar is excluded.

The needed relative version of (3) is
\[
c\Lambda^2U\subseteq\beta\Lambda^{q-2}W,
\qquad c\in\Lambda^{2q-4}W
\quad\Longrightarrow\quad c\in\beta\Lambda^{q-4}W.
\tag{10}
\]
Unique primitives again define \(T:\Lambda^2U\to\Lambda^{q-2}W\). Lower-gap injectivity makes \(T(uv)\) divisible by \(uv\). The coefficient argument from (3) still gives \(T(\eta)=\eta h\) for a single \(h\in\Lambda^{q-4}W\), allowing its factors outside \(U\). In detail, extend the basis of \(U\) to \(W\), and fix an arbitrary correction support \(J\) of size \(q-4\). The coefficients indexed by two-subsets of \(U\) avoiding \(J\) agree along their exchange graph. This graph is connected because there are at least
\[
\dim U-|J|\ge(2q-2)-(q-4)=q+2
\]
available basis vectors in \(U\). Thus the same reconstruction applies to every correction support, including those meeting \(W\setminus U\).

Now \((c-\beta h)\Lambda^2U=0\). A monomial annihilated by every two-form in \(U\) must contain at least \(\dim U-1=2q-3\) factors from \(U\): otherwise two omitted basis vectors give a nonzero product. Applying this to the coefficients of \(c-\beta h\) forces it to vanish, since its total degree is only \(2q-4\). This proves (10).

If a source form \(a\) maps to boundaries under all the displayed columns, subtract its base-column condition from each perturbation condition. The square-zero expansion gives
\[
(\omega^{s-1}a)\Lambda^2U\subseteq\beta\Lambda^{q-2}W.
\]
Equation (10), followed by (4), forces \(a\in\beta W\). This proves (9), including the ambient quotient injection (2a) with \(M\) replaced by \(1+\binom{2q-2}{2}\). Openness again gives the same conclusion for a generic tuple of that length. No cycle assumption was used in the restricted argument either.

## Remaining four-column question

The previous separation bound \(1+\binom{3q-1}{q-2}-(3q-1)\) remains valid. The new construction first gives exactly \(\binom{3q-1}{2}\) Darboux perturbation columns, and its restricted version improves the sufficient count to \(1+\binom{2q-2}{2}\). Both use one shared symplectic factor and actual decomposable perturbations.

The divisibility argument uses the two-form multiplier space of \(W\) or of the specified subspace \(U\). It does not show that four members suffice, nor does it control cancellation in the separate four-term row map of the cubic extension. The remaining task is to compress this faithful tangent action to four actual columns, or to prove another collective statement of that strength. No new RC range follows here.
