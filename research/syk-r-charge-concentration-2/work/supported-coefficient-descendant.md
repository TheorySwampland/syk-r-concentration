# Supported coefficient descendants and local correction

Date: 2026-10-22. Author: Lacia research team. Status: exact local identities and a necessary action-rank bound; no simultaneous correction or new RC vanishing. The entry was reread in full. No finite-parameter rank computation or instance enumeration was performed.

This continues the [principal hook factorization](upper-torsion-image.md#principal-hook-factorization). It replaces the insufficient residue-field test by an exact test using supported coefficient distributions. Coefficient differentiation then gives a physical action-rank bound, but that bound also holds for ordinary descendants and does not by itself distinguish the correction obstruction.

## Local setting

Use the notation of the hook note: \(q\ge5\) is odd, \(N=3q+3\), \(R=\operatorname{Sym}((\Lambda^qV)^*)\), and \(C\) is the universal form. Let \(\mathfrak p\) be a minimal support prime of \(\mathcal H^{2q+3}\) at which every specialized \(H_C^j\), \(j<q\), vanishes. Put
\[
A=R_{\mathfrak p},\quad \mathfrak m=\mathfrak pA,\quad k=\kappa(\mathfrak p),\quad d=\dim A,
\]
\[
Q=\mathcal H^{2q+3}_{\mathfrak p},\quad
M=\mathcal H^{2q+2}_{\mathfrak p},\quad
T=\operatorname{tors}_A M,\quad L=M/T,\quad
H_{\mathrm{lo}}=\mathcal H^{q+1}_{\mathfrak p},\quad
P_0=\mathcal H^{2q}_{\mathfrak p}.
\]
Here \(Q\) has finite length, \(P_0\) has projective dimension at most one, \(Q=\operatorname{Ext}_A^1(P_0,A)\), and \(H_{\mathrm{lo}}=M^*=L^*\). The accepted coefficient support bound gives \(d\ge\binom{q+2}{q}\), in particular \(d\ge3\). Fix a volume form to suppress determinant factors.

Let
\[
\Psi:M\longrightarrow V^*\otimes Q,\qquad
B=\Psi(M)/\Psi(T).
\tag{1}
\]
The desired simultaneous correction is exactly \(B=0\).

## Full supported-coefficient criterion

Set \(I=H_{\mathfrak m}^d(A)\), an injective hull of \(k\), and write \(D(-)=\operatorname{Hom}_A(-,I)\). Define actual principal cohomology with these coefficients by
\[
H_I^j=H^j(\Lambda^\bullet V\otimes I,C\wedge-).
\]
Exactness of \(D\), together with top-wedge pairing, gives
\[
H_I^q=D(Q),\qquad H_I^{q+1}=D(M).
\tag{2}
\]
The dual of \(M\to H_{\mathrm{lo}}^*\), whose image is \(L\), identifies
\[
D(L)=\operatorname{im}\bigl[H_{\mathrm{lo}}\otimes I\longrightarrow H_I^{q+1}\bigr].
\]
The tensor description uses the natural isomorphism \(F\otimes I\cong D(F^*)\) for finitely presented \(F\), which follows by dualizing a finite free presentation using injectivity of \(I\).

The dual of \(\Psi\) is aggregate vector multiplication. Therefore, with \(J=V\cdot H_I^q\),
\[
\boxed{
D(B)=J\cap D(L)
=\bigl(V\cdot H_I^q\bigr)\cap
\operatorname{im}\bigl[H_{\mathrm{lo}}\otimes I\longrightarrow H_I^{q+1}\bigr].
}
\tag{3}
\]
Indeed, \(D(\Psi(M))\) is the image \(J\) in \(D(M)\); the functionals vanishing on \(\Psi(T)\) are exactly those whose pullbacks to \(M\) vanish on \(T\).

Both relevant universal upper cohomology modules commute with specialization, as proved in the hook note. Consequently
\[
\operatorname{soc}_A H_I^{q+1}=H_{C_{\mathfrak p}}^{q+1},\qquad
\operatorname{soc}_A D(L)=E_{\mathfrak p}:=(L\otimes_Ak)^*.
\]
Define the saturated descendant space
\[
W_{\mathfrak p}=\operatorname{soc}_A J
\subset H_{C_{\mathfrak p}}^{q+1}.
\]
Since \(D(B)\) has finite length, it is zero exactly when its socle is zero. Thus
\[
\boxed{B=0\quad\Longleftrightarrow\quad W_{\mathfrak p}\cap E_{\mathfrak p}=0.}
\tag{4}
\]
This is an exact replacement for the earlier necessary condition using only \(V H_{C_{\mathfrak p}}^q\). That ordinary descendant space lies in \(W_{\mathfrak p}\), but a product of a higher distribution layer can also land in the socle.

Only a finite coefficient thickening is needed: if \(\mathfrak m^sQ=0\), set \(I_s=D(A/\mathfrak m^s)\). The reduced two-term strands give
\[
H^q(C\otimes I_s)=D(Q),\qquad
H^{q+1}(C\otimes I_s)=D(M/\mathfrak m^sM)\subset D(M).
\]
Hence \(I_s\) already computes \(J\) and \(W_{\mathfrak p}\). This is a symbolic local criterion, not a proposal for finite-\((q,N)\) computation.

## Derivative constraint and Betti bound

Every original coefficient derivation \(\partial_{c_I}\) extends to \(A\) and to the localizations in a Čech model for \(H_{\mathfrak m}^d(A)\). It commutes with the Čech maps and therefore acts on \(I\). On the full principal complex,
\[
[\partial_{c_I},C\wedge-]=e_I\wedge-.
\]
For a cycle \(x\), this says \(e_Ix=-C\,\partial_{c_I}x\). Thus all degree-\(q\) exterior products act trivially on \(H_I^\bullet\). In particular,
\[
\boxed{\Lambda^{q-1}V\cdot J=0.}
\tag{5}
\]
No induced action of \(\partial_{c_I}\) on principal cohomology is asserted: \(\partial_{c_I}x\) need not itself be a cycle.

At degree \(2q\), the reduced principal strand gives
\[
\mathcal H^{q+3}_{\mathfrak p}=P_0^*,\qquad
H_I^{2q}=D(P_0^*),\qquad
H_{C_{\mathfrak p}}^{2q}=P_0\otimes_Ak.
\]
The map from physical cohomology into the socle of \(H_I^{2q}\) is therefore the evaluation map
\[
\epsilon:P_0\otimes_Ak\longrightarrow(P_0^*\otimes_Ak)^*.
\tag{6}
\]
Its kernel has dimension
\[
\boxed{\dim_k\ker\epsilon=\beta_1^A(Q),\qquad
\beta_1^A(Q)=\dim_k\operatorname{Tor}_1^A(Q,k).}
\tag{7}
\]
To see this, reduce the dual principal presentation to a minimal presentation \(F_1\xrightarrow{a}F_0\to Q\to0\), splitting off redundant relation columns. Transposition gives
\[
P_0\cong\operatorname{coker}(a^*:F_0^*\to F_1^*)\oplus A^f.
\]
Minimality gives \(\ker a\subset\mathfrak mF_1\). Thus every functional on the transposed summand takes values in \(\mathfrak m\), so its residue evaluation is zero, whereas the free summand evaluates perfectly. Since \(a\) has entries in \(\mathfrak m\), the residue dimension of the transposed summand is \(\operatorname{rank}F_1=\beta_1^A(Q)\).

For every \(\alpha\in W_{\mathfrak p}\), equation (5) and compatibility of multiplication with \(k\hookrightarrow I\) put its entire physical \((q-1)\)-form action in \(\ker\epsilon\). Hence
\[
\boxed{
\operatorname{rank}_k\!\left[
\Lambda^{q-1}V\longrightarrow H_{C_{\mathfrak p}}^{2q},
\quad\omega\longmapsto[\omega\alpha]
\right]\le\beta_1^A(Q).
}
\tag{8}
\]
If \(B\ne0\), equation (4) supplies a nonzero \(\alpha\in W_{\mathfrak p}\cap E_{\mathfrak p}\), so (8) is a necessary physical constraint on an actual correction obstruction. It does not assume that \(\alpha\) is the specialization of a universal lower cycle.

## First jet and higher layer

The bound has an important limitation. Let
\[
\lambda:\operatorname{Tor}_1^A(Q,k)
\longrightarrow(\mathfrak m/\mathfrak m^2)\otimes(Q/\mathfrak mQ)
\tag{9}
\]
be the linear part of the minimal presentation \(a\). Under (7), its dual is the physical first-order deformation map
\[
\kappa:\bigl(\Lambda^qV\bigr)\otimes H_{C_{\mathfrak p}}^q
\longrightarrow\ker\epsilon,\qquad
D\otimes[\eta]\longmapsto[D\eta],
\tag{10}
\]
with coefficient directions projected to the normal space of \(\mathfrak p\). This follows by differentiating the reduced principal matrix; differentiating the invertible changes used to cancel unit blocks only adds terms vanishing on the physical kernel or in the physical cokernel. Tangential directions act trivially on this first-order block.

Therefore every ordinary descendant \(\alpha\in V H_{C_{\mathfrak p}}^q\) already satisfies the stronger bound
\[
\operatorname{rank}(\omega\mapsto[\omega\alpha])
\le\operatorname{rank}\lambda
\le\min\{\beta_1^A(Q),\,d\,\beta_0^A(Q)\}.
\tag{11}
\]
Indeed, writing \(\alpha=\sum_i v_i\eta_i\) puts every \(\omega\alpha\) in the image of (10). Relations whose first nonzero coefficient jet has order greater than one contribute to \(\beta_1(Q)\), but not to \(\operatorname{rank}\lambda\).

There is an exact measure of the missing higher distribution layers. Let \(E\) be the actual principal hook cohomology from the preceding note and put
\[
Q_K=\operatorname{Ext}_A^1(E,A)=\operatorname{coker}\Psi.
\]
Dualizing its defining sequence gives \(0\to D(Q_K)\to V\otimes D(Q)\to J\to0\). Applying \(\operatorname{Hom}_A(k,-)\), and using \(\operatorname{Ext}_A^1(k,D(F))=\operatorname{Tor}_1^A(F,k)^*\), yields
\[
\boxed{
\frac{W_{\mathfrak p}}{V H_{C_{\mathfrak p}}^q}
\cong
\ker\!\left[
\operatorname{Tor}_1^A(Q_K,k)^*
\longrightarrow V\otimes\operatorname{Tor}_1^A(Q,k)^*
\right].
}
\tag{12}
\]
Thus injectivity of this specified Tor-dual map would make the earlier residue-field condition sufficient. Neither its injectivity nor the vanishing of the intersection in (4) has been proved.

The [known coefficient-action lower bounds](upstream-synthesis.md#strongest-next-boundary-restriction) are valid on specified generic coefficient opens. Applying one at \(\mathfrak p\) requires proving that its hypotheses hold at that upper-support prime; generic validity alone does not supply this coverage. Moreover \(Q\ne0\) and the low-degree socle injection guarantee a nonzero ordinary descendant. Any lower bound \(R\) valid for every nonboundary class at this prime consequently forces \(\operatorname{rank}\lambda\ge R\), and in particular \(\beta_1(Q)\ge R\), independently of \(B\). A comparison \(R>\beta_1(Q)\) would exclude the support prime itself, rather than distinguish the simultaneous correction obstruction.

The full supported-coefficient identity (3), the physical bound (8), and the exact excess (12) are established. Coefficient differentiation supplies the homotopies used in (5); it does not provide a connection on \(L\), an Euler-weight contradiction, or a polynomial transfer descent.
