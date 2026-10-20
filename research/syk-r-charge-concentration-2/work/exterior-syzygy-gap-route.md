# Exterior second-syzygy gap

Date: 2026-10-20. Status: proved reduction and precise geometric target; no new vanishing theorem or RC case. This note concerns the actual principal quotient by one odd form, with all multiplication maps induced by the same coefficient. It is separate from the coefficient-space acyclicity comparison in the [earlier sheaf note](geometric-sheaf-note.md) and from the linear-annihilator continuation.

The first uniform missing statement at \(N=3q+3\) is equivalent to
\[
\beta^E_{2,\,2q+1}\bigl(E/(C)\bigr)=0.
\tag{1}
\]
The reduction below identifies this Betti number with one explicit graded piece of a BGG homology module. Its Cartan presentation uses only three quotient spaces whose dimensions are already fixed by the accepted lower-degree vanishing. Their multiplication structure remains the unproved input.

## Minimal generator

Let \(E=\Lambda V\), \(\dim V=N>3q\), and let \(q\ge3\) be odd. Write
\[
A=E/(C),\qquad K=\operatorname{Ann}_E(C),\qquad
H=K/(C),\qquad \mathfrak m_E=E_{>0}.
\]
Work on the existing nonempty full-coefficient open where \(H^p=0\) for \(p\le q\), supplied by the [inherited boundary](upstream-synthesis.md). Thus \(K_p=0\) for \(p<q\) and \(K_q=\mathbb C C\). In particular, \(C\) is a minimal generator of \(K\).

Use the positive exterior grading and \(E(-q)_j=E_{j-q}\). The beginning of the minimal presentation of \(A\) gives
\[
\Omega_E^2 A=K(-q),\qquad
\beta^E_{2,\,p+q}(A)
=\dim\bigl(K/\mathfrak m_EK\bigr)_p.
\tag{2}
\]
Set \(\mu_p(H)=\dim(H/\mathfrak m_EH)_p\). Then
\[
\boxed{\ \beta^E_{2,\,p+q}(A)=\delta_{p,q}+\mu_p(H).\ }
\tag{3}
\]
Indeed,
\[
H/\mathfrak m_EH
=K/\bigl((C)+\mathfrak m_EK\bigr).
\]
For \(p>q\), every element of \((C)_p\) lies in \(\mathfrak m_EK\), so the two quotients in that degree agree. Below \(q\), both vanish. In degree \(q\), the only generator of \(K\) is \(C\), and its class is removed in \(H\). This proves (3).

Consequently, the closed-window vanishing for this coefficient is equivalent to the second-Betti gap
\[
\beta^E_{2,j}(A)=
\begin{cases}
1,&j=2q,\\
0,&j\ne2q,
\end{cases}
\qquad j<\frac{N+q}{2}.
\tag{4}
\]
For the lower half, graded Nakayama gives \(H_p=0\) for \(p<(N-q)/2\) exactly when \(\mu_p(H)=0\) there. Top-wedge duality supplies the upper half. Thus proving (4) generically for all remaining \((N,q)\) would prove the universal closed-window statement, hence the specified all-\(N\) RC proposition.

This requires only a finite range of the second syzygy module. It does not ask for \(\operatorname{Ann}(C)=(C)\) in every degree. The latter would force \(H=0\) and
\[
(1+t^q)\operatorname{Hilb}(A,t)=(1+t)^N,
\]
which is impossible for \(q>1\): \(1+t^q\) has roots other than \(-1\).

## First missing degree

At \(N=3q+3\), the strict lower window ends at \(p=q+1\). The inherited open already has \(H^p=0\) for \(p\le q\), so \(H^{q+1}\) consists entirely of minimal generators of the \(E\)-module \(H\). Equation (3) becomes
\[
\boxed{\ h_C^{q+1}=\beta^E_{2,\,2q+1}(A).\ }
\tag{5}
\]
The forced second syzygy in degree \(2q\), arising from \(C^2=0\), is distinct from the unwanted degree-\((2q+1)\) syzygy. Removing the latter is exactly the first uniform gap, including its actual incoming quotient.

## Cartan form

The Cartan resolution of the residue field over \(E\), in characteristic zero, has term \(E(-i)\otimes\operatorname{Sym}^iV\). After tensoring with the right \(E\)-module \(A\), its internal-degree-\(j\) strand has term
\[
\mathcal K_{i,j}=A_{j-i}\otimes\operatorname{Sym}^iV,
\qquad
\delta(a\otimes f)=\sum_{\nu=1}^N a e_\nu\otimes
\frac{\partial f}{\partial x_\nu}.
\tag{6}
\]
The symmetric variables \(x_\nu\) here label the resolution copies of the basis \(e_\nu\). Exterior anticommutation gives \(\delta^2=0\). The resolution follows by tensoring the one-generator resolutions; the derivative factors are nonzero scalars over \(\mathbb C\). Thus its homology is \(\operatorname{Tor}^E(A,\mathbb C)\).

In particular, (5) is the middle homology dimension of the actual three-term complex
\[
A_{2q-2}\otimes\operatorname{Sym}^3V
\xrightarrow{\delta_3}
A_{2q-1}\otimes\operatorname{Sym}^2V
\xrightarrow{\delta_2}
A_{2q}\otimes V.
\tag{7}
\]
Every quotient and arrow in (7) comes from the same \(C\). No coefficient of an arrow is made independent of the others.

The inherited lower gap already determines all three quotient dimensions:
\[
\begin{aligned}
\dim A_{2q-2}&=\binom N{2q-2}-\binom N{q-2},\\
\dim A_{2q-1}&=\binom N{2q-1}-\binom N{q-1},\\
\dim A_{2q}&=\binom N{2q}-\binom Nq+1.
\end{aligned}
\tag{8}
\]
The first two incoming multiplication maps are injective; the third has kernel \(\mathbb C C\). This gives quotient vector bundles on the known lower-gap open before the missing degree is resolved. Equation (7) therefore separates the known vector-space dimensions from a specific remaining module-structure exactness problem. It need not produce smaller numerical matrices.

## BGG target

Now put \(S=\operatorname{Sym}(V^*)\), with irrelevant ideal \(\mathfrak m_S\). Define the linear complex
\[
\mathcal L_C^{-p}=S(-p)\otimes A_p^*,
\qquad
d=\sum_\nu x_\nu e_\nu^\vee,
\tag{9}
\]
where \(e_\nu^\vee:A_p^*\to A_{p-1}^*\) is the transpose of actual right multiplication by \(e_\nu\). Its degree-\(j\) part is the dual of the corresponding Cartan strand, with arrows reversed. This is the explicit Koszul/BGG dictionary; see [Eisenbud–Fløystad–Schreyer, Proposition 2.3(b)](https://arxiv.org/pdf/math/0104203).

For
\[
M_C=H^{\,1-2q}(\mathcal L_C),\qquad j_0=2q+1,
\]
one obtains
\[
\boxed{\ (M_C)_{j_0}\cong
\operatorname{Tor}^E_2(A,\mathbb C)_{2q+1}^*
\cong (H_C^{q+1})^*.\ }
\tag{10}
\]
The two preceding graded pieces of \(M_C\) vanish automatically: they correspond to \(\operatorname{Tor}_0^E(A,\mathbb C)_{2q-1}\) and \(\operatorname{Tor}_1^E(A,\mathbb C)_{2q}\), while \(A\) has its single defining generator in degree \(q\). The question is whether this particular BGG homology module starts strictly after degree \(2q+1\).

This BGG geometry is on \(\mathbb P(V)=\operatorname{Proj}S\), not on the coefficient projective space \(\mathbb P(\Lambda^qV)\). A precise sufficient geometric replacement for (1) is
\[
H^0_{\mathfrak m_S}(M_C)_{j_0}=0,
\qquad
H^0\bigl(\mathbb P(V),\widetilde M_C(j_0)\bigr)=0.
\tag{11}
\]
Indeed, the natural map from \((M_C)_{j_0}\) to the displayed global-section space has kernel \(H^0_{\mathfrak m_S}(M_C)_{j_0}\). Neither condition in (11) is supplied by the current argument.

Sheafification alone loses information relevant to this question. In this very complex, since \(q>1\) and \(A_1=V\),
\[
H^0(\mathcal L_C)=S/(V^*)=\mathbb C,
\]
which disappears after sheafification. Therefore proving a sheaf statement requires separate control of the finite-degree irrelevant torsion; it cannot silently replace (10).

## Scope of the literature

[Eisenbud–Fløystad–Schreyer, Theorem 3.1](https://arxiv.org/pdf/math/0104203) establishes eventual exactness of the linear part of an exterior-algebra resolution. It gives no bound placing that behavior at this second syzygy. Their reciprocity theorem, Theorem 3.7, relates resolution properties on the two sides; it does not first establish the exactness required in (7) or (10).

[Lundqvist–Nicklasson, Question 6.1](https://arxiv.org/html/1803.03563v1#S6) asks for the relevant annihilator equality below the middle, together with stronger endpoint information. Its lower-window part matches the present target, rather than proving it. [Marchesi–Miró-Roig, Question 6.3 and Remark 6.4](https://arxiv.org/html/2501.15635v2#S6) likewise leave the related generic contraction/Hilbert-function problem open. These sources provide the algebraic setting and dictionary, not an authority-based vanishing conclusion.

The concrete next input is an initial-degree estimate for the actual \(M_C\), or the two controls in (11), on a nonempty open of the full coefficient space. A theorem about unconstrained generic matrices, eventual linearity, or incoming codimension alone does not match this requirement. No numerical job or large-array calculation was performed.
