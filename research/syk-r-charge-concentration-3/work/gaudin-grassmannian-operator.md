# The Grassmannian correspondence for the actual coinvariant operator

Date: 2026-10-28. Status: the correspondence formula, the two lowest block calculations, and the uniform ordinary-Gysin mismatch below are proved; independent review pending. The remaining constant blocks and the critical determinant are unresolved. No finite parameter enumeration or numerical rank calculation is used.

The actual map in [gaudin-covariant-shift.md, equation (11)](gaudin-covariant-shift.md) has a Grassmannian realization. Its Boolean incidence operators become flag transfers with the Euler class of the vertical tangent bundle, its inner primitive projection remains part of the inserted class, and its literal subset complement becomes Hermitian orthogonal complement. The two lowest shifted blocks are nonzero for every $p\ge2$. A natural ordinary-Gysin operator with the same degree already differs from the actual map on these two blocks, so that simplification cannot supply a rank proof.

## Cohomology dictionary

Fix $p\ge2$ and $N=3p-1$. Write

$$
R=\mathbb C[a_1,\ldots,a_N],\qquad
\mathscr S=R^{S_N}=\mathbb C[e_1,\ldots,e_N],\qquad
\mathcal C=R/(e_1,\ldots,e_N).
\tag{1}
$$

Let $T_N=\mathbb C[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2)$, let $T_k$ denote its Boolean degree-$k$ piece, and use the subset basis $z_I=\prod_{i\in I}z_i$. The coefficient pairing makes these basis vectors orthonormal. Define

$$
L=\sum_i z_i,\qquad f=\sum_i f_i,\qquad
\star z_I=z_{I^c},\qquad
P_p=\ker(f:T_p\longrightarrow T_{p-1}).
\tag{2}
$$

Here $f_i z_I=z_{I\setminus\{i\}}$ if $i\in I$, and zero otherwise. In particular, $f$ is the adjoint of $L$ for this pairing. Products in $T_N$ are commutative disjoint-subset products; the operation $\star$ has no orientation sign on a subset basis vector.

Put $G_k=\operatorname{Gr}(k,\mathbb C^N)$. Denote its tautological bundle by $S_k$, its quotient bundle by $Q_k$, and use complex codimension grading: an ordinary cohomology class of degree $2d$ has degree $d$ here. There are identifications of $\mathscr S$-algebras

$$
H^*_{U(N)}(G_k;\mathbb C)
=R^{S_k\times S_{N-k}}
\cong (R\otimes T_k)^{S_N}.
\tag{3}
$$

A symmetric class $F$ in the Chern roots of $S_k$ and $Q_k$ corresponds to the covariant with $I$-component $F(a_I,a_{I^c})$. Our root convention is that $a_I$ are roots of $S_k$, not of $S_k^*$. Thus the Schur covariant $\sum_{|I|=k}s_\lambda(a_I)z_I$ corresponds to $s_\lambda(S_k)$; changing to the customary dual-tautological convention would add $(-1)^{|\lambda|}$.

Specialization along $\mathscr S\to\mathbb C$ gives

$$
H^*(G_k;\mathbb C)
\cong (\mathcal C\otimes T_k)^{S_N}.
\tag{4}
$$

The standard background for (3)--(4) is the homogeneous-space formula, the Weyl-invariant presentation, and equivariant formality for compact Hamiltonian spaces; see [Brion, *Equivariant cohomology and equivariant intersection theory*, Section 1, Propositions 1--2](https://arxiv.org/pdf/math/9802063). The calculation below uses torus localization only before specialization. In particular it never inverts a Vandermonde inside $\mathcal C$.

## Euler-corrected flag transfer

For $1\le k\le N$, let

$$
F_k=\operatorname{Fl}(k-1,k;N),\qquad
\alpha:F_k\longrightarrow G_{k-1},\qquad
\rho:F_k\longrightarrow G_k.
$$

On this flag variety write $A\subset B$ for the tautological bundles and $\ell=B/A$ for the quotient line. The vertical tangent bundles are

$$
T_\rho=\operatorname{Hom}(A,\ell),\qquad
T_\alpha=\operatorname{Hom}(\ell,\mathbb C^N/B).
\tag{5}
$$

Define degree-zero transfers

$$
\mathsf L_{k-1}(x)=\rho_*\bigl(e(T_\rho)\alpha^*x\bigr),\qquad
\mathsf f_k(y)=\alpha_*\bigl(e(T_\alpha)\rho^*y\bigr).
\tag{6}
$$

Both the Euler class and the Gysin map in each expression use the complex orientation. A fixed flag is $I\subset J=I\cup\{j\}$. Its two vertical Euler classes are

$$
e(T_\rho)|_{I\subset J}=\prod_{i\in I}(a_j-a_i),\qquad
e(T_\alpha)|_{I\subset J}=\prod_{i\notin J}(a_i-a_j).
\tag{7}
$$

The fixed-point pushforward denominator is exactly the corresponding factor in (7). It cancels the inserted Euler class. Hence

$$
(\mathsf L F)_J=\sum_{j\in J}F_{J\setminus\{j\}},\qquad
(\mathsf f F)_I=\sum_{j\notin I}F_{I\cup\{j\}}.
\tag{8}
$$

These are precisely the Boolean $L$ and $f$, without factorial rescaling. For example, $\mathsf L_{k-1}(1)=k$ and $\mathsf f_k(1)=N-k+1$. The pushforward rule used here is the fixed-point formula obtained from [Edidin--Graham, *Localization in equivariant intersection theory and the Bott residue formula*, Theorem 2](https://arxiv.org/pdf/alg-geom/9508001). Equivariant cohomology of these Grassmannians is free over $\mathscr S$; equality after localizing torus characters therefore proves equality before localization, and (8) then specializes to ordinary cohomology.

On $H^*_{U(N)}(G_p)$ or $H^*(G_p)$ the actual primitive projection is consequently

$$
\boxed{
\Pi_p=\sum_{j=0}^{p}
\frac{(-1)^j}{j!(p+1)_j}\,\mathsf L^j\mathsf f^j,
\qquad
\operatorname{im}\Pi_p=\ker\mathsf f_p.}
\tag{9}
$$

Here $(b)_j=b(b+1)\cdots(b+j-1)$, and $\mathsf L^j\mathsf f^j$ first moves from $G_p$ to $G_{p-j}$ and then back. The denominator is $N-2p+2=p+1$. Formula (9) is the Boolean primitive projector: the relation $[f,L]|_{T_k}=N-2k$ gives the recurrence $c_j=-c_{j-1}/[j(N-2p+j+1)]$ for its coefficients. It fixes $\ker f$ and kills $LT_{p-1}$.

The word primitive in (9) refers to transfers between different Grassmannians. It does not identify $\ker\mathsf f_p$ with the primitive cohomology of one Grassmannian under cup product by an ample class.

## The inserted class retains the inner projection

Put

$$
W_a=\sum_i a_i z_i,\qquad h(a)=\pi_pW_a^p.
\tag{10}
$$

The coefficient of $z_I$ in $W_a^p$ is $p!\prod_{i\in I}a_i$. Under (3), the exact class corresponding to $h$ is therefore

$$
\boxed{\eta_h=\Pi_p\bigl(p!c_p(S_p)\bigr).}
\tag{11}
$$

In particular, $p!c_p(S_p)$ alone is not the inserted class. Expanding (9) gives a finite expression for (11) in Euler-corrected flag transfers. Its degree is $p$ in both the equivariant and ordinary theories.

## Disjoint incidence and literal complement

Let

$$
F=\operatorname{Fl}(p-1,2p-1;N),\qquad
\alpha:F\longrightarrow G_{p-1},\qquad
\rho:F\longrightarrow G_{2p-1}.
$$

Write $A\subset B$ for its tautological flag and $D=B/A$, of rank $p$. The vertical tangent of $\rho$ is $\operatorname{Hom}(A,D)$, of rank $p(p-1)$. The notation $\eta_h(D,\mathbb C^N-D)$ means substitution of $D$ for $S_p$ and $A\oplus(\mathbb C^N/B)$ for $Q_p$ in the characteristic-class expression (11). The Chern relation is respected because $D\oplus A\oplus(\mathbb C^N/B)$ represents the ambient bundle. Equivalently, choose the standard Hermitian metric and use the smooth $U(N)$-equivariant map $\delta:F\to G_p$, $(A\subset B)\mapsto B\cap A^\perp$; then this substituted class is $\delta^*\eta_h$.

Define the degree-$p$ operator

$$
\mathsf M_h(\beta)
=\rho_*\left(
e\bigl(\operatorname{Hom}(A,D)\bigr)
\,\delta^*\eta_h\,\alpha^*\beta
\right).
\tag{12}
$$

At a fixed $(2p-1)$-subset $U$, fixed points in the fiber are its $(p-1)$-subsets $J$. The Euler class in (12) cancels the vertical localization denominator exactly as in (7). The remaining factor is $h_{U\setminus J}\beta_J$, so

$$
(\mathsf M_h\beta)_U
=\sum_{\substack{J\subset U\\|J|=p-1}}
h_{U\setminus J}\beta_J.
\tag{13}
$$

Thus $\mathsf M_h$ is the actual Boolean product $h\beta$, not ordinary cup product of two classes on $G_p$.

For the complement, use the Hermitian orthogonal-complement diffeomorphisms $\kappa_k:G_k\to G_{N-k}$. The pullback of the target tautological bundle is the source quotient bundle, as a smooth complex bundle. Define

$$
\mathsf c_{2p-1}=\kappa_p^*:H^*(G_{2p-1})\longrightarrow H^*(G_p).
$$

The same definition applies equivariantly, and at fixed points it is exactly

$$
(\mathsf c_{2p-1}F)_I=F_{I^c}.
\tag{14}
$$

This preserves the ambient root parameters and realizes the literal $\star$ in (2). A holomorphic annihilator map into a Grassmannian of $(\mathbb C^N)^*$ instead pulls the tautological bundle back to the dual quotient. Its roots are negated, so it cannot be substituted for (14) without the corresponding dual-root signs.

Equations (9), (11), and (12)--(14) give the exact correspondence formula

$$
\boxed{
\overline A_h
=\Pi_p\,\mathsf c_{2p-1}\,\mathsf M_h:
H^t(G_{p-1})\longrightarrow
\bigl(\ker\mathsf f_p\bigr)^{t+p}.}
\tag{15}
$$

Here and below superscripts retain the halved cohomology grading. Under (4), (15) is exactly $[\beta]\mapsto[\pi_p\star(h\beta)]$. In particular, both primitive projections remain: one in (11), and one outside the complement in (15).

For a completely finite composition formula, put $b_j=(-1)^j/[j!(p+1)_j]$. Then (15) reads

$$
\overline A_h(\beta)
=\sum_{i,j=0}^{p}b_i b_j\,
\mathsf L^i\mathsf f^i\,\mathsf c_{2p-1}\,\rho_*\left[
e\bigl(\operatorname{Hom}(A,D)\bigr)
\,\delta^*\left(\mathsf L^j\mathsf f^j(p!c_p(S_p))\right)
\alpha^*\beta\right].
\tag{16}
$$

The same formula holds before passing to ordinary cohomology. This derives the map from explicit correspondences; it does not infer a rank from the equality of Hilbert series.

## The two lowest actual blocks

Write $H_d(X)$ for the complete symmetric polynomial of degree $d$ in an alphabet $X$. For target classes write

$$
\gamma_0=[\Pi_pH_p(S_p)],\qquad
\gamma_1=[\Pi_pH_{p+1}(S_p)].
\tag{17}
$$

The brackets emphasize ordinary cohomology, or equivalently coinvariants. Let the two source generators be

$$
\beta_0=1,\qquad \beta_1=c_1(S_{p-1}).
$$

**Proposition.** Both $\gamma_0$ and $\gamma_1$ are nonzero and generate their respective target degrees $p$ and $p+1$. The actual blocks of source degrees $0$ and $1$ satisfy

$$
\boxed{
\overline A_h\beta_0=(-1)^p p!\,\gamma_0,
\qquad
\overline A_h\beta_1
=(-1)^{p+1}\frac{4p\,p!}{p+1}\,\gamma_1.}
\tag{18}
$$

Thus these two blocks are isomorphisms for every $p\ge2$.

To prove this, first use the accepted shift identity from [gaudin-covariant-shift.md, equation (2)](gaudin-covariant-shift.md). It says that $\operatorname{Cov}(P_p)$ has no terms below degree $p$, has a one-dimensional degree-$p$ term, and its coinvariant degrees $p$ and $p+1$ are each one-dimensional. In degree $p+1$ its positive-invariant ideal is exactly

$$
\bigl(\mathscr S_+\operatorname{Cov}(P_p)\bigr)_{p+1}
=e_1\operatorname{Cov}(P_p)_p.
\tag{19}
$$

Consequently a primitive degree-$(p+1)$ covariant whose pairing with a constant primitive vector remains nonzero on $e_1=0$ has a nonzero coinvariant class.

Choose the constant primitive vector and polynomials

$$
u=\prod_{i=1}^{p}(z_i-z_{p+i}),\qquad
\Delta_{\rm pair}=\prod_{i=1}^{p}(a_i-a_{p+i}),\qquad
S_{\rm pair}=\sum_{i=1}^{2p}a_i,\qquad
S_{\rm all}=\sum_{i=1}^{N}a_i=e_1.
\tag{20}
$$

The $p-1$ unused variables ensure that $\Delta_{\rm pair}S_{\rm pair}$ is not identically zero on $S_{\rm all}=0$. Since $fu=0$, the projection may be omitted when pairing with $u$. Direct product expansion gives

$$
\langle h,u\rangle=p!\Delta_{\rm pair},\qquad
\langle H_p(S_p),u\rangle=\Delta_{\rm pair},\qquad
\langle H_{p+1}(S_p),u\rangle
=\Delta_{\rm pair}S_{\rm pair}.
\tag{21}
$$

For the last two identities, alternate one root from each pair in

$$
\prod_{i=1}^{p}\left(
\frac1{1-a_i t}-\frac1{1-a_{p+i}t}\right)
=\frac{t^p\Delta_{\rm pair}}
{\prod_{i=1}^{2p}(1-a_i t)}.
\tag{22}
$$

The first target in (17) is therefore $[h/p!]$, and (19)--(21) show that the second is also nonzero.

To compute the actual map, set $f_a=\sum_i a_i f_i$ and $N_a=\sum_i a_i N_i$, where $N_i z_I=\mathbf 1_{i\in I}z_I$. The subset representatives of the source classes are

$$
\beta_0=\frac{L^{p-1}}{(p-1)!},\qquad
\beta_1=\frac{W_aL^{p-2}}{(p-2)!}.
\tag{23}
$$

For a primitive degree-$p$ vector $v$, the Boolean string identity is

$$
\star(L^jv)=(-1)^p\frac{j!}{(p-1-j)!}L^{p-1-j}v
\quad(0\le j\le p-1).
\tag{24}
$$

Using (24), $\star W_a=f_a\star$, and $[f_a,L]=S_{\rm all}-2N_a$, the actual map gives

$$
A_h\beta_0=(-1)^p h,\qquad
A_h\beta_1=(-1)^p\pi_p(S_{\rm all}-2N_a)h.
\tag{25}
$$

The $Lf_a h$ term in the second equality is killed by $\pi_p$; omitting this projection earlier would change the calculation.

For completeness the one remaining weighted-number pairing is explicit. The identities $fN_a u=f_a u$ and $f^2N_a u=0$ reduce (9) to

$$
\pi_pN_a u=N_a u-\frac1{p+1}Lf_a u.
\tag{26}
$$

Expanding the products in (20) yields

$$
\begin{aligned}
\langle W_a^p,N_a u\rangle
&=p!\Delta_{\rm pair}S_{\rm pair},\\
\langle W_a^p,Lf_a u\rangle
&=p!\Delta_{\rm pair}
\bigl[pS_{\rm all}-(p-1)S_{\rm pair}\bigr].
\end{aligned}
\tag{27}
$$

In the second line, omitting the $r$-th pair in $f_a u$ contributes $\Delta_{\rm pair}(S_{\rm all}-\sum_{i\ne r}(a_i+a_{p+i}))$; summing over $r$ proves the displayed coefficient. The projector is self-adjoint for the coefficient pairing. Equations (26)--(27) therefore give

$$
\langle N_a h,u\rangle
=\frac{p\,p!}{p+1}\Delta_{\rm pair}
\bigl(2S_{\rm pair}-S_{\rm all}\bigr).
\tag{28}
$$

Pairing (25) with $u$ and setting $S_{\rm all}=0$ now gives

$$
\langle A_h\beta_1,u\rangle\big|_{S_{\rm all}=0}
=(-1)^{p+1}\frac{4p\,p!}{p+1}
\Delta_{\rm pair}S_{\rm pair}.
\tag{29}
$$

Since the coinvariant target degree is one-dimensional, (19), (21), and (29) determine its scalar and prove (18). All identities are symbolic in $p$ and the site variables.

## Uniform mismatch with an ordinary-Gysin shortcut

On the adjacent flag $F_p=\operatorname{Fl}(p-1,p;N)$, put $x=c_1(B/A)$. An ordinary projective-bundle Gysin map with the desired degree shift is

$$
\mathsf J_p(\beta)
=\Pi_p\,\rho_*\bigl(x^{2p-1}\alpha^*\beta\bigr).
\tag{30}
$$

Its vertical Euler correction is absent. Since the fibers of $\rho$ have complex dimension $p-1$, its net degree is $p$. The quotient-line projective-bundle formula gives

$$
\rho_*x^{2p-1}=H_p(S_p),\qquad
\rho_*x^{2p}=H_{p+1}(S_p).
\tag{31}
$$

Thus

$$
\mathsf J_p\beta_0=\gamma_0,\qquad
\mathsf J_p\beta_1
=[\Pi_p(c_1(S_p)H_p(S_p)-H_{p+1}(S_p))].
\tag{32}
$$

Alternating over the same $p$ pairs shows

$$
\langle c_1(S_p)H_p(S_p),u\rangle
=p\Delta_{\rm pair}S_{\rm pair}.
\tag{33}
$$

For example, inserting the selected-root sum in the generating function (22) replaces its numerator $t^p$ by $pt^{p-1}$; extracting degree $p$ proves (33). Equations (19), (21), and (33) then show

$$
\mathsf J_p\beta_1=(p-1)\gamma_1.
\tag{34}
$$

The only scalar that could make $A_h$ equal to a scalar multiple of $\mathsf J_p$ on degree zero is $c=(-1)^pp!$. Equations (18) and (34) give the nonzero discrepancy

$$
\boxed{
\bigl(\overline A_h-(-1)^pp!\,\mathsf J_p\bigr)\beta_1
=(-1)^{p+1}p!\,\frac{p^2+4p-1}{p+1}\,\gamma_1
\ne0\qquad(p\ge2).}
\tag{35}
$$

This is an ordinary coinvariant statement, not merely a discrepancy of chosen equivariant lifts. Equivalently its primitive test pairing on $e_1=0$ is the scalar in (35) times $\Delta_{\rm pair}S_{\rm pair}$. The matching degree shift and flag geometry do not identify (30) with the actual operator.

## Remaining rank question

The geometric formula (15)--(16) retains all the ingredients that a positivity or Lefschetz argument would have to control: the Euler-corrected disjoint incidence, the primitive projection in $\eta_h$, the actual orthogonal-complement pullback, and the final projection. Ordinary hard Lefschetz for a single Grassmannian does not apply to that composition as stated. Likewise, the equality of the Gaussian degree enumerators does not decide its rank.

The exact result established here is the correspondence identity and invertibility of the shifted blocks $t=0,1$. For the remaining source degrees $2\le t\le2p(p-1)$, injectivity of (15) is still open in this note. A common intersection form that controls the full projected composition would be new input; none is supplied by the ordinary-Gysin map excluded in (35).

The complementary smooth Weyl-bundle construction is recorded in [gaudin-weyl-bundle.md](gaudin-weyl-bundle.md). The present result does not assert that this correspondence is positive for that construction's duality pairing, nor does it decide the critical determinant or RC.
