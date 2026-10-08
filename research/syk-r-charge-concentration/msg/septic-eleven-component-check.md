# Component check for the eleven-auxiliary septic construction

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). This is the requested analytic check before any coefficient trial. It uses no matrix probe and supplies no strong-seventeen certificate. The proposed strong-seventeen seed remains a separate premise until its own review passes.

## Old premise and string

The accepted [depth inheritance theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md), Section 3, applies from a strong depth-two septic on dimension fifteen to an independently strong target on dimension seventeen. Here $d=1$, $h=2$, and
\[
d+2h=5\le6=q-1.
\]
The previously accepted strong-fifteen depth-two pair is supplied by the source used in [the sixteen-auxiliary construction](septic-sixteen-auxiliary-extension.md). Conditional on independent strong-seventeen existence, there is therefore a nonempty full coefficient open of strong $D\in\Lambda^7V$, $\dim V=17$, with
\[
\operatorname{supp}H_D\subseteq[6,11],\qquad
L^2:H_D^6\hookrightarrow H_D^{10},\qquad
L:H_D^7\hookrightarrow H_D^9
\]
for a prescribed maximal-rank quadratic $L$. This conclusion need not hold on the particular coefficient that certifies strongness.

Depth and old exterior duality place every quadratic-string center at eight or nine. The complete bottom/length list is
\[
(6,3),(7,3),(7,2),(8,2),(8,1),(9,1).
\]
The strong Hilbert dimensions are
\[
(h_D^6,h_D^7,h_D^8,h_D^9,h_D^{10},h_D^{11})
=(9996,18767,24157,24157,18767,9996).
\]
Thus the paired multiplicities at lengths three, two, and one are respectively $9996,8771,5390$, all positive.

## Actual common-coefficient map

Let $\dim X=11$, and choose one actual triple
\[
\sigma\in\Lambda^7X,\qquad
\rho\in\Lambda^5X,\qquad
\Psi\in\Lambda^3X.
\]
The physical septic is
\[
F=D+\sigma+L\rho+L^2\Psi
\quad\text{on }V\oplus X.
\]
The accepted [single-even-operator theorem](nonic-seed-bridge.md) gives its exact cohomology model on each old string:
\[
R_r\otimes\Lambda X,\qquad
R_r=\mathbf C[t]/(t^r),\quad|t|=2,\qquad
\delta=\sigma+t\rho+t^2\Psi.
\]
The old-parity factor is constant on each string and does not affect injectivity. Every displayed coefficient is the same actual exterior form across all string lengths and matrix blocks.

To remove physical degrees $p\le10$, the maximal weighted offsets at lengths $1,2,3$ are $2,3,4$, respectively. No incoming model differential reaches these degrees: $p-7\le3<6$, the old bottom. The literal maximal maps are
\[
\begin{aligned}
T_1:&\ \Lambda^2X\longrightarrow\Lambda^9X,
&&\alpha\longmapsto\sigma\alpha,\\
T_2:&\ \Lambda^3X\oplus t\Lambda^1X
\longrightarrow\Lambda^{10}X\oplus t\Lambda^8X,
&& (\alpha,\beta)\longmapsto(\sigma\alpha,\rho\alpha+\sigma\beta),\\
T_3:&\ \Lambda^4X\oplus t\Lambda^2X\oplus t^2\Lambda^0X
\longrightarrow\Lambda^{11}X\oplus t\Lambda^9X\oplus t^2\Lambda^7X,
&& (\alpha,\beta,\gamma)\longmapsto
(\sigma\alpha,\rho\alpha+\sigma\beta,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\]
Their square dimensions are $55$, $165+11=176$, and $330+55+1=386$.

## Exact paired matrix

Fix a top functional $\operatorname{vol}_X$ and let $\lambda_r$ extract $t^{r-1}\operatorname{vol}_X$. The Frobenius top degree of $R_r\otimes\Lambda X$ is $11+2(r-1)$. At maximal source degree $d=r+1$, this is exactly $2d+7$. Therefore
\[
B_r(u,v)=\lambda_r(u\delta v)
\]
is a square pairing representing $T_r$ through a perfect target/source duality. Since $\delta$ is odd and $u,v$ have degree $d$, one has
\[
B_r(v,u)=(-1)^d B_r(u,v).
\]
Thus the three matrices are symmetric, alternating, symmetric. In particular the alternating size $176$ is even; none of the proposed matrix sizes has a forced parity defect.

For $a+b+\deg\eta=11$, write
\[
B_\eta^{(a,b)}(u,v)=\operatorname{vol}_X(u\eta v),
\qquad u\in\Lambda^aX,\quad v\in\Lambda^bX.
\]
Use source orders $\Lambda^2X$, $(\Lambda^3X,t\Lambda^1X)$, and $(\Lambda^4X,t\Lambda^2X,t^2\Lambda^0X)$. The exact blocks are
\[
M_1=B_\sigma^{(2,2)},
\]
\[
M_2=
\begin{pmatrix}
B_\rho^{(3,3)}&B_\sigma^{(3,1)}\\
-(B_\sigma^{(3,1)})^{\mathsf T}&0
\end{pmatrix},
\]
\[
M_3=
\begin{pmatrix}
B_\Psi^{(4,4)}&B_\rho^{(4,2)}&B_\sigma^{(4,0)}\\
(B_\rho^{(4,2)})^{\mathsf T}&B_\sigma^{(2,2)}&0\\
(B_\sigma^{(4,0)})^{\mathsf T}&0&0
\end{pmatrix}.
\]
The central $55$-dimensional block of $M_3$ is literally $M_1$ when the same quadratic basis is used. The two occurrences of $\sigma$ in $M_2$, and every other repeated coefficient, are fixed by the single triple rather than sampled independently.

For implementation with increasing exterior monomial bases, an entry of $B_\eta^{(a,b)}$ at disjoint row and column supports $I,J$ is
\[
\epsilon(I,S,J)\,\eta_S,
\qquad S=X\setminus(I\cup J),
\]
where $\epsilon(I,S,J)$ is the sign of the displayed ordered concatenation. Intersecting row and column supports give zero. This convention agrees with placing each coefficient on the left in the literal differential and pairing the resulting target against the row monomial.

## Window consequence

If each maximal map is injective, then every smaller offset is injective. Indeed, right-wedge a putative lower kernel vector with an auxiliary monomial that remains nonzero on one nonzero $t$-component and raises its weighted degree to the maximal offset. Such a monomial exists because the resulting exterior degree is at most four, below eleven; distinct powers of $t$ cannot cancel. Associativity preserves the kernel condition, contradicting maximal injectivity.

The exact model then gives $H_F^p=0$ for $p\le10$. Exterior duality in physical dimension $28$ gives $H_F^p=0$ for $p\ge18$. Hence
\[
\boxed{\operatorname{supp}H_F\subseteq[11,17],}
\]
the integer closed GCW interval for $(q,N)=(7,28)$.

Conversely, every string length has positive multiplicity, and its maximal offset occurs at physical degree ten. A singular one of the three matrices therefore gives nonzero degree-ten cohomology with no incoming boundary. Within this strong-depth-two one-quadratic family, GCW is consequently equivalent to simultaneous nonsingularity of these three actual common-coefficient matrices.

This completes the analytic component check. It does not certify a coefficient triple or replace independent review of the strong-seventeen input or any subsequent arithmetic certificate.
