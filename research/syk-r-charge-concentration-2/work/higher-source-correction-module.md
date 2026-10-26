# Higher source correction module

Date: 2026-10-27. Author: Lacia research team. Status: an exact graded correction module, a source-cohomology defect sequence, and a terminal Gauss-image criterion, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation was used.

The literal annihilator identity $K D_1=0$ extends to every *exactly repaired* higher correction. These corrections form an exterior ideal annihilated by $H$, $K$, and $\eta$. They do not exhaust all primitive output products after source cohomology begins. At a terminal degree, annihilation of the entire primitive space is already equivalent to the desired equality $K=HW$. The exactly repaired terminal space is instead the image of the differential of the secondary kernel map. Its generic vanishing is also equivalent to $K=HW$, once the known common-kernel theorem is included. Thus the construction provides exact objects and criteria without proving the needed vanishing.

## Actual source and output

Work over $\mathbb C$. Let $q\ge29$ be odd, $N=3q-3$, $E=\Lambda W$, and $k=q-4$. Fix an even $H\in E^{q-5}$ such that

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

Multiplication by $H$ is then injective in every degree at most $q+1$. Let $\eta\in E^q$ belong to the established lower-gap and maximal-secondary-rank opens. Thus $\eta:E^a\to E^{a+q}$ is injective for $a\le q-2$. Set

$$
S_\eta=\eta H^{-1}\eta:E^k\longrightarrow E^{2q+1},
\qquad K=\ker S_\eta,
\qquad d_c=H^{-1}(\eta c)\quad(c\in K).
\tag{2}
$$

The actual equations are

$$
Hd_c=\eta c,\qquad \eta d_c=0.
\tag{3}
$$

The maximal-rank conormal relation, already available with $H$ fixed, is

$$
c d_{c'}+c'd_c=0\qquad(c,c'\in K).
\tag{4}
$$

In particular $HW\subset K$ and $d_{Hv}=\eta v$. Choose a linear complement of $HW$ in $K$, and let $\widetilde R\subset E^{q+1}$ be its output image. The constructions below do not depend on this choice because the forced outputs are exactly $\eta W$. On the general full-pair open one additionally has

$$
d_c d_{c'}=0.
\tag{5}
$$

The distinction between the fixed-$H$ hypotheses of (4) and the full-pair hypothesis of (5) will be retained.

## Primitive output and its source defect

For $j\ge0$, put

$$
F_j=E^j\widetilde R+\eta E^{j+1}=E^j d(K),
\qquad M_j=F_j/\eta E^{j+1},
\qquad U_j=E^jK,
\tag{6}
$$

$$
Z_j=\ker\bigl(\eta:E^{k+j}\longrightarrow E^{k+j+q}\bigr),
\qquad
P_j=F_j\cap\ker\bigl(H:E^{q+1+j}\longrightarrow E^{2q-4+j}\bigr),
\tag{7}
$$

and $B_j=P_j\cap\eta E^{j+1}$. Degrees outside $[0,N]$ are understood to be zero. Since $U_j$ contains $H E^{j+1}$, there is a canonical exact sequence

$$
\boxed{
0\longrightarrow P_j/B_j\longrightarrow M_j
\longrightarrow
\frac{U_j}{H E^{j+1}+(U_j\cap Z_j)}
\longrightarrow0.
}
\tag{8}
$$

To define the last map, represent an output by $z=\sum_i a_i d_{c_i}$, with $a_i\in E^j$, and send it to the class of $u=\sum_i a_i c_i$. Equation (3) gives

$$
Hz=(-1)^j\eta u.
\tag{9}
$$

If the output is a boundary $z=\eta b$, then $\eta(u-(-1)^jHb)=0$. This proves independence of presentations and of output boundaries in the quotient of (8). Conversely, if $u=Hb+s$ with $s\in Z_j$, then

$$
z^{\mathrm{rep}}=\sum_i a_i d_{c_i}-(-1)^j\eta b
\tag{10}
$$

belongs to $P_j$ and represents the same output class. This proves exactness.

The boundary term in (8) is explicitly

$$
B_j=\eta\ker\bigl(\eta H:E^{j+1}\longrightarrow E^{2q-4+j}\bigr).
\tag{11}
$$

Hence its dimension is the kernel dimension in (11) minus $\dim\ker(\eta:E^{j+1}\to E^{q+j+1})$. For $j=0,1,2$, the lower gap gives $Z_j=0$, and then injectivity of $H$ in degree $j+1$ gives $B_j=0$. In particular the degree-one and degree-two primitive corrections have no source-cohomology defect.

For higher $j$, the unrepaired source cycle in (10) has a literal effect. For every $c\in K$, relation (4) gives

$$
\boxed{c z^{\mathrm{rep}}=(-1)^{j+1}s d_c.}
\tag{12}
$$

Indeed, $c\sum_i a_i d_{c_i}=-(-1)^j u d_c$, and the boundary-repair term cancels exactly its $Hb$ contribution. If $s=\eta t$, the right side vanishes because $\eta d_c=0$. The obstruction therefore depends on actual source cohomology. Its first degree not removed by the lower gap is $k+j=q-1$, namely $j=3$.

Equation (12) is the reason one cannot extend $KP_1=KP_2=0$ to all $P_j$ by suppressing the source cycle $s$.

## Exact repair ideal

Define the exactly repaired space by requiring equality before passing to source cohomology:

$$
\boxed{
\Delta_j=
\left\{
\sum_i a_i d_{c_i}-(-1)^j\eta b:
a_i\in E^j,\ c_i\in K,\ b\in E^{j+1},\
\sum_i a_i c_i=Hb
\right\}.
}
\tag{13}
$$

This is the image of a linear relation space. It lies in $P_j$. One has $\Delta_0=0$, $\Delta_1=P_1=D_1$, and $\Delta_2=P_2=D_2$. For any homogeneous $v\in E^a$, the sign $v\eta=(-1)^a\eta v$ shows directly that

$$
v\Delta_j\subset\Delta_{j+a}.
\tag{14}
$$

Consequently

$$
\Delta=\bigoplus_{j\ge0}\Delta_j\subset E
\tag{15}
$$

is a graded exterior ideal, with $\Delta_j$ placed in actual degree $q+1+j$ and with its first possible nonzero degree $q+2$. Equations (3), (4), and (13) give the literal identities

$$
\boxed{H\Delta=K\Delta=\eta\Delta=0.}
\tag{16}
$$

For $K\Delta=0$, use (12) with $s=0$. This retains precisely the same boundary repair as the defining relation in (13). On the general full-pair open, (5) also gives

$$
\boxed{d(K)\Delta=\Delta^2=0.}
\tag{17}
$$

The first equality follows termwise from (13), (5), and $\eta d(K)=0$; the second follows because each correction is a sum of output multiples and an $\eta$ boundary. Thus the simultaneous square-zero and output-annihilation identities do extend through the entire exactly repaired ideal.

Let $I=(H,K,\eta)$ be the graded ideal generated by these three spaces. Equation (16) embeds $\Delta$ into $\operatorname{Ann}(I)$. Exterior Frobenius duality gives the degreewise bound

$$
\boxed{
\dim\Delta_j\le
\dim(E/I)^{2q-4-j}.
}
\tag{18}
$$

On the full-pair open one may strengthen $I$ to $(H,K,\eta,d(K))$. This is a bound by the actual quotient Hilbert function; no assertion that this quotient is already small enough to force vanishing is made.

There is a universal forced subideal

$$
\eta\operatorname{Ann}(H)\subset\Delta.
\tag{19}
$$

It comes from taking every $a_i=0$ in (13). Since $H$ is injective through degree $q+1$, (19) contributes nothing below degree $2q+2$. This does not identify all boundary-valued corrections: $\Delta\cap\eta E$ can be larger and can occur in earlier degrees.

## Terminal primitive space

Exterior duality and lower-gap injectivity of $\eta:E^{q-4}\to E^{2q-4}$ imply the surjection

$$
\eta:E^{q+1}\twoheadrightarrow E^{2q+1}.
\tag{20}
$$

Therefore $F_q=E^{2q+1}$ regardless of the size of the extra source space, and

$$
P_q=\ker\bigl(H:E^{2q+1}\to E^{3q-4}\bigr)=(HW)^\perp
\tag{21}
$$

under the perfect pairing $E^{q-4}\times E^{2q+1}\to E^N$. To see the last equality, test $Hz\in E^{N-1}$ against every $v\in W$. It vanishes precisely when every $Hv$ pairs to zero with $z$.

Since $HW\subset K$, equation (21) gives the exact equivalence

$$
\boxed{KP_q=0\quad\Longleftrightarrow\quad K=HW.}
\tag{22}
$$

Also $U_q=E^{2q-4}$, since it contains the surjective image $H E^{q+1}$. Thus the source-defect term at this degree can use every actual source cycle in $E^{2q-4}$. If $K/HW$ is nonzero, (22) guarantees that at least one such defect obstructs extending (16) from $\Delta_q$ to the whole $P_q$.

This is a precise limit of the primitive-annihilation route: proving its proposed extension through $j=q$ would already prove full secondary minimality.

## Terminal correction and kernel motion

At $j=q$, the source relation in (13) has the unique solution

$$
b=H^{-1}\left(\sum_i\theta_i c_i\right),\qquad\theta_i\in E^q.
$$

Since $q$ is odd, the correction therefore satisfies

$$
\boxed{
\Delta_q=
\operatorname{span}\left\{
\theta H^{-1}(\eta c)+\eta H^{-1}(\theta c):
\theta\in E^q,\ c\in K
\right\}
=\operatorname{span}_{\theta\in E^q}(\partial_\theta S_\eta)K.
}
\tag{23}
$$

The secondary form is symmetric under exterior duality. Thus $K^\perp=\operatorname{im}S_\eta$, and (16) becomes

$$
\Delta_q\subset\operatorname{im}S_\eta.
\tag{24}
$$

Let $\Omega_H$ be the nonempty maximal-rank open in coefficient space, and let

$$
\gamma_H:\Omega_H\longrightarrow\operatorname{Gr}(\dim K,E^k),
\qquad\eta\longmapsto K_\eta
\tag{25}
$$

be its kernel map. Differentiating an actual local kernel section gives

$$
S_\eta(\partial_\theta c)=-(\partial_\theta S_\eta)c.
\tag{26}
$$

The induced map $E^k/K\to\operatorname{im}S_\eta$ is an isomorphism. Hence (23) is exactly the image of the differential of (25), after evaluation on kernel vectors and this isomorphism. In particular,

$$
\Delta_q=0\quad\Longleftrightarrow\quad d\gamma_H=0
\tag{27}
$$

at every point where these objects are defined. Over characteristic zero, vanishing at a general point means the rational map $\gamma_H$ is constant.

For completeness, the required common kernel is already determined by the [global source dual Gram theorem](global-source-dual-gram-exclusion.md#global-coefficient-form). At $H_0=X^{(q-5)/2}$, that theorem says that every source class $[c]\ne0$ modulo $H_0W$ has a nonzero coefficient form

$$
\mathscr D_c(\theta,\theta')
=\int(\theta c)H_0^{-1}(\theta'c).
\tag{28}
$$

If $c$ belonged to $\ker S_\eta$ for every $\eta$, its diagonal coefficient polynomial in (28) would vanish identically, and polarization would give $\mathscr D_c=0$. Thus

$$
\bigcap_{\eta\in E^q}\ker(\eta H_0^{-1}\eta)=H_0W.
\tag{29}
$$

The same equality holds on a nonempty open of all middle-isomorphism $H$. Indeed, take the finite linear map sending a source $c$ to every coefficient of the quadratic polynomial $\eta\mapsto\eta H^{-1}(\eta c)$. Its kernel always contains the $N$-dimensional space $HW$, and (29) supplies an $H_0$ where its rank attains the maximal possible value. Rank openness proves the claim.

If $\gamma_H$ is constant on $\Omega_H$, its constant value equals this common coefficient kernel: polynomial continuation extends membership from the dense open to every $\eta$. Combining (27)--(29) gives, for $H_0$ or for general $H$, the generic equivalence

$$
\boxed{
\Delta_q=0\text{ at general }\eta
\quad\Longleftrightarrow\quad
K_\eta=HW\text{ at general }\eta.
}
\tag{30}
$$

Every element of $\Delta_q$ is an $\eta$ boundary by (20), while the forced baseline (19) is zero in this degree by (1). Thus quotienting all $\eta$ boundaries would erase the entire terminal kernel-motion obstruction, including any part not coming from the forced baseline. It would not prove (30).

## Forced size of terminal motion

The existing coefficient Gram bound also makes (30) quantitative. Write the secondary symmetric form as

$$
\mathcal B_\eta(c,c')=\int(\eta c)H^{-1}(\eta c'),
\tag{31}
$$

and let $\overline{\mathcal B}_\eta$ be its nondegenerate form on $E^k/K$. For fixed $c\in K$, use any actual local source section through $c$ and set

$$
\beta_c(\theta)=[\partial_\theta c]\in E^k/K.
\tag{32}
$$

Differentiating $\mathcal B_\eta(c,-)=0$ twice, then pairing with the base source $c$, gives

$$
2\mathscr D_c(\theta,\xi)
+(\partial_\theta\mathcal B_\eta)(\partial_\xi c,c)
+(\partial_\xi\mathcal B_\eta)(\partial_\theta c,c)=0.
$$

The second source repair disappears only because the base source is radical. Applying the first differentiated equation to the other two terms gives the exact factorization

$$
\boxed{
\mathscr D_c(\theta,\xi)
=\overline{\mathcal B}_\eta\bigl(\beta_c(\theta),\beta_c(\xi)\bigr).
}
\tag{33}
$$

Consequently

$$
\operatorname{rank}\mathscr D_c
\le\operatorname{rank}\beta_c
\le\min\bigl\{\dim\Delta_q,\operatorname{rank}d\gamma_H\bigr\}.
\tag{34}
$$

At $H_0$, the global source theorem gives $\operatorname{rank}\mathscr D_c\ge\binom{q+5}{4}$ whenever $c\notin H_0W$. This uniform bound promotes to a nonempty open of general $H$ as well: $\mathscr D_c$ is invariant under $c\mapsto c+Hv$ for every middle-isomorphism $H$, so its low-rank locus is closed in the relative projective bundle of $E^k/HW$. The projection to $H$ is proper, and the theorem at $H_0$ makes its complement nonempty.

Thus, on this $H$ open, the existence of any extra source implies

$$
\boxed{
\dim\Delta_q\ge\binom{q+5}{4},
\qquad
\operatorname{rank}d\gamma_H\ge\binom{q+5}{4}.
}
\tag{35}
$$

In particular, the image of a nonconstant generic kernel map has at least this dimension. The rank floor excludes small terminal motion; it supplies neither an upper bound below this floor nor a contradiction with the presently available quotient Hilbert function. As a bound on $\operatorname{rank}S_\eta$ alone, it is weaker than the existing collective shadow bound.

## Remaining gap

The exact-repair ideal gives simultaneous source, output, and square-zero annihilation in every degree. Its terminal component is a concrete target: a proof that the evaluated kernel differential vanishes would prove secondary minimality. The available identities only place that component in $K^\perp$ and in the annihilator quotient bound (18); they do not make it zero.

The alternative of extending source annihilation to every primitive output space encounters the explicit cohomology product (12), and at the terminal degree is equivalent to the original problem. The separate [mixed-curvature calculation](secondary-mixed-curvature-source-product.md) identifies a second-variation component with $K^2/(HW\cdot K)$, which vanishes automatically when $\dim(K/HW)=1$. Neither that component nor the present module construction excludes the final extra-source case. Generic secondary-kernel minimality and R-charge concentration remain open.
