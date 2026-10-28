# Relative-quadric apolar interface for the spectator Tor

Date: 2026-10-28. Status: the pure-factor spectator vanishing theorem below has a complete argument using the accepted actual matrix inverse system and actual body symbol; independent review remains pending. The inhomogeneous connecting contribution to the noncanonical-next intersection remains open.

The unit [entry](../ENTRY.md) was read in full. Context is [the first matrix inverse system](spin-compound-inverse-system.md), [the full factor inverse system](spin-compound-factor-inverse.md), and [the actual next-Tor sequence](spin-compound-next-tor.md). No finite parameter enumeration, numerical rank, or independent proof audit is used.

## Result and retained correction

Put $h\ge2$, $q=2h+1$, $r=h+1$, $Z=E_{2r}\otimes H$, and $W=Z\oplus\mathbb Cz$. Let $M_{1,g}$ be the actual first higher spin factor for the relative coefficient change $g\in\operatorname{GL}_3$, and put

$$
\mathcal F_g=M_{1,g}(h-1),\qquad D=2h+4.
$$

**Theorem.** On a nonempty Zariski-open set of relative changes, uniformly for every $h\ge2$,

$$
\boxed{
\operatorname{Tor}_2^S(\mathcal F_g,z\Lambda Z)_D=0.}
\tag{1}
$$

The proof in fact works for every invertible real relative change in the compact coordinate conventions specified below. No simultaneous diagonalization of the two quadrics is required.

In the [exact next-Tor decomposition](spin-compound-next-tor.md#separation-of-the-pure-factor-and-connecting-contributions), this removes the pure-factor term $\ker\ell$ in the spectator sector. It does not remove $\ker\bar\delta$. In that sector the remaining intersection is therefore

$$
\mathcal T_{\mathrm{alt},z}\cong\ker\bar\delta_z.
\tag{2}
$$

The actual maps $\kappa$, $\bar\delta$, and the gradient repair in that note remain part of (2).

## The exact channel degree

Only odd body channels $b=2j+1$ contribute to the spectator sector at the even total degree $D$. For a body channel $(a,b)$ write

$$
s=r-a-b\ge0,\qquad
V_0=\operatorname{Sym}^bH,\qquad
V_1=\operatorname{Sym}^{2s+b+2}H.
$$

The determinant twists are fixed as in the body resolution; here they are suppressed after choosing the corresponding constant identifications. The actual standard-degree resolution has shifts

$$
0,\quad s+1,\quad s+b+2,\quad2s+b+3.
$$

Denote its last injection by $\alpha_B$, of polynomial degree $s+1$, and its middle map by $\mathscr D_B$, of degree $b+1=2j+2$. Exactness gives

$$
\ker\mathscr D_B=\operatorname{im}\alpha_B,
\qquad \alpha_B\text{ is injective over }S.
\tag{3}
$$

After removing the bottom physical degree and the spectator shift, the critical relative degree is $t=s+j+1$. Tensoring with $\mathcal F_g$ gives the following coefficient degrees in the unshifted $M_{1,g}$:

$$
\begin{array}{c|c}
\text{homological term}&M_{1,g}\text{ coefficient degree}\\\hline
3&h-s-j-4\\
2&\nu:=h-j-3\\
1&h+j-1\\
0&h+s+j.
\end{array}
\tag{4}
$$

If $\nu<0$, the second term is absent. Otherwise $\nu<h-1$, while the actual first relations of $M_{1,g}$ start in degree $h-1$. Thus every second-term element has a unique polynomial representative

$$
F\in S_\nu\otimes U\otimes V_1.
\tag{5}
$$

The factor has matrix-apolar socle degree $2h-3$. The complementary test degree for the image $\mathscr D_BF$, which has degree $h+j-1$, is therefore

$$
(2h-3)-(h+j-1)=h-j-2=\nu+1.
\tag{6}
$$

This one-degree difference is the decisive spectator feature.

## Two real quadrics and the actual body symbol

Choose compact real coordinates on the fixed body coefficient space, with

$$
Q_B(x)=x_1^2+x_2^2+x_3^2.
$$

Choose a unitary basis of the spin-$J$ representation $V_1$, where

$$
J=s+j+\frac32.
$$

Normalize its linear spin operator $\mathsf J_B(x)$ to be Hermitian for real $x$, with eigenvalues $m\sqrt{Q_B(x)}$, $m=-J,-J+1,\ldots,J$. The accepted actual body symbol from [the next-Tor note](spin-compound-next-tor.md#an-explicit-middle-symbol-from-every-body-resolution) is, up to one nonzero scalar,

$$
\mathscr D_B(x)=
\prod_{\ell=1/2,\,3/2,\,\ldots,\,j+1/2}
\bigl(\mathsf J_B(x)^2-\ell^2Q_B(x)I\bigr).
\tag{7}
$$

Rescale the corresponding free-resolution map by that scalar. This preserves its kernel and exactness. For real $x$, (7) is positive semidefinite: its eigenvalue is zero when $|m|\le j+1/2$, because one displayed factor vanishes, and is positive when $|m|>j+1/2$. This assertion concerns this particular even-degree body symbol; it is not positivity of the exterior Frobenius pairing.

For the external integer-spin space $U$, choose the compact real orthogonal basis used in the inverse-system theorem, so $\Omega(x)$ is real skew-symmetric for real $x$. Take any $g\in\operatorname{GL}_3(\mathbb R)$ in these coordinates. Then $\Omega_g(x)=\Omega(gx)$ is real skew-symmetric for real $x$.

The scalar inverse quadratic transforms contragrediently as $Q(g^{-\mathsf T}y)$. Its actual matrix-apolar pairing is the transported sphere moment

$$
\mathcal B_g(Y,G)
=c_h\int_{\mathbb S^2}
Y(g^{-1}v)^{\mathsf T}\Omega_g(g^{-1}v)
G(g^{-1}v)\,d\sigma(v),
\quad c_h\ne0.
\tag{8}
$$

For coefficients in $V_1$, sum the pairing over a fixed unitary basis. Equation (8) is the accepted coefficient identity for the actual potential, not an additional assumption about a generic matrix. The body symbol is evaluated at the same point $x=g^{-1}v$. Its positivity remains valid for every real invertible $g$.

## A quotient cycle gives a literal polynomial kernel

Suppose the class of (5) is a second-Tor cycle. Then $\mathscr D_BF$ vanishes in $M_{1,g}\otimes V_1$, so it pairs to zero with every complementary-degree test. By (6), the following particular test is permitted:

$$
G(x)=(\Omega_g(x)\otimes I_{V_1})\overline{F(x)}.
\tag{9}
$$

The bar conjugates polynomial coefficients in the chosen bases. At real points it is ordinary vector conjugation. Since $\Omega_g$ acts on $U$ and $\mathscr D_B$ on $V_1$, they commute. Substituting (9) in (8) gives

$$
0=-c_h\int_{\mathbb S^2}
\bigl(\Omega_gF\bigr)^*
\mathscr D_B
\bigl(\Omega_gF\bigr)(g^{-1}v)
\,d\sigma(v).
\tag{10}
$$

Indeed $\Omega_g^{\mathsf T}=-\Omega_g$ and $\mathscr D_B^*=\mathscr D_B$ give exactly the negative Hermitian quadratic form in (10). Divide by the fixed nonzero $c_h$. Every integrand is nonnegative before that minus sign, so it vanishes everywhere. A positive semidefinite Hermitian operator has zero quadratic value only on its kernel. Therefore

$$
\mathscr D_B(x)\Omega_g(x)F(x)=0
$$

on the real ellipsoid $g^{-1}\mathbb S^2$. Homogeneity extends this identity to every real $x$, and polynomial continuation gives

$$
\boxed{\mathscr D_B\Omega_gF=0\quad\text{in }S\otimes U\otimes V_1.}
\tag{11}
$$

This is stronger than the original quotient-cycle equation. It has not passed an image through Tor.

## Actual lifting through both resolutions

By (3) and (11), there is a polynomial vector $v$ with

$$
\Omega_gF=\alpha_Bv,
\qquad \deg v=\nu-s.
\tag{12}
$$

Let $P_g$ be the actual scalar Pfaffian column. Apply $P_g^{\mathsf T}$ to (12). It commutes with the body map $\alpha_B$, and $P_g^{\mathsf T}\Omega_g=0$. Injectivity of $\alpha_B$ therefore gives $P_g^{\mathsf T}v=0$.

The exact scalar Pfaffian resolution gives

$$
v=\Omega_gw,\qquad\deg w=\nu-s-1.
$$

Substitution in (12), using the separate tensor factors again, yields

$$
\Omega_g(F-\alpha_Bw)=0.
$$

Its polynomial kernel is $SP_g$, and $\deg P_g=h$. But $\deg(F-\alpha_Bw)=\nu<h$. Hence

$$
\boxed{F=\alpha_Bw.}
\tag{13}
$$

The degree of $w$ is precisely the third-term degree $h-s-j-4$ in (4). Thus (13) is the actual incoming boundary. A negative degree simply forces that polynomial vector to be zero. This proves the vanishing channel by channel, with every $\operatorname{Sp}(E)$ multiplicity retained.

Every invertible real $g$ in the stated compact conventions gives this proof. For fixed $h$, the graded pieces of $M_{1,g}$ have constant dimension under relative transport, and the finite complexes in (4) vary algebraically. Homology vanishing is open. Intersecting over the finitely many actual body channels gives a nonempty Zariski-open set of complex relative changes, proving (1).

## Why the same argument does not settle the even sector

For an even body channel $b=2j$, the second-term coefficient degree is $h-j-2$, equal to its complementary test degree. The extra factor $\Omega_g$ in (9) would have the wrong degree. Moreover the actual body symbol contains an additional linear spin factor, whose nonzero eigenvalues have both signs. Thus neither the degree check nor the semidefinite statement used in (10) transfers to the even sector.

Nor does (1) remove the inhomogeneous part of the next-Tor sequence. The cycle relation $\mathcal KX+\Omega\chi=0$ still permits a nonzero $\chi$ with its own connecting obstruction $[\chi-\iota_\Omega X/h]$. The theorem treats the pure-factor summand only.

## Projective jet limitation

The elementary geometry of two nonproportional nondegenerate ternary quadrics supplies a useful but different object. For powers $a,b\ge1$, the complete-intersection quotient by the two powers has Hilbert series

$$
\frac{(1-t^{2a})(1-t^{2b})}{(1-t)^3},
\tag{14}
$$

by its two-generator Koszul resolution. On the transverse relative open, its projective support consists of four local jet algebras $\mathbb C[u,v]/(u^a,v^b)$, and its Hilbert function stabilizes at $4ab$. The dual graded pieces describe simultaneous higher-harmonic PDE jets. These assertions retain the actual two defining quadrics; see also the regular-sequence framework in [Stacks, local complete intersections](https://stacks.math.columbia.edu/tag/00S8).

Those projective jets cannot by themselves replace the apolar test above. The actual modules $A_g$ and $M_{1,g}$ have finite length at the homogeneous origin. On every projective affine chart meeting one of the four points, a positive-degree coordinate becomes invertible and annihilates neither local jet algebra; its sufficiently high power annihilates the finite-length modules, so their localizations are zero. Thus all such projective jet restrictions erase precisely the scalar and matrix finite-length corrections. The [conic comparison](spin-compound-conic.md) retains those corrections as actual graded quotient and connecting maps.

The useful relative-quadric mechanism here is therefore the exact origin-apolar moment identity (8), followed by the literal two-resolution lift (12)–(13). It proves one uniform pure-factor vanishing without asserting that image commutes with tensor product or with Tor. The full noncanonical-next kernel still requires the even pure-factor term and the retained inhomogeneous connecting terms.
