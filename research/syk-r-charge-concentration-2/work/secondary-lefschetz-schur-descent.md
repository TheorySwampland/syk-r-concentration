# Lefschetz descent of the lower Schur form

Date: 2026-10-27. Author: Lacia.

## Status

This note identifies the lower-order form left by a large coefficient layer with another actual secondary exterior form, whose central inverse is $L^{p-2}$. An exact completed-square identity gives both the constant form on the leading kernel and its correction from linear coupling to the complementary source. It also gives an invariance on the moving boundary subspace under changes of the old coefficient by the new coefficient layer.

The coefficient version also identifies the two-group leading form left by the nonmonotone-weight classification, including its highest primitive source block. A symmetric linearization gives an unconditional residual on the multiplication kernel together with the annihilator of its image; it retains the linear coupling to any radical of the ambient pairing. These identities do not establish nondegeneracy of the residual. The source version requires a visible Lefschetz factor in the source; the coefficient version supplies that factor from the coefficient instead. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Central pairing identity

Keep

$$
q=2p+5,\qquad N=6p+12=2n,\qquad n=3p+6,
\qquad p\ge2.
\tag{1}
$$

There are two literal central Lefschetz isomorphisms

$$
H=L^p:E^{2p+6}\longrightarrow E^{4p+6},
\qquad
H'=L^{p-2}:E^{2p+8}\longrightarrow E^{4p+4}.
\tag{2}
$$

Put $Z=P^{2p+8}$ and $Q(\alpha,\beta)=\int L^{p-2}\alpha\beta$ on $Z$. For arbitrary $a,b\in E^{4p+4}$, define $z=(H')^{-1}a$, $z'=(H')^{-1}b$. Then

$$
\boxed{
\int(La)H^{-1}(Lb)
=\int a(H')^{-1}b
-Q(\pi_{\rm prim}z,\pi_{\rm prim}z').
}
\tag{3}
$$

Indeed, write $z=z_0+Lz_1$, $z_0\in Z$, and similarly for $z'$. Since $Z$ has Lefschetz length $p-2$, one has $L^{p-1}z_0=0$. Therefore $La=L^{p-1}z=L^pz_1$ and $H^{-1}(La)=z_1$. The left side of (3) is $\int L^pz_1z_1'$. On the right, primitive orthogonality gives

$$
\int L^{p-2}zz'
=Q(z_0,z_0')+\int L^pz_1z_1',
$$

proving the identity. No inverse Lefschetz operation outside the two isomorphisms (2) is used. The visible factor $L$ in (3) may come from a source or from a coefficient.

## Shifted source and completed square

For an actual odd coefficient $\eta\in E^q$ and sources $x,y\in E^{2p-1}$, define the descended form and its primitive inverse component by

$$
C_\eta(x,y)=\int(\eta x)(H')^{-1}(\eta y),
\qquad
A_\eta x=\pi_Z(H')^{-1}(\eta x).
\tag{4}
$$

The original source form is $b_\eta(c,c')=\int(\eta c)H^{-1}(\eta c')$. Substituting $a=\eta x$, $b=\eta y$ in (3) gives

$$
\boxed{b_\eta(Lx,Ly)=C_\eta(x,y)-Q(A_\eta x,A_\eta y).}
\tag{5}
$$

Fix now $1\le i\le p-2$, and put

$$
r=2i+3,\qquad d=q-2i,\qquad
\delta=L^i\theta,\quad\theta\in P^d,
\qquad h=p-i-2\ge0.
\tag{6}
$$

The tail $S_{i+1}$ is represented by sources $c=L^{h+1}u$, $u\in E^r$, modulo $L^pW$. Divide their visible factor by writing $x=L^hu$. The descended source quotient is

$$
X_i=L^{p-i-2}E^{2i+3}/L^{p-1}W,
\qquad L:X_i\xrightarrow{\sim}S_{i+1}.
\tag{7}
$$

All the forms and maps below descend to this quotient. For example, $(H')^{-1}(\eta L^{p-1}w)=L\eta w$ has zero primitive component and gives zero secondary form.

The product $\delta x=H'(\theta u)$ has its actual inverse $\theta u$. Consequently, on $X_i$,

$$
\boxed{
C_{\gamma+t\delta}=C_\gamma,
\qquad
A_{\gamma+t\delta}x=A_\gamma x+tF_\theta u,
\qquad
F_\theta u=\pi_Z(\theta u).
}
\tag{8}
$$

For the first equality, the pure $\delta$ term contains $\theta^2=0$. The mixed term is

$$
\int L^h\bigl(\gamma u\theta v+\theta u\gamma v\bigr)=0,
$$

because $\gamma,u,\theta$ are odd. This cancellation concerns the full descended form, not just selected blocks.

Combining (5) and (8) gives the exact polynomial identity on the entire tail:

$$
\boxed{
b_{\gamma+t\delta}(Lx,Ly)
=C_\gamma(x,y)
-Q\bigl(A_\gamma x+tF_\theta u,
A_\gamma y+tF_\theta v\bigr).
}
\tag{9}
$$

We identify $X_i$ with the original tail when writing matrices. Since $F_\theta(Lz)=0$, the map $F_\theta$ vanishes on the old tail $O=S_i$ and factors through the new block $T=P^r$. Its kernel on the whole tail is

$$
R=O\oplus\ker(F_\theta:T\to Z).
\tag{10}
$$

Equation (9) shows that the entire restriction to $R\times R$ is constant in $t$, including every primitive-multiplication kernel direction. This extends the constant-restriction statement for the boundary subspace in [secondary-schur-filtration-obstruction.md](secondary-schur-filtration-obstruction.md).

## Residual after eliminating the large block

Let $E=\operatorname{im}F_\theta\subseteq Z$, and first assume that $Q|_E$ is nondegenerate. Let $P_E$ denote the $Q$-orthogonal projection onto $E$, and let $P_{E^\perp}=I-P_E$. Choose any complement $V$ to $R$ in $S_{i+1}$; then $F_\theta|_V$ identifies $V$ with $E$.

Rescale $V$ by $t^{-1}$ and leave $R$ fixed. The limiting matrix of (9), in the order $R\oplus V$, is

$$
\begin{pmatrix}
C_\gamma|_R-A_R^{\mathsf T}QA_R&-A_R^{\mathsf T}QF_V\\
-F_V^{\mathsf T}QA_R&-F_V^{\mathsf T}QF_V
\end{pmatrix},
\qquad A_R=A_\gamma|_R.
\tag{11}
$$

The lower block is invertible. Its Schur complement is the actual constant effective form

$$
\boxed{
\mathcal D_{\gamma,\theta}
=C_\gamma|_R
-Q\bigl(P_{E^\perp}A_\gamma|_R,
P_{E^\perp}A_\gamma|_R\bigr).
}
\tag{12}
$$

Thus the correction restores exactly the primitive component in $E$ that was removed in (5). Equivalently,

$$
\mathcal D_{\gamma,\theta}
=b_\gamma|_R
+Q(P_EA_\gamma|_R,P_EA_\gamma|_R).
\tag{13}
$$

Formula (12) is independent of the chosen complement. It is the secondary form with central inverse $H'$, followed by removal of the primitive component in $E^\perp$. In particular, it is not merely the constant restriction $b_\gamma|_R$.

The full Schur complement after eliminating $V$ has expansion $\mathcal D_{\gamma,\theta}+O(t^{-1})$. If $\mathcal D_{\gamma,\theta}$ is nondegenerate, the original tail determinant has a nonzero coefficient in degree $2\dim E$ in $t$. Degeneracy of (12) leaves lower powers to examine; it does not imply that the original determinant vanishes.

## Residual after eliminating the old tail first

The preceding geometric formula assumes $Q|_E$ nondegenerate. There is also an explicit formula under the distinct hypotheses naturally supplied by the old-tail construction.

Assume $B=b_\gamma|_O$ is invertible, let $R_T=\ker(F_\theta:T\to Z)$, and choose a complement $V$ to $R_T$ in $T$. For $k\in R_T$, define

$$
w(k)=b_\gamma(k,-)|_O\in O^*,
\qquad
a(k)=A_\gamma k-A_O B^{-1}w(k),
\qquad A_O=A_\gamma|_O,
\tag{14}
$$

and

$$
S_0(k,k')=b_\gamma(k,k')-w(k)^{\mathsf T}B^{-1}w(k').
\tag{15}
$$

The leading Schur pairing on the target $Z$ is

$$
\Gamma_\gamma=Q+QA_OB^{-1}A_O^{\mathsf T}Q.
\tag{16}
$$

This agrees with the exact factorization in the preceding note. Suppose $F_V^{\mathsf T}\Gamma_\gamma F_V$ is invertible. The full constant effective form on $R_T$ is then

$$
\boxed{
\mathcal E_{\gamma,\theta}(k,k')
=S_0(k,k')
+
a(k)^{\mathsf T}QF_V
\bigl(F_V^{\mathsf T}\Gamma_\gamma F_V\bigr)^{-1}
F_V^{\mathsf T}Qa(k').
}
\tag{17}
$$

Indeed, after eliminating $O$, the quadratic block on $V$ is $-F_V^{\mathsf T}\Gamma_\gamma F_V$. The linear block between $R_T$ and $V$ is $-a^{\mathsf T}QF_V$, while the constant block on $R_T$ is (15). Their Schur correction is precisely the second term in (17), with the displayed positive sign.

This retains the entire $A_1G_V^{-1}A_1^{\mathsf T}$ contribution and permits $Q|_E$ to be degenerate. Whenever both elimination orders are available, (17) is the Schur complement of the old-source block in (12). No assertion is made that either invertibility hypothesis holds automatically.

## Boundary operation and coefficient invariance

Suppose $r\ge d$, and put $k=r-d$. The moving boundary subspace is

$$
K_\theta=\pi_{\rm prim}(\theta E^k)\subseteq R_T.
\tag{18}
$$

For a boundary representative $u=\theta\xi$ and shifted source $x=L^{p-i-2}\theta\xi$, formula (4) gives a concrete exterior description of the remaining map:

$$
\boxed{
A_\gamma x
=\text{the primitive component at Lefschetz level }i
\text{ of }\gamma\theta\xi.
}
\tag{19}
$$

To verify it, decompose $\gamma\theta\xi=\sum_jL^j\beta_j$, where $\deg\beta_j=2p+2i+8-2j$. Multiplication by $L^{p-i-2}$ kills the terms $j<i$ by their Lefschetz length. The literal inverse $H'^{-1}$ sends the remaining term to $L^{j-i}\beta_j$, and its primitive part is exactly $\beta_i$.

The map entering (12) is therefore the class of this actual primitive component in $Z/E$, equipped with the induced nondegenerate pairing when $Q|_E$ is nondegenerate. It measures the part of the old coefficient that cannot be absorbed by the eliminated $\theta$-multiplication image.

There is a useful exact invariance. Let $\phi\in E^d$ be any odd form, and replace $\gamma$ by $\gamma+L^i\phi$. The same cancellation as in (8) leaves $C_\gamma$ unchanged, while

$$
A_{\gamma+L^i\phi}x=A_\gamma x+\pi_Z(\phi u).
\tag{20}
$$

For an old source $u=Lz$, the additional primitive component is zero. For a boundary $u=\theta\xi$, it is

$$
\pi_Z(\phi\theta\xi)
=-F_\theta\bigl(\pi_{\rm prim}(\phi\xi)\bigr)\in E.
\tag{21}
$$

Consequently, under the hypothesis of (12),

$$
\boxed{
\mathcal D_{\gamma+L^i\phi,\theta}|_{(O\oplus K_\theta)^2}
=\mathcal D_{\gamma,\theta}|_{(O\oplus K_\theta)^2}.
}
\tag{22}
$$

Thus the effective form on the old source together with the moving boundary depends only on the class of the old coefficient modulo $L^iE^d$. This does not imply invariance on every extra primitive-multiplication homology direction in $R_T/K_\theta$: for such directions, the class of $\phi u$ modulo $E$ may survive.

## Iterated central descent

The central pairing identity has a uniform continuation. For $0\le j\le m=\lfloor p/2\rfloor$, put

$$
H_j=L^{p-2j},\qquad
a_j=2p+1-2j,\qquad D_j=2p+6+2j,
\tag{23}
$$

and define, on sources of degree $a_j$,

$$
b^{(j)}_\eta(x,y)
=\int(\eta x)H_j^{-1}(\eta y).
\tag{24}
$$

The central map $H_j$ has domain degree $D_j$ and output degree $N-D_j$; its inverse acts in the opposite direction. For $j<m$ and sources $x,y$ of degree $a_{j+1}$, the same two-term primitive decomposition proves

$$
\boxed{
b^{(j)}_\eta(Lx,Ly)
=b^{(j+1)}_\eta(x,y)
-\int L^{p-2j-2}
\pi_{\rm prim}(H_{j+1}^{-1}\eta x)
\pi_{\rm prim}(H_{j+1}^{-1}\eta y).
}
\tag{25}
$$

If $p$ is even, the terminal central map is the identity, and $b^{(m)}_\eta=0$ because $\eta^2=0$. If $p$ is odd, the terminal central map is $L$. Each step applies only to a source with the indicated visible factor $L$; it is not a descent of the entire primitive source quotient.

## Source-descent limit

The lower-order problem is now the nondegeneracy of (12), or equivalently (17) under the corresponding hypotheses. At the first degree coincidence $r=d$, the boundary contains the line generated by $\theta$, and (19) specializes to the primitive level-$i$ component of $\gamma\theta$. The formulas do not establish that its corrected scalar pairing is nonzero, even conditional on the leading multiplication map having no additional kernel.

For the last sequential extension $i=p-1$, the original source has no visible $L$ factor. The shifted source in (7) would require $L^{-1}$, so this source-descent argument does not apply there. The coefficient version of the same master identity remains available when the coefficient itself is divisible by $L$.

## Two-group coefficient descent

The classification in [secondary-record-weight-obstruction.md](secondary-record-weight-obstruction.md) leaves a leading form with coefficient \(\theta_0\in P^q\) on the bottom source block and coefficient \(L\beta\) on all remaining blocks, where \(\beta\in E^{q-2}\) is odd. For distinct weights, \(\beta=\theta_1\) is primitive; tied maximal weights permit further Lefschetz components in \(\beta\). The following identity applies in either case.

Write

\[
S=U\oplus R,\qquad
U=P^3,\qquad
R=\bigoplus_{a=2}^{p}P^{2a+1},\qquad
A:U\longrightarrow Z,\quad Au=\pi_Z(\theta_0u).
\tag{26}
\]

The source representative of \(u\in U\) is \(L^{p-1}u\). A source \(c\in R\) below denotes its usual representative in \(E^{2p+1}/L^pW\). On the entire source quotient \(S\), define

\[
M_\beta c=(H')^{-1}(\beta c),\qquad
F_\beta c=\pi_ZM_\beta c,\qquad
\mathcal C_\beta(c,c')
=\int(\beta c)(H')^{-1}(\beta c').
\tag{27}
\]

These maps and forms descend to the source quotient: for \(c=L^pw\), its inverse is \(L^2\beta w\), which has zero primitive component, and its pairing with any other \(\beta c'\) vanishes because \(\beta^2=0\).

The two-group leading matrix has blocks
\(B=b_{\theta_0}|_U\), \(D=b_{\theta_0,L\beta}|_{U\times R}\), and \(E=b_{L\beta}|_R\). They obey the exact identities

\[
\boxed{
\begin{aligned}
B(u,v)&=-Q(Au,Av),\\
D(u,c)&=-Q(Au,F_\beta c),\\
E(c,c')&=\mathcal C_\beta(c,c')
-Q(F_\beta c,F_\beta c').
\end{aligned}}
\tag{28}
\]

The first formula is the bottom primitive Gram identity. The last is (3), now with \(a=\beta c\), \(b=\beta c'\): the required visible Lefschetz factor comes from the coefficient \(L\beta\), so every source block is included.

For the mixed formula, write \(\theta_0u=Au+Lh(u)\). Then
\(H^{-1}(\theta_0L^{p-1}u)=h(u)\) and
\(H^{-1}(L\beta L^{p-1}u)=\beta u\).
Self-adjointness therefore gives

\[
D(u,c)=\int L\beta c\,h(u)+\int\theta_0c\,\beta u
=-\int\beta c\,Au
=-Q(F_\beta c,Au).
\]

The two terms containing \(\theta_0\), \(\beta\), and \(c\) cancel because all three forms are odd. The last equality uses primitive orthogonality after the actual inverse \(H'^{-1}\).

Assume \(B\) is nondegenerate, as holds for generic \(\theta_0\) for every \(p\ge2\) by [secondary-decomposable-pencil-rank.md](secondary-decomposable-pencil-rank.md). Then \(A\) identifies \(U\) with a nondegenerate subspace of \((Z,Q)\). Let \(\Pi_A\) be the \(Q\)-orthogonal projection onto \(\operatorname{im}A\). Eliminating the bottom block in (28) gives

\[
\boxed{
\mathcal S_{\theta_0,\beta}(c,c')
=\mathcal C_\beta(c,c')
-Q\bigl((I-\Pi_A)F_\beta c,\,
(I-\Pi_A)F_\beta c'\bigr)
\quad(c,c'\in R).
}
\tag{29}
\]

Indeed, \(B=-A^{\mathsf T}QA\) makes
\(D^{\mathsf T}B^{-1}D=-Q(\Pi_AF_\beta,\Pi_AF_\beta)\).
Thus the Schur correction restores precisely the Gram component in the bottom image \(\operatorname{im}A\).

The descended form itself has a further literal radical:

\[
\boxed{
S_2\subseteq\operatorname{rad}\mathcal C_\beta.
}
\tag{30}
\]

To prove this, represent any source in \(S_2\) as \(c=L^{p-2}z\), \(z\in E^5\), modulo \(L^pW\). Its actual inverse is
\((H')^{-1}(\beta c)=\beta z\). Pairing with \(\beta c'\) gives zero by \(\beta^2=0\). In particular, the restriction of (29) to the next primitive block \(P^5\) is the projected Gram form alone, with \(F_\beta(L^{p-2}u)=\pi_Z(\beta u)\). On higher source blocks, \(\mathcal C_\beta\) remains part of the residual.

This is an actual secondary exterior form in a shifted parameter family. Setting \(d=q-2=2p+3\), its parameters are

\[
\boxed{
\deg\beta=d,\qquad
N=3d+3,\qquad
H'=L^{(d-7)/2},\qquad
\deg c=d-2.
}
\tag{31}
\]

Thus the two-group face is reduced to the explicit form (29) on all remaining primitive blocks, including the highest one. Its nondegeneracy is still required; neither the nondegenerate bottom block nor the absence of a coefficient-square boundary in source degree \(d-2\) establishes it.

## Unconditional linearized deflation

The completed square (9) also admits a deflation without either intermediate invertibility hypothesis used in (12) and (17). Write it as

\[
\mathcal B(t)=C-(A+tF)^{\mathsf T}Q(A+tF)
\quad\text{on }X=X_i,
\qquad
R=\ker F,\quad E=\operatorname{im}F,\quad \rho=\operatorname{rank}F,
\tag{32}
\]

where \(C=C_\gamma\), \(A=A_\gamma\), and \(F=F_\theta\) are the actual exterior maps already defined. Regard \(Q^{-1}\) as a symmetric form on \(Z^*\), and put \(E^0=\operatorname{Ann}(E)\subseteq Z^*\).

**Theorem.** The determinant in (32) has degree at most \(2\rho\). Its coefficient in degree \(2\rho\) is nonzero if and only if the following constant form on \(R\oplus E^0\) is nondegenerate:

\[
\boxed{
\begin{aligned}
\mathcal T_{\gamma,\theta}((x,\lambda),(y,\mu))
={}&C(x,y)+\lambda(Ay)+\mu(Ax)\\
&+Q^{-1}(\lambda,\mu),
\qquad x,y\in R,\quad\lambda,\mu\in E^0.
\end{aligned}}
\tag{33}
\]

There is no hypothesis on \(Q|_E\), on the old-tail form, or on a leading quadratic Schur block.

**Proof.** Linearize the completed square on \(X\oplus Z^*\):

\[
\mathcal M(t)=
\begin{pmatrix}
C&(A+tF)^{\mathsf T}\\
A+tF&Q^{-1}
\end{pmatrix},
\qquad
\det\mathcal M(t)=\det(Q^{-1})\det\mathcal B(t).
\tag{34}
\]

Choose \(X=X_0\oplus R\) and a complement \(Y\) to \(E^0\) in \(Z^*\). The evaluation pairing between \(F(X_0)=E\) and \(Y\) is nondegenerate. Consequently, the coefficient of \(t\) on \(X_0\oplus Y\) is an invertible hyperbolic block of dimension \(2\rho\). All other leading entries vanish: \(F|_R=0\), and every element of \(E^0\) annihilates \(F(X)\).

The inverse of this leading block is \(O(t^{-1})\), while its couplings to \(R\oplus E^0\) are constant. Its Schur complement is therefore \(\mathcal T_{\gamma,\theta}+O(t^{-1})\). The coefficient of \(t^{2\rho}\) in (34) is the nonzero determinant of the leading hyperbolic block times \(\det\mathcal T_{\gamma,\theta}\), up to the nonzero constant from the chosen bases. There are no higher powers. Equation (34) proves the theorem. \(\square\)

When \(Q|_E\) is nondegenerate, \(Q^{-1}|_{E^0}\) is nondegenerate too. Eliminating it in (33) recovers exactly (12). When it is degenerate, the additional variables in (33) preserve a possible linear return that the projection formula alone would omit.

This return has a precise criterion. Let

\[
J=\operatorname{rad}(Q^{-1}|_{E^0})
=Q(E\cap E^\perp),
\qquad
\ell:R\longrightarrow J^*,\quad
(\ell x)(\lambda)=\lambda(Ax).
\tag{35}
\]

Choose a complement \(N_0\) to \(J\) in \(E^0\). Its restricted form \(Q^{-1}|_{N_0}\) is nondegenerate. Eliminating this constant block from (33) gives

\[
\begin{pmatrix}
\widetilde C&\ell^{\mathsf T}\\
\ell&0
\end{pmatrix}
\quad\text{on }R\oplus J,
\qquad
\widetilde C
=C|_R-A_{N_0}^{\mathsf T}(Q^{-1}|_{N_0})^{-1}A_{N_0},
\tag{36}
\]

where \(A_{N_0}x\) is the functional \(\lambda\mapsto\lambda(Ax)\) on \(N_0\). Thus

\[
\boxed{
\mathcal T_{\gamma,\theta}\text{ is nondegenerate}
\iff
\ell\text{ is surjective and }
\widetilde C|_{\ker\ell}\text{ is nondegenerate}.
}
\tag{37}
\]

If \(\ell\) is not surjective, a nonzero vector of \(J\) is radical. If it is surjective, choose a complement to \(\ker\ell\) that pairs perfectly with \(J\). This hyperbolic pair is nondegenerate, and eliminating it leaves precisely \(\widetilde C|_{\ker\ell}\); its correction on \(\ker\ell\) is zero because that subspace has no coupling to \(J\). This proves (37).

All entries in \(\ell\) and \(\widetilde C\) remain actual exterior operations in \(\gamma\) and \(\theta\). In particular, (37) is a concrete test for whether the linear coupling removes the ambient radical, rather than an assertion that a freely chosen matrix can do so.

The boundary invariance also survives this unconditional formulation. On \((O\oplus K_\theta)\oplus E^0\), changing \(\gamma\) by \(L^i\phi\) leaves (33) unchanged: \(C\) is unchanged, and the change of \(A\) lies in \(E\) by (20)–(21), which every element of \(E^0\) annihilates. This conclusion needs no nondegeneracy assumption on \(Q|_E\).

## Scope

The exact lower-order targets are now (33), with the equivalent coupling criterion (37), and the all-source two-group residual (29). None of their required nondegeneracy statements is proved here. A failure of their displayed highest determinant coefficient can still leave nonzero lower coefficients.

The source descent applies through \(i=p-2\), while the coefficient descent (29) includes the highest primitive block. The formulas therefore identify actual deflation mechanisms and their remaining exterior constraints; they do not yet finish all primitive blocks, establish full secondary minimality, or prove RC.
