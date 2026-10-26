# Global source dual Gram exclusion

Date: 2026-10-27. Author: Lacia research team. Status: a global odd-source coefficient-rank theorem and a generic secondary-source exclusion, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or independent review was used.

The [even-source dual Gram rank](dual-gram-highest-weight-rank.md) extends to the entire odd source quotient. The resulting coefficient incidence excludes source families with no common line. Its border-length cutoff is polynomial, whereas the separate [line-source free-coefficient theorem](line-source-family-free-coefficient-exclusion.md) gives exponential cutoffs under a common-line hypothesis.

## Global coefficient form

Work over $\mathbb C$. Let

$$
q=2p+5,\qquad p\ge3,\qquad
N=6p+12,\qquad E=\Lambda W,\qquad \dim W=N,
\qquad H_0=X^p,
\tag{1}
$$

where $X$ is a fixed nondegenerate symplectic two-form. The actual middle multiplication map

$$
H_0:E^{2p+6}\xrightarrow{\sim}E^{4p+6}
\tag{2}
$$

is an isomorphism. Put

$$
\mathcal C=E^{2p+1}/H_0W,
\qquad
\mathcal C^\circ
=\bigoplus_{t=1}^pX^{p-t}P_W^{2t+1},
\qquad
\mathcal K_\eta=\ker(\eta H_0^{-1}\eta).
\tag{3}
$$

The quotient in (3) is canonically identified with its displayed Lefschetz complement. Fix a volume functional on $E^N$. For a source $c$, define the symmetric form on the full actual odd coefficient space $E^q$ by

$$
\boxed{
\mathscr D_c(\theta,\theta')
=\int_W(\theta c)H_0^{-1}(\theta'c).
}
\tag{4}
$$

Symmetry follows from self-adjointness of the middle inverse and the even degrees of its input and output.

The form (4) is exactly invariant under every forced translation $c\mapsto c+H_0v$. Indeed, its coefficient diagonal is

$$
F_c(\eta)=\int_W(\eta c)H_0^{-1}(\eta c),
\tag{5}
$$

and the added cross term and square term are respectively multiples of

$$
\int_W\eta c\,\eta v=0,
\qquad
\int_WH_0\eta v\,\eta v=0.
\tag{6}
$$

Both vanish literally because $\eta$ is odd. Polarizing (5) in $\eta$ proves invariance of (4). Thus $\mathscr D_c$ is a well-defined quadratic matrix-valued function of the class $c\in\mathcal C$.

**Global rank theorem.** Every nonzero source class satisfies

$$
\boxed{\operatorname{rank}\mathscr D_c\ge
\Delta_p:=\binom{2p+10}{4}.}
\tag{7}
$$

Equality is attained by an isotropic decomposable source of degree $2p+1$.

## Highest-weight restriction

The representation in (3) is a multiplicity-free sum with distinct highest weights. Its highest-weight representatives are

$$
c_t=X^{p-t}x e_1\cdots e_{2t},
\qquad 1\le t\le p,
\tag{8}
$$

where the displayed vectors span an isotropic subspace. Choose

$$
W=U\oplus\mathbb Cx\oplus\mathbb Cy,
\qquad X=L+xy,
\qquad c_t=xa_t,
\qquad a_t=L^{p-t}e_1\cdots e_{2t}.
\tag{9}
$$

The symplectic torus scaling $x$ by $s$ and $y$ by $s^{-1}$ gives $c_t$ weight $+1$. Every exterior coefficient has weight in $\{-1,0,1\}$. A nonzero value of (4) therefore requires both coefficient weights to equal $-1$. Every other coefficient weight space is in the radical, and the entire form is supported on

$$
\theta=y\delta,\qquad \delta\in\Lambda^{2p+4}U.
\tag{10}
$$

Let $R_\delta(a_t)\in P_U^{2p+6}$ denote the established even primitive row, normalized by

$$
L^{p-1}R_\delta(a_t)
=\Pi_{L^{p-1}P_U^{2p+6}}(\delta a_t).
\tag{11}
$$

Solving the actual middle equation

$$
H_0d=(y\delta)(xa_t)=-xy\delta a_t
\tag{12}
$$

gives $d=z+xyw$ with

$$
z=-p^{-1}R_\delta(a_t).
\tag{13}
$$

For example, the components without $xy$ first give $L^pz=0$ and hence $z\in P_U^{2p+6}$; projection of the $xy$ equation then gives (13). The potential single-$x$ and single-$y$ components vanish by the corresponding Lefschetz isomorphism.

Choose the volume normalization $\int_Wxy\omega=\int_U\omega$. Equations (12)--(13) imply

$$
\begin{aligned}
\mathscr D_{c_t}(y\delta,y\delta')
&=\frac1p\int_U\delta a_tR_{\delta'}(a_t)\\
&=\frac1p\int_UL^{p-1}R_\delta(a_t)R_{\delta'}(a_t)
=\frac1pD_{a_t}(\delta,\delta').
\end{aligned}
\tag{14}
$$

The discarded Lefschetz components pair to zero with the primitive output. Thus the global form has exactly the even highest-weight rank. With $r=p-t$, the accepted calculation gives

$$
\operatorname{rank}\mathscr D_{c_t}
=\binom{2p+4r+10}{2r+4}
-\binom{2p+4r+10}{2r+4-2t}
\ge\Delta_p,
\tag{15}
$$

with equality at $t=p$.

Every nonzero projective source orbit closure contains one of the highest-weight lines (8). This is the same highest-weight degeneration used in the even rank theorem, now applied to the distinct odd primitive summands in (3). The matrix (4) is equivariant and polynomial in the source, and matrix rank cannot increase under specialization. Equation (15) therefore proves (7) for every nonzero class, including sources with no linear factor.

## Actual critical equation

Let $\Omega\subset E^q$ be the nonempty open on which the actual secondary map $\eta H_0^{-1}\eta$ has its maximum rank. Its kernels form a vector bundle on $\Omega$. The symmetric secondary form is

$$
B_\eta(c,c')=\int_W(\eta c)H_0^{-1}(\eta c'),
\tag{16}
$$

with radical $\mathcal K_\eta$ and forced radical $H_0W$.

For $\eta\in\Omega$ and $c\in\mathcal K_\eta$, extend $c$ to a local kernel section and differentiate $B_\eta(c,c)=0$ in an arbitrary actual coefficient direction $\theta$. Terms differentiating the kernel section vanish because $c$ is radical. The remaining equation is

$$
0=2\mathscr D_c(\theta,\eta)
=2\int_W\theta c\,H_0^{-1}(\eta c).
\tag{17}
$$

Consequently every actual kernel source on this open satisfies

$$
\boxed{\mathscr D_c\eta=0,}
\qquad\text{equivalently}\qquad
c\,H_0^{-1}(\eta c)=0.
\tag{18}
$$

This is the global diagonal radical product identity from the [secondary-kernel analysis](secondary-kernel-incidence.md#generic-radical-product-identity). It retains the same actual coefficient in both occurrences.

## Projective source criterion

Let $Z\subset\mathbb P(\mathcal C)$ be any closed projective source family of dimension $D$. Its critical coefficient incidence is

$$
\mathscr I_Z
=\{(\eta,[c])\in E^q\times Z:\mathscr D_c\eta=0\}.
\tag{19}
$$

For a fixed source, this is a linear coefficient equation of rank at least $\Delta_p$. Projective source incidence therefore gives

$$
\boxed{
\operatorname{codim}_{E^q}\operatorname{pr}_{\eta}(\mathscr I_Z)
\ge\Delta_p-D.
}
\tag{20}
$$

The image is closed because $Z$ is projective. If $D<\Delta_p$, its complement intersects $\Omega$ in a nonempty open. By (18), that intersection excludes every nonzero secondary source class in $Z$.

The same bound (20) applies to the actual bad source locus inside $\Omega$. No such numerical bound is asserted for the total actual bad locus: the complement of the maximum-rank open has not been assigned a quantitative codimension here. The total actual bad locus is nevertheless proper, by the nonempty good open just constructed.

The canonical representatives $Z^\circ\subset\mathbb P(\mathcal C^\circ)\subset\mathbb P(E^{2p+1})$ form a closed projective family and avoid $H_0W$. On the middle-isomorphism open for full $H$, the incidence

$$
\eta H^{-1}(\eta c)=0,\qquad[c]\in Z^\circ,
\tag{21}
$$

has closed coefficient projection. A good point at $H_0$ supplies a witness outside that projection. Thus exclusion of the fixed canonical family promotes to a nonempty full-$(H,\eta)$ open. At $H_0$, every representative modulo $H_0W$ is covered; for general $H$, the conclusion concerns the fixed canonical representatives and their translates by the current forced subspace $HW$.

## Border length without a common line

Consider the source classes of odd Lefschetz-decomposable atoms

$$
X^{p-t}u,
\qquad 1\le t\le p,
\qquad 0\ne u\in E^{2t+1}\text{ decomposable}.
\tag{22}
$$

No atom becomes zero in the quotient. Otherwise Lefschetz injectivity would give $u=X^tv$ for some nonzero $v\in W$. But $X^tv$ has exactly one linear annihilator: $wX^tv=0$ implies $wv=0$ by injectivity of $X^t$ in degree two. A decomposable $(2t+1)$-form has a $(2t+1)$-dimensional linear annihilator, a contradiction.

Let $Z_r$ be the projective closure in $\mathbb P(\mathcal C)$ of sums of at most $r$ atoms, allowing different heights and unrelated supports. The affine atom cone has dimension at most

$$
d_p
=\max_{1\le t\le p}\bigl((2t+1)(N-2t-1)+1\bigr)
=8p^2+26p+12.
\tag{23}
$$

The maximum occurs at $t=p$, since $2p+1<N/2$. The affine sum map and closure give

$$
\dim Z_r\le rd_p-1.
\tag{24}
$$

**Global border-length consequence.** Define

$$
\boxed{
T_p=\left\lfloor\frac{\binom{2p+10}{4}}{8p^2+26p+12}\right\rfloor.
}
\tag{25}
$$

For every $p\ge3$, generic actual $\eta$ at $H_0$ has no nonzero secondary source class of border length at most $T_p$ in (22). The critical coefficient image at length $r$ has codimension at least $\Delta_p-rd_p+1$. Full coefficient promotion holds for the canonical representatives of this projective border family. The allowed length satisfies

$$
T_p=\frac{p^2}{12}+O(p)=\frac{q^2}{48}+O(q).
\tag{26}
$$

There is a larger cutoff when each atom has isotropic support. The isotropic Grassmannian imposes $\binom{2t+1}{2}$ independent conditions, and its affine cone dimension is maximized at $t=p$. Thus one can replace (23), (25) by

$$
d_p^{\mathrm{iso}}=6p^2+25p+12,
\qquad
\boxed{
T_p^{\mathrm{iso}}
=\left\lfloor\frac{\binom{2p+10}{4}}{6p^2+25p+12}\right\rfloor,
}
\tag{27}
$$

$$
T_p^{\mathrm{iso}}
=\frac{p^2}{9}+O(p)=\frac{q^2}{36}+O(q).
\tag{28}
$$

Isotropic atoms are primitive before multiplication by $X^{p-t}$, so they already belong to the canonical complement. Their actual sums and border limits therefore admit the full-$(H,\eta)$ promotion literally, without subtracting any $H_0W$ component.

These families include sources with no common line. For example, take disjoint isotropic subspaces $A,B$ of dimension $2p+1$, and nonzero volumes $u_A,u_B$. Then $u_A+u_B$ has no nonzero linear annihilator: writing a vector in $A\oplus B$ and a complementary space separates its products with the two volumes into distinct exterior multidegrees. This is a sum of two isotropic atoms. Both cutoffs above are at least two for $p\ge3$, as follows directly from $\Delta_p>2d_p$.

## Scope

The new rank theorem applies to every nonzero global odd source class, without selecting a source line. It yields a general projective source-family criterion and polynomial border-length exclusions with unrelated supports. The same actual coefficient is retained in the critical equation, and the necessary maximum-rank hypothesis is explicit.

The full source quotient has exponentially larger dimension than $\Delta_p$. No bound on its arbitrary rank strata is supplied, and the argument does not exclude all sources outside the displayed border families. Generic secondary-kernel minimality and R-charge concentration remain open.
