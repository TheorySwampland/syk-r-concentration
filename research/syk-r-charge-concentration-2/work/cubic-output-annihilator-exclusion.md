# Cubic output annihilator exclusion

Date: 2026-10-27. Author: Lacia research team. Status: a uniform output-annihilator theorem for every actual first source, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or independent review was used.

The [three-plane output theorem](three-plane-output-ideal-exclusion.md) controls annihilation by a decomposable cubic. A finite block matrix retains the forced source directions during degeneration and extends that control to arbitrary cubics. The resulting theorem is unrestricted in the source and in the cubic annihilator; the actual secondary cycle equation is not needed.

## Statement

Work over $\mathbb C$. Put

$$
q=2p+5,\qquad N=6p+12,\qquad \dim W=N,\qquad E=\Lambda W,
\qquad H_0=X^p,\qquad T_\eta=H_0^{-1}\eta,
\tag{1}
$$

where $X$ is fixed and symplectic. For a form $h$, write

$$
\operatorname{Ann}^1(h)=\{v\in W:hv=0\}.
\tag{2}
$$

**Cubic-annihilator theorem.** For every $p\ge12$, equivalently odd $q\ge29$, one nonempty Zariski-open set of actual coefficients satisfies

$$
\boxed{
\ker\bigl[hT_\eta:E^{2p+1}\longrightarrow E^{2p+9}\bigr]
=H_0\operatorname{Ann}^1(h)
\quad\text{for every }0\ne h\in E^3.
}
\tag{3}
$$

Consequently every nonforced first output obeys

$$
\boxed{
c\notin H_0W,\quad d=T_\eta c
\quad\Longrightarrow\quad
\operatorname{Ann}^3(d)=0.
}
\tag{4}
$$

This also excludes nonzero annihilators of degrees one and two. In particular, every extra secondary-kernel output has these properties, including every representative obtained by adding a current boundary $\eta v$.

There is a stronger quotient-row conclusion away from the fixed symplectic summand. On the same coefficient open,

$$
\boxed{
h\notin XW,\quad hT_\eta c\in\eta E^4
\quad\Longleftrightarrow\quad c\in H_0W.
}
\tag{5}
$$

The theorem is stated at the fixed symplectic-power specialization $H_0$. No uniform full-$H$ promotion is asserted.

## Retaining the forced directions

The quotient row suggested by (5) is

$$
E^{2p+1}/H_0W\longrightarrow E^{2p+9}/\eta E^4,
\qquad[c]\longmapsto[hT_\eta c].
\tag{6}
$$

It is well-defined because $h$ and $\eta$ are odd:

$$
hT_\eta(H_0v)=h\eta v=-\eta hv.
\tag{7}
$$

To avoid imposing an open condition on the target quotient, use the full finite block matrix

$$
\boxed{
\mathscr A_{h,\eta}:E^4\oplus E^{2p+1}\longrightarrow E^{2p+9},
\qquad(b,c)\longmapsto\eta b+hT_\eta c.
}
\tag{8}
$$

Its universal forced kernel contains

$$
\mathscr F_h=\{(hv,H_0v):v\in W\},\qquad \dim\mathscr F_h=N.
\tag{9}
$$

The dimension is constant because multiplication by $H_0$ on $W$ is injective. Define the bad rank condition

$$
\operatorname{rank}\mathscr A_{h,\eta}
<\dim E^4+\dim E^{2p+1}-N.
\tag{10}
$$

Its complement is exactly $\ker\mathscr A_{h,\eta}=\mathscr F_h$. It automatically makes $\eta:E^4\to E^{2p+9}$ injective: a nonzero kernel vector $(b,0)$ cannot lie in (9).

Condition (10) is a global determinantal condition. It is homogeneous in $\eta$, and scaling $h$ only rescales the source columns corresponding to $c$. More intrinsically, over $\mathbb P(E^3)$ its source bundle is

$$
E^4\otimes\mathcal O
\ \oplus\
E^{2p+1}\otimes\mathcal O(-1),
\tag{11}
$$

with forced subbundle $W\otimes\mathcal O(-1)$ embedded by (9). Thus the bad rank family is closed in the product of projective coefficient and cubic parameter spaces. This formulation includes coefficient rank drops and forced-source limits.

## Decomposable cubic witness

Fix an isotropic three-plane $F$, choose $h_0\in\det F\setminus\{0\}$, and let $Q=W/F$. Put

$$
R_p=\binom{2p-3}{p-1},\qquad
b_p=\frac{79}{240}R_p+1.
\tag{12}
$$

For $p\ge8$, the fixed-plane construction in the [three-plane proof](three-plane-output-ideal-exclusion.md#entire-bad-family-and-moving-plane) supplies a coefficient open $\Omega_F$ whose complement has codimension strictly greater than $b_p$, with both properties

$$
T_\eta^{-1}((F)^{2p+6})=H_0F,
\qquad
\bar\eta:\Lambda^{2p+1}Q\hookrightarrow\Lambda^{4p+6}Q.
\tag{13}
$$

The latter quotient gap is part of that construction, with a stronger quantitative margin. Injection in degree $2p+1$ implies injection in every smaller degree: multiply a hypothetical lower-degree kernel vector by all complementary forms until it reaches degree $2p+1$. A nonzero exterior coordinate has a nonzero such product. In particular, $\bar\eta$ is injective in degrees zero through four.

This gives the required strictness for the carrier filtration:

$$
\eta b\in(F)^3,\quad b\in E^4
\quad\Longrightarrow\quad b\in(F)^3=h_0W.
\tag{14}
$$

Indeed, compare carrier degrees zero, one, and two successively. At each stage the lowest remaining component of $b$ is killed by $\bar\eta$ in degree at most four, so that component vanishes.

Now suppose $\eta\in\Omega_F$ and $\mathscr A_{h_0,\eta}(b,c)=0$. Equation (8) gives $\eta b\in(h_0)$, so (14) writes $b=h_0w$. Using oddness,

$$
0=\eta h_0w+h_0T_\eta c
=h_0T_\eta(c-H_0w).
\tag{15}
$$

The annihilator of the blade $h_0$ is precisely $(F)$. The first assertion in (13) therefore gives $c-H_0w=H_0f$ for some $f\in F$. Taking $v=w+f$ yields

$$
(b,c)=(h_0v,H_0v)\in\mathscr F_{h_0}.
\tag{16}
$$

Thus (10) fails nowhere on $\Omega_F$. The entire fixed-$h_0$ bad coefficient locus, including any failure of the degree-four coefficient injection, has codimension strictly greater than $b_p$.

The use of (14) is essential. Merely controlling the dimension of $\ker(h_0T_\eta)$ would allow extra source directions to converge to forced ones when the cubic is deformed. The augmented matrix (8) prevents that loss.

## Symplectic degeneration and all cubic parameters

Lefschetz decomposition gives

$$
E^3=P_X^3\oplus XW.
\tag{17}
$$

Every cubic $h\notin XW$ has a nonzero primitive component. Its projective symplectic orbit closure contains an isotropic decomposable cubic. To see this, first make the coefficient of a highest-weight primitive vector $x_1x_2x_3$ nonzero by a symplectic change of basis. A generic strictly dominant one-parameter subgroup makes that weight the unique leading weight. It also dominates the highest weight of $XW$, because $\omega_3$ evaluates as $a_1+a_2+a_3>a_1=\omega_1$ for positive dominant weights.

The matrix (8) is symplectically equivariant with $H_0$ fixed. Along a symplectic orbit, its bad coefficient fibers have equal dimensions. Because the full determinantal bad family is projective over $\mathbb P(E^3)$, fiber dimension is upper semicontinuous. The decomposable limit therefore has a bad coefficient fiber at least as large as that at the original cubic. Consequently,

$$
\boxed{
h\notin XW
\quad\Longrightarrow\quad
\operatorname{codim}_{E^q}\{\eta:(10)\text{ holds}\}>b_p.
}
\tag{18}
$$

Allowing all cubics outside $XW$ costs at most $\binom N3-1$ projective parameters. The closure of their bad coefficient image thus has codimension strictly greater than

$$
\boxed{
b_p-\left(\binom N3-1\right)
=\frac{79}{240}\binom{2p-3}{p-1}+2-\binom{6p+12}{3}.
}
\tag{19}
$$

This is positive for every $p\ge12$. A sufficient scalar endpoint inequality is

$$
\frac{79}{240}\binom{21}{11}>\binom{84}{3}.
\tag{20}
$$

The binomial $R_p$ has successive ratio $4-2/p>3$. For $p\ge12$, the successive ratio of $\binom{6p+12}{3}$ is bounded by $(44/41)^3<2$. Hence (20) propagates to every larger $p$. These are scalar inequalities, not exterior instances.

Removing the proper closure in (19) gives one coefficient open on which (8) has exactly its forced kernel for every $h\notin XW$. Equation (5) follows immediately.

## The symplectic summand

It remains to handle a nonzero cubic $h=Xv$. Since $p\ge2$, multiplication by $X$ is injective in degree $2p+7$. Therefore

$$
(Xv)d=0\quad\Longleftrightarrow\quad vd=0
\qquad(d\in E^{2p+6}).
\tag{21}
$$

Intersect the preceding coefficient open with the established simultaneous [line-output open](shifted-odd-row-factor-exclusion.md). Equation (21) then gives

$$
\ker((Xv)T_\eta)=\mathbb CH_0v.
\tag{22}
$$

Also $\operatorname{Ann}^1(Xv)=\mathbb Cv$, because $X$ is injective in degree two. This proves (3) for $h\in XW$.

For $h\notin XW$, if $hT_\eta c=0$, then $(0,c)$ lies in the kernel of (8). Its exact description (9) gives $c=H_0v$ with $hv=0$. The converse follows from (7). This completes the proof of (3).

The explicit codimension (19) concerns augmented-row failures outside $XW$. The final theorem additionally intersects a known nonempty line-output open; no new combined codimension bound for that final intersection is claimed.

## Output consequence

If a nonforced first output $d=T_\eta c$ admitted a nonzero cubic annihilator $h$, equation (3) would force $c\in H_0W$, a contradiction. This proves (4). A nonzero annihilator of degree one or two can be multiplied by suitable vectors to give a nonzero cubic annihilator, so those degrees vanish as well.

Adding $H_0v$ to a source adds $\eta v$ to its output and does not change whether the source is forced. Thus (4) holds for every output representative of an extra secondary class. In particular, a remaining extra output cannot be annihilated by any nonzero evaluated cubic coefficient, even one with large support and no linear factor. This is stronger than excluding only decomposable cubic annihilators or membership in a three-plane covector ideal.

The additional equation $\eta d=0$ is compatible with this conclusion but was not used. Neither that cycle equation nor $d^2=0$ is shown here to force a cubic annihilator. Outputs with no annihilator in degrees at most three remain possible, and full secondary-kernel minimality and R-charge concentration remain open.
