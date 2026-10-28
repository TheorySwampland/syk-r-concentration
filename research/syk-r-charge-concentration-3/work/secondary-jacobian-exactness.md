# A moving derivation required by a secondary complement

Date: 2026-10-28. Status: the actual derivation realization, divergence-free normalization, localized cycle failure, and constant-operator exclusion below are proved; independent review is pending. No theorem proving secondary-image spanning or Jacobian exactness is obtained.

The [entry](../ENTRY.md) was read in full. The saved [Jacobian-image generator theorem](secondary-latehead-complement.md) is an input, not a new Cartan calculation. This pass extracts a restrictive actual structure required by a nonzero complement and excludes a coefficient-independent realization of that structure.

## Statement and scope

Use the hypothetical generic next-candidate setting

$$
p=q+2,\qquad N=3q+5,
\qquad k=p+2=q+4,\qquad r=N-k=2q+1,
\qquad q\ge3\text{ odd}.
\tag{1}
$$

Let $E=\Lambda V$, $I=(C)$, $Z=\operatorname{Ann}_E(C)$, and $H=Z/I$. Assume the established first-failure inputs: $p$ is the bottom cohomology degree, generic vectors inject there, the generator gap is two, and $E^{\ge q}H=0$. Let

$$
A=H^p,\qquad T=G(H)^k,
\qquad
\mu:\operatorname{Sym}^2A\longrightarrow T.
\tag{2}
$$

The right radical of the actual bottom-to-late product is $R\subseteq T$, and the saved actual secondary-product theorem gives $\operatorname{im}\mu\subseteq R$. Put

$$
S_{\mathrm{act}}=E^{q-1}A\subseteq\operatorname{Soc}(H)^r.
\tag{3}
$$

The complement dual is

$$
(R/\operatorname{im}\mu)^*
\simeq
\operatorname{Ann}_{T^*}(\operatorname{im}\mu)/S_{\mathrm{act}}.
\tag{4}
$$

**Necessary structure theorem.** If $R/\operatorname{im}\mu\ne0$, there is an actual even exterior derivation

$$
\Theta=\sum_i h_i\iota_i,
\qquad h_i\in E^p,\qquad \deg\Theta=p-1=q+1,
\tag{5}
$$

such that

$$
\boxed{
\begin{aligned}
\operatorname{div}\Theta&=0,\\
x:=\Theta(C)&\in Z^r,\qquad
[x]\in\operatorname{Soc}(H)^r\setminus S_{\mathrm{act}},\\
\Theta(Z^p)&\subseteq I^{N-p}.
\end{aligned}}
\tag{6}
$$

Moreover, $\Theta$ sends every cycle degree except $q$ and $k$ into the principal ideal. At the exceptional late degree,

$$
C\Theta(\gamma)=-x\gamma\in E^N,
\tag{7}
$$

and this is nonzero for some actual $\gamma$ representing a class in $R$. Thus the failure is confined to the principal generator and an actual radical late generator.

If a single coefficient-independent derivation satisfies even the cycle condition $C\Theta(C)=0$ on a nonempty open of the full $q$-form coefficient space, then $\Theta(C)$ is a principal boundary for every $C$. Hence a nonzero generic complement cannot be realized by a fixed operator (5). Its coefficient dependence must be retained.

## Derivation realization from the actual Jacobian image

Write

$$
\mathcal J_C(z)=\sum_i e_i\otimes(\iota_iC)z.
\tag{8}
$$

The saved theorem identifies

$$
T=Z^k/(VZ^{k-1})
\simeq
\mathcal J_C(Z^k)/(V\mathcal J_C(Z^{k-1})).
\tag{9}
$$

Take a functional $\lambda\in T^*$ annihilating $\operatorname{im}\mu$ and whose class modulo $S_{\mathrm{act}}$ is nonzero. Extend it, through (9), to a functional on $V\otimes E^{k+q-1}$. Top-wedge pairing represents the extension by forms $h_i\in E^p$, because

$$
N-(k+q-1)=p.
$$

With $\Theta$ as in (5), the extension satisfies

$$
\lambda([z])
=\sum_i\operatorname{top}\bigl(h_i(\iota_iC)z\bigr)
=\operatorname{top}(\Theta(C)z).
\tag{10}
$$

Since $p$ is odd, (5) is an even derivation: moving $h_i$ past a homogeneous factor cancels the sign in the odd contraction rule.

Let $x=\Theta(C)$. The vanishing of (10) on $VZ^{k-1}$ says $vx\in I$ for every $v\in V$, by the perfect pairing between $Z^{k-1}$ and the complementary principal quotient. Thus $[x]$ lies in the socle of $E/I$. Also every vector annihilates $Cx$, because $C(vx)=0$. But $\deg(Cx)=3q+1<N$, so $Cx=0$ literally. Hence $[x]\in\operatorname{Soc}(H)^r$ and represents $\lambda$.

For bottom cycle representatives $\alpha,\beta$, the actual secondary identity gives

$$
(\iota_iC)\zeta_{\alpha,\beta}
=(\iota_i\alpha)\beta.
$$

Therefore

$$
\boxed{
\operatorname{top}(x\zeta_{\alpha,\beta})
=\operatorname{top}(\Theta(\alpha)\beta).
}
\tag{11}
$$

The left side is zero precisely because $\lambda$ annihilates the secondary image. Since $\Theta(\alpha)$ has degree $N-p$, orthogonality to every $\beta\in Z^p$ is equivalent to

$$
\Theta(\alpha)\in I^{N-p}.
\tag{12}
$$

This proves the unnormalized version of (6). Conversely, any actual derivation satisfying the socle condition and (12) defines a functional in the numerator of (4) by (11). The condition $[\Theta(C)]\notin S_{\mathrm{act}}$ makes its complement class nonzero.

Thus this realization keeps both cycle equations and the actual secondary product. It is not a freely chosen endomorphism of the cohomology vector space.

## Divergence-free normalization

Define

$$
\operatorname{div}\Theta=\sum_i\iota_i h_i\in E^{q+1},
\qquad \mathsf E=\sum_i e_i\iota_i.
\tag{13}
$$

For an even form $f$ of degree $q+1$, the even derivation $f\mathsf E$ has

$$
\operatorname{div}(f\mathsf E)
=(N-q-1)f=2p\,f.
\tag{14}
$$

Indeed the contractions of $f$ contribute $-(q+1)f$ and those of the basis vectors contribute $Nf$. Set

$$
f=\frac{\operatorname{div}\Theta}{2p},
\qquad
\Theta_0=\Theta-f\mathsf E.
\tag{15}
$$

Then $\operatorname{div}\Theta_0=0$, while

$$
\Theta_0(C)-\Theta(C)=-qfC
\tag{16}
$$

is a principal boundary. For a bottom cycle,

$$
\Theta_0(\alpha)-\Theta(\alpha)=-pf\alpha\in I,
\tag{17}
$$

because $\deg f=q+1\ge q$ and the full generic module is annihilated by $E^{\ge q}$. Thus neither the complement functional nor condition (12) changes. This proves (6).

The normalization has an actual meaning. Exterior integration by parts gives

$$
\operatorname{top}(\Theta(w))
=\operatorname{top}((\operatorname{div}\Theta)w).
\tag{18}
$$

A divergence-free $\Theta$ therefore preserves the top-wedge functional infinitesimally. It also defines a symmetric bilinear form on the whole $E^p$,

$$
Q_\Theta(a,b)=\operatorname{top}(\Theta(a)b),
\tag{19}
$$

because $p$ is odd, $\Theta$ is even, and the integration-by-parts identity has zero divergence term. Condition (12) says that the actual cycle space $Z^p$ is totally isotropic for this particular symmetric form. The form is restricted to the derivation family (5); it is not an independently assigned symmetric matrix.

## Localization of the failure on the actual cycle ideal

For any actual cycle $z$, even derivation gives

$$
C\Theta(z)=-x z.
\tag{20}
$$

The socle condition on $[x]$ has a useful literal consequence: $xz=0$ unless $\deg z=k$. When $\deg x+\deg z<N$, every vector annihilates $xz$ because a boundary times a cycle is zero, so the product must vanish. Above degree $N$ it vanishes by degree. Only the complementary degree $k=N-r$ remains.

It follows that $\Theta$ preserves cycles in every degree other than $k$. Its images are principal boundaries except in degree $q$:

* For $j<p$, cycles are principal. If $z=C\eta$ with $\deg\eta>0$, then $\Theta(z)=x\eta+C\Theta(\eta)$ is a boundary because $[x]$ is a socle class. The sole exception is the generator $z=C$.
* At $j=p$, the boundary statement is (12).
* At $j=p+1$, the image is a cycle in degree $2q+4$, above the top possible cohomology degree $N-p=2q+3$, and hence is a boundary.
* For $j\ge k+1$, the output is again above the cohomology band and is automatically a cycle by degree, hence is a boundary.

At degree $k$, equation (20) is exactly (7). Since $[x]$ is outside $S_{\mathrm{act}}$, the perfect pairing and $R=S_{\mathrm{act}}^\perp$ provide a class $[\gamma]\in R$ with $\operatorname{top}(x\gamma)\ne0$. Therefore the late failure occurs on an actual radical class, not merely on some unrestricted late form.

This sharpens the necessary structure of a complement: its dual admits a divergence-free nonlinear exterior vector field that is principal on all other cycle degrees, while exchanging the principal relation and a radical late generator through the top product (7).

## A fixed operator cannot carry a generic complement

Suppose $\Theta$ is coefficient-independent and $C\Theta(C)=0$ holds on a nonempty open of the full coefficient space. It is a polynomial identity in $C$, so it holds for the universal coefficient. The linear map

$$
C\longmapsto\Theta(C)\in E^{2q+1}
\tag{21}
$$

is then a universal coefficient-degree-one cycle.

Apply the saved [universal pair spectrum](universal-capelli-threshold.md#pair-capelli-polynomial) at physical degree $2q+1$. Here its complementary degree is $q+4$, so its parameter $t$ is four. On all pair constituents except the last, the smallest possible Laplacian eigenvalue is at least

$$
\binom{q+4}{q}-\binom{q+2}{q-2}>0.
\tag{22}
$$

The strict inequality follows, for example, from
$\binom{q+4}{q}/\binom{q+2}{q-2}=(q+4)(q+3)/(q(q-1))>1$.
The last constituent has eigenvalue $\binom{2q+4}{q}>0$. Hence the coefficient-degree-one cohomology vanishes, and

$$
\boxed{
\Theta(C)=C\eta
\quad\text{for one fixed }\eta\in E^{q+1}.
}
\tag{23}
$$

This proves the fixed-operator exclusion uniformly in odd $q$. It does not rely on a finite parameter rank check. In fact the same argument applies to any fixed linear map $E^q\to E^{2q+1}$ satisfying the universal cycle condition, even without assuming it is a derivation.

The theorem does not exclude a derivation whose coefficients $h_i$ depend on $C$. The realization from (9)--(12) generally has exactly that dependence. Polynomial degree at least one, or rational coefficient dependence, moves (21) outside the coefficient-degree-one statement used in (22).

## Exact coefficient-variation correction

If a nonzero complement persists generically, choose local regular representatives $\Theta(C)$ and $x(C)=\Theta(C)(C)$ on a further constant-rank chart. For a constant coefficient direction $D\in E^q$, write $\Theta_D=\partial_D\Theta$. Then

$$
x_D=\Theta_D(C)+\Theta(D).
\tag{24}
$$

For a local bottom cycle section $\alpha(C)$, choose an actual local primitive

$$
\Theta(\alpha)=C f_\alpha.
$$

Its complete derivative is

$$
\Theta_D(\alpha)+\Theta(\alpha_D)
=D f_\alpha+C\partial_D f_\alpha.
\tag{25}
$$

The $D f_\alpha$ term is not an optional boundary term. Combining the derivative of the literal identity $x\alpha=0$ with the derivation rule gives

$$
\boxed{
\Theta(D)\alpha+x\alpha_D=C\Theta_D(\alpha).
}
\tag{26}
$$

These equations identify the obstruction to treating the normalized derivations as a fixed family of operators. Ordinary coefficient differentiation does not preserve their defining conditions: $\Theta_D(C)$ has the additional term $\Theta(D)$ in (24), and the bottom-cycle condition has the correction in (25). Dropping these terms would replace the actual moving exterior action by an unjustified flat action.

Equations (24)--(26) are consequences of a genuine local family satisfying (6); they are not asserted to impose a further generic vanishing condition by themselves. The fixed-operator theorem shows only that this moving correction cannot be avoided on an open set by choosing one nonprincipal constant operator.

## What remains for Jacobian exactness

The completed result realizes a complement functional by an actual divergence-free even derivation, specifies its cycle-ideal behavior (20), and excludes a coefficient-independent realization on a generic open. It does not reduce the dimension of the actual moving certificate space by the realization alone.

To prove the desired span one would still need an actual rigidity theorem saying that every moving derivation satisfying (6) has $[\Theta(C)]\in S_{\mathrm{act}}$. No such theorem is proved here. Conversely, constructing a moving derivation satisfying these conditions with a nonactive socle value would produce a genuine complement class, but no such generic construction is given.

Thus the contracted-bottom products are not proved to span the Jacobian image of the right radical. The completed result is the necessary moving-derivation structure and the uniform exclusion of its fixed-operator specialization, with all principal boundary and coefficient-variation corrections retained.
