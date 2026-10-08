# Two-variable extension on the four-form power locus

Date: 2026-10-06. Scope: characteristic zero, with the existence statements over \(\mathbb C\). This is an exact extension criterion and a conditional repair result, not an all-dimension existence theorem. No matrix computation is used.

## Relation to the earlier extension calculation

The [balanced extension obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-balanced-extension-obstruction.md) already gives the four-block decomposition, its balanced Schur criterion, the binomial parity obstruction, and the contraction-shear mechanism for an arbitrary covariant \(2p\)-form. The [genuine mixed repair calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-two-variable-genuine-mixed-repair.md) already gives the unrestricted mixed Schur complement, a stationary Gram criterion, and pointwise two-variable extension for \(p=2\).

The issue here is the additional requirement that the covariant form be the \(k\)-th power of one four-form, with \(p=2k\). Its higher-degree extension coefficients cannot be chosen independently. In particular, scaling the two cubic mixed coefficients introduces a quadratic two-auxiliary coefficient at the same order as the repair Gram form. The formula below retains that contribution.

## Exact power expansion

Let \(V\) have odd dimension \(N\), let \(p=2k\) with \(k\ge1\) and \(N\ge6k+1\), and suppose

\[
A(x,x')=\Theta^k(x\wedge x'),\qquad x,x'\in X:=\Lambda^pV,
\]

is nonsingular. Add vectors \(E,F\) with dual covectors \(e,f\), and take

\[
\Theta'=\Theta+e\alpha+f\beta+ef\omega,
\qquad
\alpha,\beta\in\Lambda^3V^*,\quad \omega\in\Lambda^2V^*.
\tag{1}
\]

All displayed products are exterior products. Set

\[
U=k\alpha\Theta^{k-1},\qquad
V_1=k\beta\Theta^{k-1},\qquad
R=k\omega\Theta^{k-1}-k(k-1)\alpha\beta\Theta^{k-2}.
\tag{2}
\]

The last term is omitted for \(k=1\). Then

\[
\boxed{\Theta'^k=\Theta^k+eU+fV_1+efR.}
\tag{3}
\]

Indeed \((e\alpha)(f\beta)=-ef\alpha\beta\), the four-form summands commute, and every product with three auxiliary-bearing factors vanishes. Thus the coefficient of the two mixed factors is \(-2\binom{k}{2}=-k(k-1)\).

Put \(Y=\Lambda^{p-1}V\), \(Z=\Lambda^{p-2}V\). Define maps by literal evaluation:

\[
P(y)(x)=U(xy),\qquad Q(y)(x)=V_1(xy),\qquad
L(z)(x)=R(xz),\qquad J(y,y')=R(yy').
\tag{4}
\]

Since \(p-1\) is odd, \(J^t=-J\). In the order

\[
\Lambda^p(V\oplus\langle E,F\rangle)
=X\oplus EY\oplus FY\oplus EFZ,
\]

the middle pairing is exactly

\[
\boxed{
M=
\begin{pmatrix}
A&P&Q&L\\
P^t&0&-J&0\\
Q^t&J&0&0\\
L^t&0&0&0
\end{pmatrix}.}
\tag{5}
\]

The minus sign is \((Ey)(Fy')=-EFyy'\); the old/mixed blocks have positive sign because \(p\) is even. Consequently \(M\) is nonsingular if and only if

\[
\begin{pmatrix}0&-J&0\\J&0&0\\0&0&0\end{pmatrix}
-\begin{pmatrix}P^t\\Q^t\\L^t\end{pmatrix}
A^{-1}\begin{pmatrix}P&Q&L\end{pmatrix}
\tag{6}
\]

is nonsingular. This is an exact criterion on the actual coefficient space in (1).

Two immediate necessary conditions are useful. First, \(EF\ker L\subseteq\ker M\), so \(L\) must be injective. Second, if \(D=\ker J\), then

\[
\{Ey+Fy':y,y'\in D,\ Py+Qy'=0\}\subseteq\ker M.
\tag{7}
\]

In particular the map \([P\ Q]\) must be injective on \(D\oplus D\). Neither necessary condition alone is sufficient.

## Balanced extension and parity

For \(\alpha=\beta=0\), equations (5)–(6) give

\[
M\text{ nonsingular}
\quad\Longleftrightarrow\quad
J\text{ nonsingular and }L^tA^{-1}L\text{ nonsingular}.
\tag{8}
\]

Writing \(c=\dim Z\), the determinant is

\[
\det M=(-1)^c\det A\,(\det J)^2\det(L^tA^{-1}L),
\tag{9}
\]

and its nullity is

\[
\operatorname{nullity}M
=2\operatorname{nullity}J+
\operatorname{nullity}(L^tA^{-1}L).
\tag{10}
\]

The second factor in (8) is a genuine restriction of an indefinite symmetric form; injectivity of \(L\) does not establish its nonsingularity.

If \(\binom N{2k-1}\) is odd, \(J\) is an odd-sized alternating matrix, and the balanced extension has nullity at least two. For each fixed \(k\), infinitely many admissible odd \(N\ge6k+1\) have this property. For example choose \(2^s>2k-1\) and \(N\equiv-1\pmod{2^s}\). In \(\mathbb F_2[t]\), the coefficients of degrees below \(2^s\) in \((1+t)^N\) equal those in

\[
(1+t)^{2^s-1}=1+t+\cdots+t^{2^s-1}.
\]

Thus the required binomial coefficient is odd. This recovers the upstream obstruction on the power locus: \(\Theta+ef\omega\) cannot be the sole induction step covering every odd dimension.

For \(k=1\), the alternating block has size \(N\), so every odd base dimension is excluded. At \(k=3,N=21\), its size is \(\binom{21}{5}=20349\), also odd. Consequently the balanced extension from the accepted dimension-21 cubic-power witness to dimension 23 is impossible, regardless of the choice of \(\omega\).

## Contraction direction

Apply the shear on old covectors

\[
x\longmapsto x-x(u)e,\qquad u\in V,
\]

fixing \(e,f\). It takes the coefficients of (1) to

\[
(\alpha,\beta,\omega)
\longmapsto
(\alpha-\iota_u\Theta,\ \beta,\ \omega+\iota_u\beta).
\tag{11}
\]

It preserves the power condition and acts by congruence on the pairing. If \(\alpha=\iota_u\Theta\), this eliminates the \(e\)-mixed term exactly. In the transformed (5), the subspace \(E\ker J\) is radical regardless of the remaining cubic \(\beta\).

It follows that whenever \(\binom N{2k-1}\) is odd, a nonsingular extension requires

\[
\boxed{[\alpha],[\beta]\text{ linearly independent in }
\Lambda^3V^*/\{\iota_u\Theta:u\in V\}.}
\tag{12}
\]

To prove this statement when an arbitrary nonzero linear combination is a contraction, first change the auxiliary basis to make that combination the coefficient of \(e\), then apply (11). If both \(\alpha=\iota_u\Theta\) and \(\beta=\iota_v\Theta\), both terms can be removed, with

\[
\omega_{\mathrm{eff}}=\omega-\iota_v\iota_u\Theta.
\tag{13}
\]

The existing nonsingularity of \(A\) implies that \(u\mapsto\iota_u\Theta\) is injective: a nonzero vector annihilating \(\Theta\) also annihilates \(\Theta^k\), making every nonzero multivector \(u\wedge y\in\Lambda^pV\) radical. Hence the quotient in (12) has dimension \(\binom N3-N\). Its large dimension is not by itself an existence argument for (6).

## Leading repair on the power locus

Choose a balanced coefficient \(\omega\), and consider the genuine four-form family

\[
\Theta_t=\Theta+ef\omega+t(e\alpha+f\beta).
\tag{14}
\]

Set

\[
R_0=k\omega\Theta^{k-1},\qquad
R_2=-k(k-1)\alpha\beta\Theta^{k-2},
\]

so that the two-auxiliary coefficient of \(\Theta_t^k\) is \(R_0+t^2R_2\). Let \(L_i,J_i\) be (4) evaluated using \(R_i\). Suppose the balanced Gram form

\[
G_0=L_0^tA^{-1}L_0
\tag{15}
\]

is nonsingular, and define

\[
\Pi_0=A^{-1}-A^{-1}L_0G_0^{-1}L_0^tA^{-1},\qquad
T=[P\ Q],\qquad
\mathcal J_i=\begin{pmatrix}0&-J_i\\J_i&0\end{pmatrix}.
\tag{16}
\]

Group \(X\oplus EFZ\) first in (5). Its block remains invertible near \(t=0\), and the upper-left part of its inverse is \(\Pi_0+O(t^2)\). The exact remaining Schur complement therefore has expansion

\[
\mathcal J_0+t^2\bigl(\mathcal J_2-T^t\Pi_0T\bigr)+O(t^4).
\tag{17}
\]

In particular, the \(t^2L_2\) correction contributes only at order \(t^4\) after multiplication by the two \(tT\) blocks; it does not alter the displayed order-two coefficient.

Write \(D=\ker J_0\), \(h=\dim D\). After eliminating a nondegenerate complement to \(D\oplus D\), the leading remaining form is

\[
\boxed{t^2\left.
\bigl(\mathcal J_2-T^t\Pi_0T\bigr)
\right|_{D\oplus D}+O(t^4).}
\tag{18}
\]

**Conditional repair.** If the displayed coefficient in (18) is nonsingular on \(D\oplus D\), then \(\Theta_t^k\) has nonsingular middle pairing for all but finitely many \(t\). The first nonzero determinant term has order \(t^{4h}\), multiplied by the nonzero determinants of the complementary blocks.

This is an ordinary finite-dimensional Schur argument. It is a sufficient condition; a singular leading coefficient does not exclude a higher-order repair. In contrast to an unrestricted higher-degree extension with its two-auxiliary coefficient fixed, the term \(\mathcal J_2\) is present at exactly the same order as the Gram term. A nonsingular Gram term by itself therefore does not certify repair when \(h\ge2\).

One possible restriction removes this correction: if \(\alpha=\ell\eta\) and \(\beta=\ell\xi\) share a fixed covector \(\ell\), then \(\alpha\beta=0\). The cubic coefficients can still be linearly independent, but nonsingularity of the actual restricted Gram form remains to be proved; the factor condition supplies no such conclusion by itself.

## One-dimensional radical

If \(D=\mathbb C\kappa\), then \(J_2(\kappa,\kappa)=0\), so \(\mathcal J_2\) restricts to zero on \(D\oplus D\). Define the actual restricted evaluation space

\[
\mathcal W_\kappa=
\left\{
x\longmapsto k(\alpha\Theta^{k-1})(x\kappa):
\alpha\in\Lambda^3V^*
\right\}\subseteq X^*.
\tag{19}
\]

Under (15) and \(\dim\ker J_0=1\), there exist \(\alpha,\beta\) making the leading repair (18) nonsingular if and only if

\[
\boxed{\operatorname{rank}(\Pi_0|_{\mathcal W_\kappa})\ge2.}
\tag{20}
\]

Indeed the two columns of \(T|_{D\oplus D}\) range independently over \(\mathcal W_\kappa\). A symmetric form over \(\mathbb C\) admits two vectors with nonsingular Gram matrix exactly when its rank is at least two. Thus (20) is a conditional extension theorem staying entirely on the four-form power locus.

The space in (19) must not be replaced by \(\{\iota_\kappa A:A\in\Lambda^{4k-1}V^*\}\), which belongs to the unrestricted upstream argument. In particular \(\dim\mathcal W_\kappa\le\binom N3\); its restrictions and its Gram rank require a separate proof. No balanced \(\omega\) satisfying (15), corank one, and (20) is established here for general \(k\ge2\).

## Remaining gap and check

A uniform induction would require appropriate starting forms in dimension \(6k+1\) and a proof that the actual Schur determinant (6) is nonzero for a suitable extension at each subsequent odd dimension. Neither is supplied by nonsingularity of the old block alone. Equations (18) and (20) give concrete sufficient conditions, while (8) and (12) exclude overly restricted choices. These conclusions do not disprove the desired four-form-power existence statement and do not enlarge the accepted RC range.

The exact expansion, four-block signs, balanced determinant, parity obstruction, and contraction gauge were independently derived by a delegated algebraic checker. The parent independently obtained the same four-block formula. Their overlap with the earlier unrestricted extension notes is identified at the beginning rather than claimed as a new general extension theorem.

The same checker separately audited the power-specific \(t^2\mathcal J_2\) correction in (17)–(18) and its vanishing on a one-dimensional alternating radical. The checked rank in (20) is the rank of the restricted symmetric bilinear form, equivalently the rank of its pullback to the cubic coefficient space; it is not merely the rank of the evaluation map in (19).
