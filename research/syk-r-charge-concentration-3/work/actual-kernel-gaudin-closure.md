# Gaudin transport on the eventual source kernel

Date: 2026-10-28. Status: the eventual-state criterion and the kernel-flag transport obstruction below are proved. Their required compatibility with the actual projected-power rows remains open. Independent review pending.

This note continues the exact source-image construction in [normal recursion termination](normal-recursion-termination.md) and the graph commutator in [Gaudin normal closure](gaudin-normal-closure.md). It concerns the full rational kernel after every old-image lift and lower normal quotient. It does not infer a fixed-weight invariant kernel from parameter transport, from an invariant limiting graph, or from the fact that the actual multiplier detects every regular Bethe eigenline.

## An exact test on the eventual state

Let $K$ be the rational function field of the actual mixed directions, and let

$$
\mathcal L(t)=A_0+tA_1:S\otimes K(t)\longrightarrow T\otimes K(t)
\tag{1}
$$

be the exact companion pencil of the actual polynomial family. No normal truncation is made. The source-image construction defines

$$
W_0=\operatorname{im}A_0,\qquad
W_{r+1}=A_0\bigl(A_1^{-1}(W_r)\bigr),\qquad
V=A_1^{-1}(W_\infty),\qquad
J=V\cap\ker A_0.
\tag{2}
$$

Choose a $K$-linear right inverse $B:W_\infty\to V$ of $A_0$ and put $R=-BA_1|_V$. Thus $A_0R=-A_1|_V$. Write

$$
E(t)=(I_V-tR)^{-1}|_J.
\tag{3}
$$

**Proposition 1.** The full exact kernel, not only its leading coefficient, is

$$
\boxed{\ker\mathcal L(t)=E(t)\bigl(J\otimes K(t)\bigr).}
\tag{4}
$$

**Proof.** The inclusion from right to left follows from

$$
\mathcal L(t)|_V=A_0(I_V-tR).
$$

For the reverse inclusion, multiply any rational kernel section by a power of t so that it has a power series $y(t)=\sum_{n\ge0}t^ny_n$ at zero. Its coefficients satisfy $A_0y_0=0$ and $A_0y_{n+1}=-A_1y_n$. For every n, the existence of this infinite tail implies $A_1y_n\in W_r$ for all r: the statement for $r=0$ follows from $A_1y_n=-A_0y_{n+1}$, and the induction uses $y_{n+1}\in A_1^{-1}(W_r)$. Hence every $y_n$ belongs to V. Since V is a constant subspace, this also gives $y(t)\in V\otimes K(t)$. Now $(I_V-tR)y(t)$ lies in J, proving (4). $\square$

Let $P:S\to V$ be any constant $K$-linear projection. Let $D(t)\in\operatorname{End}(S)\otimes K(t)$ be a specified actual source action. It need not preserve V or admit an intertwiner on all of T.

**Proposition 2.** The exact kernel is invariant under $D(t)$ if and only if the following two rational matrix identities hold on J:

$$
\boxed{
\begin{aligned}
(I_S-P)D(t)E(t)&=0,\\
A_0(I_V-tR)P D(t)E(t)&=0.
\end{aligned}}
\tag{5}
$$

**Proof.** The first identity says that the image of the exact kernel lies in V. Given that identity, the second says its image under $I_V-tR$ lies in $\ker A_0\cap V=J$. Equation (4) then gives invariance. The converse follows from (4) in the same order. $\square$

This criterion only tests the eventual kernel. It does not require a full-source identity $\mathcal L D=\widetilde D\mathcal L$, a regular leading action on every base-kernel vector, or any invariant projection of the whole second-normal kernel. Clearing the denominators of D and $\det(I_V-tR)$ turns (5) into finitely many exact polynomial identities over K. The result retains the actual coefficient dependencies and every Schur correction, although it does not itself prove the identities for a Gaudin action.

The source action must be specified on the source of the pencil being used. For the companion pencil of the original projected-power map on its constant primitive source, the correct lift of a Gaudin action $G_a(a(t))$ is its diagonal action on the companion coordinates $(x,tx,\ldots)$. It preserves the companion consistency equations because t is scalar. If one instead uses the pair-rescaled augmented collision square, an original Gaudin action must first be transported through the actual source change and limiting construction. A componentwise D-block Gaudin action on a displayed leading graph is not, by itself, such a transported action.

For the original projected-power family, proving (5) for the commuting source Gaudin generators would close injectivity on the generic regular Bethe open: the saved [Bethe span bridge](bethe-span-bridge.md) proves that every regular Bethe eigenline is detected by the actual multiplier. An invariant kernel would be a sum of such eigenlines and therefore zero. This implication uses fixed-parameter source invariance; horizontality of a varying kernel is a different statement.

## The weighted-power kernel flag is not horizontal

Let $P_r\subset (T_N)_r$ be the ordinary primitive space. At distinct weights w put

$$
F=\sum_iw_if_i,\qquad
G_a=\sum_{b\ne a}\frac{\sigma_{ab}}{w_a-w_b},\qquad
K_k(r)=\ker(F^k|P_r),\qquad K_0(r)=0.
\tag{6}
$$

Work on a constant-rank open. The exact primitive commutator from the linked Gaudin normal note is

$$
[F^k,G_a]|_{P_r}
=-k(N-2r+k+1)f_aF^{k-1}.
\tag{7}
$$

Set $d=N-2r\ge0$. The connection

$$
\nabla^{(k)}_a=\partial_{w_a}-\frac{G_a}{d+k+1}
\tag{8}
$$

preserves $K_k(r)$. Indeed, if $F^kz=0$, differentiating this equality gives $F^k\partial_{w_a}z=-k f_aF^{k-1}z$, and (7) cancels this term in (8). The same formula applies on the centered-weight hyperplane: replacing $\partial_{w_a}$ by $\partial_{w_a}-N^{-1}\sum_b\partial_{w_b}$ changes the derivative of F by $-f/N$, which is zero on ordinary primitives, while $\sum_bG_b=0$.

**Proposition 3.** Suppose $2\le k\le r+1$. The second fundamental form of $K_{k-1}(r)$ inside $K_k(r)$ for (8) is

$$
\beta_a(z)=[\nabla^{(k)}_a z]\in K_k(r)/K_{k-1}(r),
$$

and it satisfies

$$
\boxed{
F^{k-1}\beta_a(z)
=-\frac{k-1}{d+k+1}\,f_aF^{k-2}z
\qquad(z\in K_{k-1}(r)).}
\tag{9}
$$

Its joint kernel over all a is exactly $K_{k-2}(r)$.

**Proof.** The connection (8) takes $K_{k-1}(r)$ into $K_k(r)$, so the displayed class is well-defined and is linear over functions. The map $F^{k-1}$ is injective on the quotient $K_k(r)/K_{k-1}(r)$. Applying it to (8) and using the differentiated $F^{k-1}z=0$ relation gives

$$
\begin{aligned}
F^{k-1}\nabla^{(k)}_a z
&=-(k-1)f_aF^{k-2}z
+\frac{(k-1)(d+k)}{d+k+1}f_aF^{k-2}z\\
&=-\frac{k-1}{d+k+1}f_aF^{k-2}z.
\end{aligned}
$$

This proves (9). If all these classes vanish, every coordinate deletion kills $F^{k-2}z$. That vector has positive degree $r-k+2$, so it is zero. Conversely $F^{k-2}z=0$ makes every class vanish. $\square$

Thus an adjacent nonzero layer of the primary-power kernel flag is never horizontal for the connection preserving the larger kernel. This is an explicit obstruction to obtaining a connection on the quotient merely by restricting the ordinary weighted-power connection.

The required correction is also fixed in the quotient. If $C_a$ is an endomorphism of $K_k(r)$, then $\nabla^{(k)}_a+C_a$ preserves $K_{k-1}(r)$ if and only if

$$
F^{k-1}C_a z
=\frac{k-1}{d+k+1}f_aF^{k-2}z
\qquad(z\in K_{k-1}(r)).
\tag{9a}
$$

Since $F^{k-1}$ is injective on $K_k/K_{k-1}$, this specifies the class of the correction uniquely. Scalar twists and corrections taking $K_{k-1}$ into itself cannot satisfy (9a) on a nonzero $K_{k-1}/K_{k-2}$ layer. Any actual repair of the connection must mix that layer into the next quotient; modifying only the lower relation cannot suffice.

## Consequence for the actual coupled graph

Take $N=2q$, $r=q$, $q\ge5$, and use the actual D direction w. The saved complete second-normal graph is

$$
\Gamma_q(z)
=\left(z,\ \mathbf p(q)c_1\otimes Fz,\
\mathbf q(q)c_2\otimes F^2z\right),
\qquad z\in K_3(q),
\tag{10}
$$

with $F_Cc_1=1$, $F_Cc_2=c_1$, and the actual coefficient columns $\mathbf p(q),\mathbf q(q)$ fixed by the shared C²/CD inverse. Its intersection with the earlier tensor module $\mathcal J$ is exactly $\Gamma_q(K_2(q))$. The quotient $K_3(q)/K_2(q)$ has dimension $2^{q-1}-1$.

Proposition 3 specializes to

$$
\boxed{
F^2\beta_a(z)=-\frac12 f_aFz
\qquad(z\in K_2(q)),}
\tag{11}
$$

where $\nabla^{(3)}=\partial-G/4$. At generic distinct weights $K_1(q)=0$ and $K_2(q)$ is a line, so the forms (11) jointly detect every nonzero vector of that line. In particular the $K_3$ connection does not descend to $K_3/K_2$. The separate $K_2$ connection has coupling $1/3$; replacing its coupling by $1/4$ causes exactly (11).

There is a second, compatible defect on the graph itself. With w-derivatives holding the C direction fixed, its literal componentwise connection defect is

$$
\boxed{
\left(\nabla^{(3)}_a\Gamma_q-\Gamma_q\nabla^{(3)}_a\right)(z)
=\left(0,\ \frac12\mathbf p(q)c_1\otimes f_az,\
\frac12\mathbf q(q)c_2\otimes f_aFz\right).}
\tag{12}
$$

Indeed the parameter derivative of (10) contributes coefficients 1 and 2, whereas the Gaudin commutator contributes coefficients 2 and 6 before multiplication by $1/4$. Equation (12) keeps the same actual scalar columns. No assertion is made that its right side belongs to the old tensor module or to the actual all-order source image.

These formulas explain why the intrinsic finite filtration in [coupled moment repair, equations (11)–(16)](coupled-moment-third-repair.md) does not yet give an actual quotient transport. That filtration identifies $K_3/K_2$ with its bottom field and then detects it by three successive shared moments. A transport through the actual source graph must also correct (11)–(12), every companion row, and the old-image source lifts.

## Exact remaining obligation

For fixed-parameter Gaudin closure, the required object is the eventual kernel in (4), or its correctly transported image in the original primitive source. Equations (5) give a finite criterion which does not impose a disproved regular whole-source intertwiner. They remain to be established for the actual Gaudin action.

For an attempt restricted to the coupled graph, the earlier sufficient condition $G_aZ\subset Z+K_2$ must be read as a condition on a specified space of actual extendable representatives $Z\subset K_3$, after all lower-graph relations are accounted for. There is no induced fixed-fiber Gaudin action on $K_3/K_2$ without that correction, and no induced $K_3$ KZ connection either, by (11). Taking the whole preimage of a quotient class automatically adds $K_2$ and does not make that preimage invariant.

The present result is therefore an exact all-order test plus a uniform obstruction to its naive transport ansatz. It does not prove an all-order source kernel, determinant nonvanishing, or RC. No finite model instance, numerical rank certificate, or independent audit was used.
