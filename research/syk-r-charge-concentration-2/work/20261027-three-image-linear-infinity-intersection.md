# Three-image linear infinity intersection

Date: 2026-10-27. Author: Lacia research team.

Status: generic actual linear infinity solutions have no excess component in any odd singleton type of size at least five. Every such component is the forced vector-Koszul family, with the highest type equal to zero. The exceptional types of size one and three, and extension of forced solutions to the full pencil, remain unresolved.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. This extends the [actual-image infinity reduction](20261027-diagonal-linear-infinity-intersection.md) and the [two-image criterion](20261027-diagonal-lower-linear-intersection.md), retaining both primitive target levels and three actual images of the same diagonal coefficient.

## Statement

Let $s\ge1$, $n=3s+3$, $D=L^s$, and let $\alpha\in(T_n)_{s+1}$ be diagonal. For an odd singleton set $J$, put

$$
|J|=2a+1,\qquad
j=s-a,\qquad U=[n]\setminus J,\qquad
m=|U|=s+2j+2.
\tag{1}
$$

On a nonempty diagonal coefficient open, simultaneously for every $|J|\ge5$,

$$
\boxed{
\mathcal I_{\alpha,J}=\kappa(T_U)_{j-1},
\qquad \kappa(w)(v)=v e_Jw.
}
\tag{2}
$$

Here $\mathcal I_{\alpha,J}$ is the multiplicity of $V_J$ in the actual equation $(v\alpha)M(v\alpha)u_1(v)=0$. A negative Boolean degree means zero. The case $j=0$ is the previous highest-type theorem. We prove (2) for $j\ge1$; its hypothesis $a\ge2$ is exactly

$$
s\ge j+2.
\tag{3}
$$

## Three actual images

Write $L=L_U$ and let

$$
Q=\frac{(T_U)_{s+j}}{L^s(T_U)_j},
\qquad
M_U=(L^s:(T_U)_{j+1}\to(T_U)_{s+j+1})^{-1}.
\tag{4}
$$

Choose three distinct indices of $J$. The corresponding restrictions of the same actual coefficient have independent blocks

$$
\alpha|_{U\cup\{i_\nu\}}
=\alpha_0+z_{i_\nu}\alpha_\nu,
\qquad \nu=1,2,3,
$$

where $\alpha_0\in(T_U)_{s+1}$ and $\alpha_\nu\in(T_U)_s$. Let $C_\nu$ be their primitive multiplication maps on $(T_{U\cup\{i_\nu\}})_j$, with all three primitive targets identified by renaming the extra pair. Put $S_\nu=\operatorname{im}C_\nu$.

The common primitive target has a fixed identification with $Q$ under which the image of $x+z_{i_\nu}w$ is represented by

$$
A_\nu x+A_0w,
\quad
A_\nu x=
\bigl[\alpha_\nu x-sL^{s-1}M_U(\alpha_0x)\bigr],
\quad A_0w=[\alpha_0w].
\tag{5}
$$

For clarity, this identification follows by eliminating the constant component modulo $(L+z)^s$: the constant part $\alpha_0x$ has the unique companion $M_U(\alpha_0x)$, and subtracting $(L+z)^s$ times that companion leaves exactly the $z$ coefficient in (5). Thus the same fixed identification is used for all three maps.

Let $H=\{(t_1,t_2,t_3)\in\mathbb C^3:t_1+t_2+t_3=0\}$ and let $\Pi:\mathbb C^3\to H$ be the orthogonal projection. Define the actual three-image map

$$
\boxed{
\begin{aligned}
\mathcal D(X,Y)
&=\Pi\bigl((A_\nu x_\nu+A_0y_\nu)_{\nu=1}^3\bigr),\\
X&\in(T_U)_j^{\oplus3},\qquad
Y\in H\otimes(T_U)_{j-1}.
\end{aligned}
}
\tag{6}
$$

Its target is $H\otimes Q$. Injection of (6) is equivalent to injection of each $C_\nu$ and

$$
S_1\cap S_2\cap S_3
=K_{\alpha,U}:=\{C_\nu(z_{i_\nu}w):w\in(T_U)_{j-1}\}.
\tag{7}
$$

Indeed, if three primitive images agree, write their sources as $x_\nu+z_{i_\nu}w_\nu$ and set $y_\nu=w_\nu-\overline w$, where $\overline w=(w_1+w_2+w_3)/3$. The agreement says precisely $\mathcal D(X,Y)=0$. Injection makes $x_\nu=0$ and all $w_\nu$ equal. It also makes every $C_\nu$ injective by applying this argument with the other two sources zero. Conversely, (7) and injection of the individual maps make every kernel vector of (6) have $X=0$ and all $y_\nu$ equal; their sum is zero, so $Y=0$.

## Both primitive levels

The dual of $Q$ in top pairing is

$$
F=L\mathcal P_{j+1}\oplus\mathcal P_{j+2}
\subset(T_U)_{j+2}.
\tag{8}
$$

Indeed, $L^sF=0$, and these are exactly the two primitive levels omitted by $L^s(T_U)_j$ in the degree in (4). Set

$$
b=\binom mj,
\qquad k=\binom m{j-1},
\qquad c_1=\dim\mathcal P_{j+1},
\quad c_2=\dim\mathcal P_{j+2},
\quad c=c_1+c_2.
\tag{9}
$$

Both coefficient spaces used below are copies of $\mathcal P_{j+1}\oplus\mathcal P_{j+2}$, realized in their actual degrees:

$$
\begin{aligned}
\eta_\nu&\in
L^{s-j-1}\mathcal P_{j+1}
\oplus L^{s-j-2}\mathcal P_{j+2}
\subset(T_U)_s,\qquad \nu=1,2,3,\\
\eta_0&\in
L^{s-j}\mathcal P_{j+1}
\oplus L^{s-j-1}\mathcal P_{j+2}
\subset(T_U)_{s+1}.
\end{aligned}
\tag{10}
$$

All these Lefschetz maps are injective under (3). In particular, the primitive string of $\mathcal P_{j+2}$ has length $s-2$, and the largest displayed power on it is $s-j-1\le s-2$ since $j\ge1$.

Consider the simpler multiplication map

$$
\boxed{
\mathcal D_0(X,Y)=
\Pi\bigl(([\eta_\nu x_\nu+\eta_0y_\nu])_{\nu=1}^3\bigr)
\in H\otimes Q.
}
\tag{11}
$$

We prove generic injection using the full dual target $H\otimes F$.

## Harmonic coupling

Let $e$ be the harmonic degree of a source summand, so $0\le e\le j$ in an $X$ copy and $0\le e\le j-1$ in $Y$. Let $a,t\in\{j+1,j+2\}$ be the coefficient and target harmonic degrees. After collecting the Lefschetz powers, every coupling is the actual tensor

$$
\operatorname{top}_{T_U}(L^{m-a-t-e}hgp),
\qquad h\in\mathcal P_a,\quad g\in\mathcal P_e,\quad p\in\mathcal P_t.
\tag{12}
$$

For $e=0$, precisely the diagonal couplings $a=t$ are nonzero, by the primitive pairing. For every $e\ge1$, all four pairs $(a,t)$ are nonzero. The triangle inequalities hold since $|a-t|\le1\le e$, and the largest variable demand is

$$
a+t+e\le3j+4\le m,
$$

using (3). The two-variable and three-variable harmonic block construction from the [singleton injection proof](20261027-diagonal-singleton-primitive-injection.md#nonzero-coupling) gives a nonzero top product for each such coupling, including odd total parity. Thus the asserted support is exact. No multiplicity assertion about the full tensor product is needed.

## Simultaneous Gram balancing

Use the permutation action of the three image indices together with the symmetric group on $U$. The source Gram has separate scalar blocks on each harmonic summand of the $X$ copies and on $H\otimes\mathcal P_e$ in $Y$. There are no cross Gram blocks between distinct $X$ copies or between $X$ and $Y$, because they use different coefficient slots. The coefficient Gram has separate blocks for the three $\eta_\nu$ slots and $\eta_0$. The target has two scalar blocks $H\otimes\mathcal P_{j+1}$ and $H\otimes\mathcal P_{j+2}$.

Invariant metrics can be chosen so that

$$
\boxed{
\begin{aligned}
G_{\rm source}&=I,\\
G_{\eta_\nu}&=\frac bc I\quad(\nu=1,2,3),\\
G_{\eta_0}&=\frac{2k}{c}I,\\
G_{\rm target}&=\frac{3b+2k}{2c}I.
\end{aligned}
}
\tag{13}
$$

Here an identity on a coefficient slot includes both irreducible summands in (10). We give the transport feasibility explicitly, since the two target levels must be balanced together.

Put $w_a=c_a/c$ for $a=j+1,j+2$, and let $d_e=\dim\mathcal P_e$. For a source harmonic of degree zero, distribute its squared tensor mass between the diagonal pairs $(a,a)$ with probabilities $w_a$. For every positive source harmonic degree, distribute mass between $(a,t)$ with probabilities $w_aw_t$. Every allowed block receives positive mass by the preceding support calculation. Each resulting joint distribution has coefficient and target marginal $(w_{j+1},w_{j+2})$.

Assign total mass $d_e$ for each $X$ copy and $2d_e$ for the $Y$ harmonic, its factor two being $\dim H$. The prescribed source margins are exactly its block dimensions. Summing over $e$ gives coefficient margins $bc_a/c$ for each $\eta_\nu$ and $2kc_a/c$ for $\eta_0$. The target margin is $(3b+2k)c_t/c$, which equals the last scalar in (13) times $\dim(H\otimes\mathcal P_t)=2c_t$.

Positive block scaling realizes these margins. More explicitly, entropy minimization relative to the positive original squared block norms gives scalings by one factor for each source, coefficient, and target block. The feasible distribution above lies in the relative interior of the support polytope, so the factors are finite and positive. Permutation symmetry allows the three $X$ and coefficient copies to have the same metrics. Schur's lemma then gives precisely the operator identities (13). The vertex projection $\Pi$ contributes fixed positive block norms and introduces no additional zero in the harmonic support; on $Y$ it is the identity of $H$.

## Incidence estimate

The source dimension is $3b+2k$. Since

$$
\frac kb=\frac{j}{s+j+3}<\frac12,
$$

the largest coefficient Gram eigenvalue in (13) is $b/c$. On a smooth conic source stratum of coefficient-to-target rank $r$, differentiating local coefficient-kernel sections and applying the three commuting slot projections gives

$$
\dim Y\le\theta r,
\qquad
\boxed{\theta=\frac bc+\frac{3b+2k}{2c}
=\frac{5b/2+k}{c}.}
\tag{14}
$$

This is the same actual-tensor incidence estimate used in the preceding diagonal injection proofs: the coefficient complement contributes at most $rb/c$, the target complement contributes $r(3b+2k)/(2c)$, and the source Gram is the identity.

The needed strict inequality holds throughout (3). Adjacent binomial ratios give

$$
\frac{c_1}{b}=\frac{s+1}{j+1},
\qquad
\frac{c_2}{b}=\frac{(s-1)(s+j+2)}{(j+1)(j+2)},
\qquad
\frac kb=\frac{j}{s+j+3}.
\tag{15}
$$

The first two ratios increase with $s$, while the third decreases. At the smallest allowed value $s=j+2$,

$$
\frac cb=3+\frac2{j+1}>3,
\qquad
\frac52+\frac kb
=\frac52+\frac{j}{2j+5}<3.
\tag{16}
$$

Hence $\theta<1$. Projectivizing each rank stratum makes its source dimension at most $\theta r-1$, while vanishing at a fixed source imposes $r$ independent coefficient conditions. The bad-coefficient incidence is therefore strictly smaller than the coefficient space. A finite smooth rank stratification and proper projection over projective source prove generic injection of (11).

## Deformation to the actual coefficient

Choose a real coefficient tuple $(\eta_0,\eta_1,\eta_2,\eta_3)$ for which (11) is injective. Set $\alpha_0=t\eta_0$ and $\alpha_\nu=\eta_\nu$. For $t\ne0$, replace $Y$ by $Y'=tY$. Equation (6) then becomes

$$
\boxed{
\Pi\Bigl(
\bigl[
\eta_\nu x_\nu+\eta_0y'_\nu
-tsL^{s-1}M_U(\eta_0x_\nu)
\bigr]_{\nu=1}^3
\Bigr).
}
\tag{17}
$$

At $t=0$ this is (11). A nonzero maximal minor remains nonzero for some real $t\ne0$. The source rescaling is invertible there, so the actual three-image map (6) is injective on a nonempty rank open. This proves (7) for three actual restrictions of the same $\alpha$.

Restriction of the full diagonal coefficient space to these four blocks is surjective. Intersect the obtained open with the established nonzero-singleton injection open. Every other actual image $S_i$, $i\in J$, contains the forced common image $K_{\alpha,U}$, so

$$
\bigcap_{i\in J}S_i=K_{\alpha,U}.
\tag{18}
$$

The actual infinity quotient injection into this intersection modulo $K_{\alpha,U}$ now proves (2). The argument uses the raw infinity equation through that established injection; it does not impose stronger primitive compatibility.

All sets $J$ under consideration are finite in number. Their rank opens intersect in the irreducible diagonal coefficient space and admit real points. The resulting raw-kernel rank statement extends to a nonempty complex diagonal open. This proves the simultaneous assertion.

## Remaining type

For generic diagonal $\alpha$, only odd types of size one or three can contribute excess actual linear infinity solutions beyond $u_1(v)=vw$. The [single-pair reconstruction](20261027-single-pair-linear-infinity-reconstruction.md) retains the paired kernel and the exact candidate equations in the first type. The size-three type has $j=s-1$, so the highest coefficient harmonic used in (10) is unavailable there; no continuation of the present estimate to that case is claimed.

The mixed equations for the same actual $\beta$ can couple different infinity types. Equation (2) therefore does not permit separate elimination of the remaining types in the full pencil without controlling those couplings. Generic full degree-one kernel vanishing and RC remain open.
