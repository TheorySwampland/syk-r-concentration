# Scalar projection of every rank-two raw source vanishes

Date: 2026-11-01. Status: a new uniform derivation, pending independent review. On a nonempty actual-net open, every coefficient-rank-two raw second-compound source has zero projection to every scalar body channel, for every odd \(q\ge9\). This removes the scalar projection in all three inherited rank-two interfaces. It does not establish complete second-compound injection, eta-cohomology injection, the first wall, or RC.

The unit [entry](../ENTRY.md) was read in full. This note takes the pinned predecessor results as inputs and develops a new restriction; it does not repeat their independent review. No finite physical-parameter enumeration or numerical rank certificate is used.

## Setup and inherited input

Put \(q=2h+1\), \(r=h+1\), \(Z=E_{2r}\otimes H_2\), and let \(S=\mathbb C[x,y,z]\) act by the actual three body two-forms. For one actual ternary alternating net \(\Omega\) on a \(q\)-dimensional space \(U\), retain

\[
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{2r-2}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{2r+2}Z.
\]

For a tensor \(a\), let \(\mathcal S(a)\) be its complete body coefficient span, let \(t(a)=\dim\mathcal S(a)\), and let \(\sigma(a)=\dim S_2\mathcal S(a)\). The latter is the actual quadratic body shadow, not the exterior shadow used in eta incidence.

The accepted [five-shadow integration](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/five-shadow-closure.md), Sections 3–4, gives on one common open, for odd \(q\ge9\),

\[
t(a)=2,\quad K_\Omega a=0
\quad\Longrightarrow\quad 6\le\sigma(a)\le8.
\tag{1}
\]

For odd \(q\ge11\), its stronger classification leaves only \((c(K),\sigma)=(6,6),(5,6),(5,7)\). The proof below only needs (1), so retains \(q=9\).

The complete scalar body channel at depth \(s\) is

\[
A_s=S/\operatorname{Ann}(Q^s),\qquad
(A_s)_{s-1}=S_{s-1},\qquad
(A_s)_{s+1}=S_{s+1}/\mathcal H_{s+1},
\tag{2}
\]

where \(\mathcal H_{s+1}\) is the full harmonic Cartan summand. The conventions are

\[
E_Bx=0,\qquad E_By=x,\qquad E_Bz=2y,
\qquad \Delta=xz-y^2.
\]

We use the [accepted scalar geometry](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/scalar-shadow.md): the highest lines of \(S_d\), \(d=s-1\), are

\[
\mathbb C\gamma_j,
\qquad \gamma_j=\Delta^j x^{d-2j},
\qquad 0\le j\le\lfloor d/2\rfloor.
\tag{3}
\]

Their quadratic shadows have dimension three for \(j=0\) and six for \(j\ge1\). The canonical Borel plane

\[
\Pi_s=\langle x^d,x^{d-1}y\rangle
\tag{4}
\]

has shadow five. The [accepted reducible spin witness](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/scalar-spin.md), Sections 4–7, is injective on \(\Lambda^2U\otimes\Pi_s\) for every \(s\ge3\).

## A complete fixed-plane list through shadow eight

**Lemma.** For \(s\ge3\), a two-dimensional Borel-stable subspace of \(S_{s-1}\) with quadratic shadow at most eight is exactly one of

\[
\boxed{
\Pi_s=\langle x^{s-1},x^{s-2}y\rangle,
\qquad
\Theta_s=\langle x^{s-1},\Delta x^{s-3}\rangle.}
\tag{5}
\]

Their shadows have dimensions five and six, respectively. This is a fixed-space classification, not a classification of every nonfixed coefficient plane.

**Proof.** The restriction of \(E_B\) to a Borel plane is either one nonzero Jordan block or zero.

In the first case its highest line is \(\mathbb C\gamma_j\). The second vector has weight two below \(\gamma_j\). No scalar highest line has that weight, since the highest weights in (3) differ by four. Thus the second vector, up to scale and addition of the first, is

\[
\Delta^j x^{d-2j-1}y.
\]

For \(j=0\), this gives (4). For \(j\ge1\), both vectors and all their quadratic products are divisible by \(\Delta\). No nonzero such product lies in \(\mathcal H_{s+1}\), by harmonic decomposition. Their polynomial quadratic shadows have dimensions six each and intersection dimension three: after removing the common factor, the source pair is \(x,y\), and \(xS_2\cap yS_2=xyS_1\). The joint shadow is therefore nine, which is excluded.

In the second case the plane is spanned by two different vectors \(\gamma_i,\gamma_j\), with \(i<j\). If \(i\ge1\), both quadratic shadows lie in the polynomial subspace divisible by \(\Delta\), hence survive injectively in the target. Removing their greatest common divisor leaves \(x^{2(j-i)},\Delta^{j-i}\). Their degree-two shadows intersect in dimension one when \(j-i=1\), and zero when \(j-i\ge2\). The joint shadow is respectively eleven or twelve.

It remains to take \(i=0\). If \(j=1\), the table (7) below shows \(S_2\gamma_0\subset S_2\gamma_1\), giving \(\Theta_s\) and shadow six. If \(j\ge3\), the largest target weight of \(S_2\gamma_j\) is strictly below the smallest of the three weights of \(S_2\gamma_0\); the intersection is zero and the joint shadow is nine.

For \(j=2\), the only possible common weight is \(2d-4\). Put

\[
t_1=x^dz^2,\qquad t_2=x^{d-1}y^2z,\qquad t_3=x^{d-2}y^4.
\]

The unique harmonic relation at this weight is

\[
t_1+4d\,t_2+\frac43d(d-1)t_3=0.
\tag{6}
\]

The two candidate lines are represented by \(t_1\) and \(\Delta^2x^{d-2}=t_1-2t_2+t_3\). They are independent modulo (6): proportionality would force the ratio of the \(t_2,t_3\) coefficients in (6) to be \(-2\), impossible for \(d\ge4\). The intersection again vanishes, giving shadow nine. This proves (5). \(\square\)

## The exact new plane table

Write

\[
\alpha=x^{s-1},\qquad \beta=\Delta x^{s-3},\qquad
a_s=\frac{4(s-1)(s+1)}{(2s-1)(2s+1)},\qquad
b_s=\frac{4(s-1)(s-2)}{(2s-1)(2s+1)}.
\]

All six quadratic outputs of \(\beta\) are independent. The complete table for \(\alpha\), expressed in that six-dimensional target, is

\[
\begin{aligned}
x^2\alpha&=xy\alpha=0,\\
y^2\alpha&=-\frac{1}{2s+1}x^2\beta,
&xz\alpha&=\frac{2s}{2s+1}x^2\beta,\\
yz\alpha&=\frac{2(s-1)}{2s+1}xy\beta,
&z^2\alpha&=a_s xz\beta+b_s y^2\beta.
\end{aligned}
\tag{7}
\]

The first four identities follow from the coefficients through order three of \((x+2ty+t^2z)^{s+1}\). For the last, the order-four relation is

\[
x^{s-1}z^2+4(s-1)x^{s-2}y^2z
+\frac43(s-1)(s-2)x^{s-3}y^4=0.
\]

Writing \(xz\beta=x^{s-1}z^2-x^{s-2}y^2z\) and \(y^2\beta=x^{s-2}y^2z-x^{s-3}y^4\) gives the stated coefficients. These are exact quotient identities, not projected polynomial heuristics.

## One actual witness excludes the new plane

Use the same reducible orthogonal representation as the predecessor:

\[
U=R_j\oplus(T\otimes L),\qquad
R_j=\operatorname{Sym}^{2j}\mathbb C^2,\qquad
T=\operatorname{Sym}^1\mathbb C^2,
\]

\[
j=\begin{cases}2,&h\text{ even},\\3,&h\text{ odd},\end{cases}
\qquad \dim L=h-j.
\tag{8}
\]

The dimension of \(L\) is even and nonnegative for \(h\ge2\); equip it with a nondegenerate alternating form. Its product with the alternating form on \(T\) is symmetric. Together with the invariant symmetric form on \(R_j\), this makes

\[
\Omega_*=xF-yH-zE
\tag{9}
\]

an actual alternating net of dimension \(2h+1\). Its complete exterior square consists, with all multiplicities, of blocks of types \(\Lambda^2R_j\), \(R_j\otimes T\), and restrictions of \(T\otimes T\). The compound preserves these blocks.

Abbreviate

\[
FF=F_1F_2,\quad EE=E_1E_2,\quad HH=H_1H_2,
\quad FE=F_1E_2+E_1F_2,
\]

and similarly \(FH=F_1H_2+H_1F_2\), \(HE=H_1E_2+E_1H_2\). These are the literal coefficients of the compound of (9), in monomial order \(x^2,xy,xz,y^2,yz,z^2\):

\[
FF,\ -FH,\ -FE,\ HH,\ HE,\ EE.
\]

By (7), the image of \(A\alpha+B\beta\) is zero exactly when

\[
\begin{aligned}
FF B-\frac{HH+2sFE}{2s+1}A&=0,\\
-FH B+\frac{2(s-1)}{2s+1}HE A&=0,\\
-FE B+a_s EE A&=0,\\
HH B+b_s EE A&=0,\\
HE B&=0,\\
EE B&=0.
\end{aligned}
\tag{10}
\]

The plane \(\Theta_s\) is Borel-stable and both displayed body vectors are highest. A nonzero restricted kernel therefore has a highest tensor. Its auxiliary coefficients satisfy

\[
(E_1+E_2)A=(E_1+E_2)B=0,
\qquad \operatorname{wt}(B)=\operatorname{wt}(A)+4.
\tag{11}
\]

On \(R_j\otimes T\), the only highest weights are \(2j+1,2j-1\); on \(T\otimes T\), they are \(2,0\). Neither pair differs by four. Thus a tensor satisfying (11) on either block has at most one nonzero coefficient. A coefficient of \(\alpha\) is excluded by the inherited canonical-plane injection. A coefficient of \(\beta\) is excluded by the common-kernel observation below.

For \(\Lambda^2R_j\), put \(n=2j\). Its highest vectors are

\[
w_k=(u_1v_2-v_1u_2)^k(u_1u_2)^{n-k},
\qquad k=1,3,\ldots,n-1.
\]

The exact identity

\[
EEw_k=-k(k-1)w_{k-2}
\tag{12}
\]

forces \(B=bw_1\) by the last row of (10). If \(B\ne0\), (11) then forces \(A=aw_3\), retaining both independent amplitudes \(a,b\). On \(w_1\),

\[
FEw_1=-2j\,w_1,
\qquad HHw_1=4j(j-1)w_1.
\]

The third and fourth rows of (10) give

\[
2jb-6a_s a=0,
\qquad 4j(j-1)b-6b_s a=0.
\]

Eliminating \(a\) yields

\[
\boxed{
2jb\left(2(j-1)-\frac{s-2}{s+1}\right)=0.}
\tag{13}
\]

For \(j=2,3\) and \(s\ge3\), the factor in parentheses is strictly positive. Hence \(b=0\), a contradiction. If \(B=0\) from the start, the inherited canonical-plane injection applies. Therefore the entire restriction to \(\Theta_s\) is injective, with every auxiliary block and multiplicity retained.

The common-kernel observation used above is elementary but necessary. A coefficient on any highest scalar line \(\mathbb C\gamma_j\), \(j\ge1\), has six independent body outputs. A raw kernel on that line would require an auxiliary vector killed by every coefficient of \(\Lambda^2\Omega_*\). There is no such vector. On \(\Lambda^2R_j\), for each coefficient point \(t\), the kernel is \(P_j(t)\wedge R_j\); the kernel lines at \(E,F,H\) are respectively \(\mathbb Cu^{2j},\mathbb Cv^{2j},\mathbb Cu^jv^j\), which are independent, so the intersection is zero. On \(R_j\otimes T\), two semisimple coefficient points with distinct kernel lines on \(R_j\) suffice, because the operator on \(T\) is invertible at both points. On \(T\otimes T\), a single semisimple coefficient point is invertible. Restrictions and multiplicities preserve this conclusion.

## Closed incidence and the full scalar projection

For a fixed depth \(s\ge3\), consider the projective locus

\[
\mathcal X_{\Omega,s}=
\{[a]\in\mathbb P(\Lambda^2U\otimes S_{s-1}):
K_\Omega a=0,\quad t(a)\le2,\quad\sigma(a)\le8\}.
\tag{14}
\]

The coefficient-rank and shadow conditions are determinantal in the complete tensor, so this is closed, including every rank drop. At the witness (9) it is Borel-stable. A nonempty locus would contain a highest tensor line. Its full body coefficient space is Borel-stable.

If that space is a line, it is one of (3), and is excluded either by the accepted canonical-plane injection or by the common-kernel observation. If it is a plane, (5) lists every possibility. The canonical plane is excluded by the predecessor theorem, and the new plane by (10)–(13). Therefore \(\mathcal X_{\Omega_*,s}\) is empty.

Varying the three actual alternating matrices, the same incidence in the product of net space and the projective source is closed. Proper projection to net space gives a closed bad-net image. The witness lies outside it. Thus, for every odd \(q\ge5\) and every \(s\ge3\), there is a nonempty actual-net open on which

\[
\boxed{K_\Omega a=0,\quad t(a)\le2,\quad\sigma(a)\le8
\quad\Longrightarrow\quad a=0
\quad\text{in the scalar depth-}s\text{ source}.}
\tag{15}
\]

Only finitely many scalar depths occur for fixed \(q\), and the same witness works for every one with \(s\ge3\). At \(s=1,2\), use the accepted complete bare and first-interior injections, valid simultaneously on a nonempty open for \(q\ge9\). Their exact citations are retained in Section 9 of the predecessor scalar-spin note. Intersect these opens with the one in (1). The actual net space is irreducible, so their finite intersection is nonempty.

Now let \(a\) be any actual coefficient-rank-two raw source on this common open. By (1), \(\sigma(a)\le8\). Project to one scalar body channel and apply an arbitrary linear functional to its full symplectic multiplicity factor. The resulting tensor \(a'\) is still killed by the compound of the same net. Its coefficient rank may drop, but satisfies \(t(a')\le2\); its shadow is a linear image of the complete original shadow, so \(\sigma(a')\le8\). Equation (15), or the complete initial-depth injection, makes every such \(a'\) zero. All multiplicity functionals together separate the full scalar projection.

**Theorem.** For every odd \(q\ge9\), on one nonempty Zariski-open set of actual ternary alternating nets,

\[
\boxed{
K_\Omega a=0,\quad t(a)=2
\quad\Longrightarrow\quad\operatorname{pr}_{b=0}a=0.}
\tag{16}
\]

This theorem retains arbitrary mixtures of scalar depths, symplectic multiplicities, and nonscalar body labels. It does not require that a projected coefficient plane remain two-dimensional.

## Remaining boundary

For \(q\ge11\), the inherited three interfaces \((6,6),(5,6),(5,7)\) now have no scalar projection. Their nonscalar \(b=2\) and higher-even-label components remain. In particular the regular sextic response pencil, the singular response-six pencil, and the strict one-dimensional defect in \((5,6)\) have not been eliminated by this scalar theorem.

The argument concerns a literal raw second compound. It neither passes body projections through eta nor discards eta boundaries, incoming images, spectator terms, target primitives, or repairs. Those inherited interfaces, the full higher corrected differential, and the larger-dimension induction are still required before any conclusion about RC.
