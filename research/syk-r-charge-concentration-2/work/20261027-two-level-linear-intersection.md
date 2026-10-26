# Two-level diagonal linear intersection

Date: 2026-10-27. Author: Lacia research team.

Status: generic exactness of the forced vector-Koszul family is proved for every actual linear infinity type with at least seven singleton pairs. The proof uses both primitive target components and the same actual coefficient restrictions. It does not settle the types with one, three, or five singleton pairs, or the full degree-one kernel of the pencil.

The [unit entry](../ENTRY.md) was read in full. No finite $(q,N)$ instance, enumeration, or numerical rank calculation is used. This extends [lower diagonal linear intersection](20261027-diagonal-lower-linear-intersection.md); its exact two-image criterion and deformation retain the actual coefficient throughout.

## Statement

Use the diagonal setup $n=3s+3$, $D=L^s$, $\alpha\in(T_n)_{s+1}$. For an odd singleton set $J$, write

$$
|J|=2a+1,\qquad U=J^c,\qquad
j=s-a,\qquad m=|U|=s+2j+2.
\tag{1}
$$

There is a nonempty diagonal Zariski open on which, simultaneously for every relevant $J$ with $|J|\ge7$,

$$
\boxed{
\mathcal I_{\alpha,J}=\kappa(T_U)_{j-1},
\qquad \kappa(w)(v)=v e_Jw.
}
\tag{2}
$$

Here $\mathcal I_{\alpha,J}$ is the multiplicity of $V_J$ in the actual equation

$$
(v\alpha)M(v\alpha)u_1(v)=0,
\qquad M=(L^s:E^{2s+3}\to E^{4s+3})^{-1}.
$$

The zero space is understood for $j=0$. That case is the preceding highest-type elimination. For $j=1$, the [previous range theorem](20261027-diagonal-lower-linear-intersection.md#statement) already applies whenever $s\ge4$, as required by $|J|\ge7$. Thus it remains to prove (2) under

$$
\boxed{j\ge2,\qquad s\ge j+3.}
\tag{3}
$$

## Both primitive targets

Work temporarily on $T_m=T_U$ and set $L=L_U$. The two-image criterion has target

$$
Q_0=\frac{(T_m)_{s+j}}{L^s(T_m)_j}.
$$

Its complete dual under Boolean top pairing is

$$
\boxed{Q_0^*=L\mathcal P_{j+1}\oplus\mathcal P_{j+2}.}
\tag{4}
$$

Indeed, $Q_0^*=\operatorname{Ann}(L^s)_{j+2}$. The primitive string of $\mathcal P_{j+1}$ has length $s$, so $L\mathcal P_{j+1}$ is annihilated by $L^s$. The string of $\mathcal P_{j+2}$ has length $s-2$, so that summand is also annihilated. All lower primitive degrees survive multiplication by $L^s$ in this degree. Thus (4) uses exactly both available target levels, with the indicated power of $L$ on the lower one.

Write

$$
c_r=\dim\mathcal P_{j+r}\quad(r=1,2,3),
\qquad A=c_2+c_3,\qquad F=c_1+c_2,
$$

and let

$$
b=\binom mj,\qquad k=\binom m{j-1}.
\tag{5}
$$

For each of three coefficient slots choose a copy of

$$
\mathcal A=\mathcal P_{j+2}\oplus\mathcal P_{j+3}.
$$

Embed the first two copies into degree $s$ and the third into degree $s+1$ by

$$
\begin{aligned}
\eta_\nu&=L^{s-j-2}h_{\nu,2}+L^{s-j-3}h_{\nu,3},
&&\nu=1,2,\\
\eta_0&=L^{s-j-1}h_{0,2}+L^{s-j-2}h_{0,3},
&&h_{\nu,r}\in\mathcal P_{j+r}.
\end{aligned}
\tag{6}
$$

All these Lefschetz embeddings are injective under (3). In particular, the string length of $\mathcal P_{j+3}$ is $s-4$, and the largest displayed exponent on that representation is $s-j-2\le s-4$ because $j\ge2$.

We will prove generic injection of the actual multiplication map

$$
\boxed{
(x_1,x_2,y)\longmapsto
[\eta_1x_1-\eta_2x_2+\eta_0y]\in Q_0,
}
\tag{7}
$$

with source $(T_m)_j\oplus(T_m)_j\oplus(T_m)_{j-1}$. Pairing with (4) gives the tensor

$$
\operatorname{top}_{T_m}
\bigl((\eta_1x_1-\eta_2x_2+\eta_0y)(Lp_1+p_2)\bigr),
\qquad p_r\in\mathcal P_{j+r}.
\tag{8}
$$

## Coupling support

Decompose each source copy into Boolean harmonics. For a source harmonic of degree $e$, the nonzero coefficient-target couplings in (8) have the following support:

| Source harmonic degree | Coefficient $\mathcal P_{j+2}$, target $\mathcal P_{j+1}$ | Coefficient $\mathcal P_{j+2}$, target $\mathcal P_{j+2}$ | Coefficient $\mathcal P_{j+3}$, target $\mathcal P_{j+1}$ | Coefficient $\mathcal P_{j+3}$, target $\mathcal P_{j+2}$ |
| --- | --- | --- | --- | --- |
| $e=0$ | zero | nonzero | zero | zero |
| $e=1$ | nonzero | nonzero | zero | nonzero |
| $e\ge2$ | nonzero | nonzero | nonzero | nonzero |

To verify the table, let the coefficient harmonic degree be $d\in\{j+2,j+3\}$ and the target harmonic degree be $\ell\in\{j+1,j+2\}$. The remaining power of $L$ makes the top pairing

$$
\operatorname{top}_{T_m}(L^{m-d-e-\ell}h_dg_ep_\ell).
$$

The triangle condition is $e\ge d-\ell$, giving exactly the table. Every allowed block is nonzero by the disjoint two-variable and three-variable harmonic construction used in [paired stabilization](20261027-diagonal-paired-stabilization.md#actual-tensor). The largest number of used variables is

$$
(j+3)+j+(j+2)=3j+5\le m,
$$

so the remaining power of $L$ is always available. At equality in a triangle inequality the even block construction applies; otherwise the odd case is supplied by one three-variable block. Thus no allowed block is being replaced by an abstract independent tensor.

## Feasible Gram margin

We next balance the actual tensor using its support table. For a source copy of total dimension $B$, where $B=b$ or $k$, prescribe its coefficient and target masses proportionally to the representation dimensions. The coefficient mass on $\mathcal P_{j+2}$ and the target mass on $\mathcal P_{j+2}$ are respectively

$$
R=B\frac{c_2}{A},\qquad
T=B\frac{c_2}{F}.
\tag{9}
$$

The source harmonic margins are their dimensions. In particular, the $e=0$ margin is one and the $e=1$ margin is $m-1$.

The support table admits a strictly positive allocation with these margins whenever

$$
\boxed{R>1,\qquad T>1,\qquad R+T>m+1.}
\tag{10}
$$

Here is an elementary transport check. The $e=0$ mass must occupy the coefficient-$j+2$, target-$j+2$ corner. After removing this mass, the $e=1$ layer can use the three corners other than coefficient-$j+3$, target-$j+1$. The total capacity of these three corners is

$$
\min\{B-1,R+T-2\}.
$$

If $B>m$, (10) makes this capacity strictly larger than its required mass $m-1$. Reserve small positive masses in every allowed corner, allocate the remaining $e=1$ mass, and fill the remaining row and column margins by the unrestricted $e\ge2$ layers. These higher layers can share the residual positive $2\times2$ table proportionally to their dimensions. If $B=m$, there is no higher layer: its three $e=1$ masses are explicitly

$$
B-T,\qquad R+T-B-1,\qquad B-R,
$$

which are all positive by (10). This proves the required interior feasibility in both cases.

We verify (10) uniformly. Adjacent primitive ratios give

$$
\frac{c_2}{A}
=\frac{(j+3)(s-1)}{(s-2)(s+2j+3)},
\qquad
\frac{c_2}{F}
=\frac{(s-1)(s+j+2)}{s(s+2j+3)}.
\tag{11}
$$

Since $B\ge k\ge m$, the first ratio is larger than $(j+3)/(m+1)$, giving $R>1$. The second ratio is larger than $1/3$ under (3), giving $T>1$. Their sum satisfies

$$
\boxed{
\frac{c_2}{A}+\frac{c_2}{F}
=1+\frac{s^2-s+2j+4}{s(s-2)(s+2j+3)}>1.
}
\tag{12}
$$

If $j\ge3$, then $k\ge\binom m2>m+1$, so (12) gives $R+T>m+1$. For the boundary $j=2$, the smaller source dimension is $k=m=s+6$. Formula (12) gives the strict uniform excess

$$
m\left(\frac{c_2}{A}+\frac{c_2}{F}\right)-(m+1)
=\frac{16(s+3)}{s(s-2)(s+7)}>0.
\tag{13}
$$

Thus (10) holds for both source dimensions and every parameter in (3).

## Simultaneous balancing

Construct the positive allocation above for each of the three source copies, giving each copy its own proportional share of the two target margins. Their target masses add to

$$
\frac{2b+k}{F}c_1,\qquad \frac{2b+k}{F}c_2.
$$

This is a feasible positive three-slot transport plan on the actual nonzero coupling support. To realize it by invariant Hermitian metrics, minimize relative entropy against the positive squared norms of those coupling blocks, subject to the prescribed source, coefficient, and target margins. Interior feasibility gives a positive minimizer. The Lagrange multiplier equations express each minimizing block mass as its original norm times one positive factor from each of its three representation slots. These factors are exactly invariant metric rescalings on the irreducible blocks.

The source and coefficient copies remain orthogonal. Cross Gram entries between distinct copies vanish because each coefficient copy only couples to its corresponding source copy. Within a copy, different harmonic degrees are inequivalent irreducible symmetric-group modules, so Schur's lemma makes their Gram blocks scalar. Consequently the resulting metrics satisfy

$$
\boxed{
\begin{aligned}
G_{\rm source}&=I,\\
G_{\rm coefficient}
&=\operatorname{diag}\left(\frac bA I_{\mathcal A},
\frac bA I_{\mathcal A},\frac kA I_{\mathcal A}\right),\\
G_{\rm target}&=\frac{2b+k}{F}I_{\mathcal P_{j+1}\oplus\mathcal P_{j+2}}.
\end{aligned}
}
\tag{14}
$$

Both target levels and both coefficient representations have been balanced together. Choosing their metrics independently for different source copies would not justify (14); the single feasible three-slot transport and its entropy scaling supply the common target metric.

## Incidence threshold

For a smooth conic source stratum on which the coefficient-to-target rank is $r$, the tangent-kernel projection estimate applied to (14) gives

$$
\dim Y\le\theta r,
\qquad
\boxed{\theta=\frac bA+\frac{2b+k}{F}.}
\tag{15}
$$

The first summand uses the largest coefficient Gram eigenvalue, since $k\le b$. The second is the target Gram eigenvalue. This is the same actual-tensor incidence argument as in the preceding note, with the two-component target retained.

The exact ratios are

$$
\frac Ab
=\frac{(s-2)(s+j+2)(s+2j+3)}{(j+1)(j+2)(j+3)},
\qquad
\frac Fb=\frac{s(s+2j+3)}{(j+1)(j+2)},
\qquad
\frac kb=\frac{j}{s+j+3}.
\tag{16}
$$

For fixed $j$, both first ratios increase with $s$, and the third decreases. Thus $\theta$ is largest at the lower endpoint $s=j+3$. There its gap is exactly

$$
\boxed{
1-\theta\big|_{s=j+3}
=\frac{(5j+12)(5j+13)}{6(2j+5)(j+3)^2}>0.
}
\tag{17}
$$

Hence $\theta<1$ throughout (3). Projectivizing a rank-$r$ conic stratum gives dimension at most $\theta r-1$. Vanishing at a fixed source imposes $r$ independent coefficient equations. The bad-coefficient incidence therefore has dimension smaller than the full coefficient dimension. A finite smooth rank stratification and proper projection over the projective source prove generic injection of (7), using the actual coefficient subspaces (6).

## Actual pair intersection

Recall the exact criterion from [the preceding note](20261027-diagonal-lower-linear-intersection.md#two-image-criterion). With

$$
M_U=(L^s:(T_U)_{j+1}\to(T_U)_{s+j+1})^{-1},
$$

the actual two-image map is

$$
\mathcal D(x_1,x_2,y)
=\left[\alpha_1x_1-\alpha_2x_2+\alpha_0y
-sL^{s-1}M_U\bigl(\alpha_0(x_1-x_2)\bigr)\right].
\tag{18}
$$

Its injection is equivalent to injection of the two individual primitive maps and to their intersection being exactly $K_{\alpha,U}=\{C_i(z_iw):w\in(T_U)_{j-1}\}$.

Choose a real triple from the nonempty injection open of (7). Such triples exist because its rank condition is defined over the reals. Set $\alpha_0=t\eta_0$, $\alpha_1=\eta_1$, and $\alpha_2=\eta_2$. For $t\ne0$, the source change $y'=ty$ turns (18) into

$$
\left[\eta_1x_1-\eta_2x_2+\eta_0y'
-tsL^{s-1}M_U\bigl(\eta_0(x_1-x_2)\bigr)\right].
$$

At $t=0$ this is the injective map (7), so a nonzero maximal minor remains nonzero for some real $t\ne0$. This proves a nonempty open of actual pair intersections equal to $K_{\alpha,U}$.

These coefficient data are precisely independent restriction blocks of one diagonal form:

$$
\alpha|_{U\cup\{i_\nu\}}=\alpha_0+z_{i_\nu}\alpha_\nu,
\qquad i_1,i_2\in J.
$$

Restriction from the full diagonal coefficient space is surjective. Intersect its resulting nonempty open with the singleton-injection open. The [actual infinity intersection bound](20261027-diagonal-linear-infinity-intersection.md#intersection-bound) then gives

$$
\mathcal I_{\alpha,J}/\kappa(T_U)_{j-1}
\hookrightarrow
\left(\bigcap_{i\in J}S_i\right)/K_{\alpha,U}=0.
$$

The forced family is always present, so equality (2) follows. As before, the finite set of opens for the relevant $J$ intersects in the irreducible diagonal coefficient space. Real points give the compact-positivity argument, and the polynomial raw-symbol rank condition promotes the conclusion to a nonempty complex Zariski open.

## Remaining type

This theorem replaces the earlier sloping parameter range by the complete range $|J|\ge7$. Together with the one-pair representation reduction, all possible excess actual linear infinity solutions are confined to the three singleton sizes

$$
\boxed{|J|=1,\ 3,\ 5.}
$$

This is a bound on the singleton type, not a claim that these remaining multiplicities are bounded independently of $s$. Their paired degrees still grow with $s$. The argument does not establish generic injection of the two-image map at $s=j+1$ or $s=j+2$, and does not use the mixed or $\tau^2$ equations of the full pencil on the surviving vector-Koszul family.
