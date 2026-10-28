# Reduction of the two carrier source to one odd channel

Date: 2026-10-28. Status: every nonfirst source component is excluded from a generic two-carrier kernel, uniformly for $s\ge2$. A sharper rank and intersection profile is proved for the remaining first source. Its complete elimination remains open.

The remaining low-overlap problem concerns only multiplication by the first odd base coefficient on $E_{2s-1}$. This is a whole-source statement: arbitrary mixtures involving either middle source or the last source are removed. No separation of Lefschetz components inside the remaining first source is asserted.

## Actual setup

Retain $N=6s+2$, $D=L^s$, $T=(\Lambda W/(D))_{4s}$, and

$$
Z=Z_1\oplus Z_2\oplus Z_3\oplus Z_4
=E_{2s-1}\oplus E_{2s-2}\oplus E_{2s-2}\oplus E_{2s-3}.
$$

The four independent base coefficients have degrees $(2s+1,2s+2,2s+2,2s+3)$. Fix two decomposable carriers and their complete projected image

$$
V=\theta P_i+\eta P_j\subset T,
\qquad v=\dim V,
\qquad H_s=\binom{4s+2}{2s}.
$$

Then $v\le2H_s$. For a nonzero source $z$, write

$$
I_z=\{C_\gamma z:\gamma\text{ varies}},\qquad
r=\dim I_z,\qquad k=\dim(I_z\cap V),\qquad \rho=r-k.
$$

The accepted [ordered incidence theorem](carrier-source-incidence.md) gives a nonempty actual base open on which every surviving projected kernel satisfies

$$
r<\frac{144}{79}v.
\tag{1}
$$

The next rank theorem is strong enough to remove three entire source channels from (1).

## Exact minimum in a middle channel

**Theorem.** For every nonzero $z\in E_{2s-2}$, multiplication by the full degree-$(2s+2)$ coefficient family into $T$ has rank at least

$$
\boxed{M_s=
\binom{4s+4}{2s+2}-\binom{4s+4}{2}.}
\tag{2}
$$

Equality holds at an isotropic decomposable source. Every higher pure Lefschetz source type has strictly larger rank.

The general extraction formula in [base-extraction-rank.md](base-extraction-rank.md) applies to

$$
z_j=L^j e_1\cdots e_{2s-2-2j},
\qquad 0\le j\le s-1.
$$

Put $a=s-j-1$, $m=3s+1-2a$, and $K=2s+2$. Telescoping its primitive-dimension sum gives the exact rank

$$
\begin{aligned}
M_j={}&2\sum_{h=0}^{a-1}\binom{2a}{h}
\binom{2m}{K-2a+h}
+\binom{2a}{a}\binom{2m}{K-a}\\
&-\binom{N-2a}{K-2a-2}.
\end{aligned}
\tag{3}
$$

The positive part is equivalently twice the upper strict-majority convolution plus its central tie term:

$$
[t^K](1+t)^{2m}
\left(\binom{2a}{a}t^a
+2\sum_{h=a+1}^{2a}\binom{2a}{h}t^h\right).
$$

We prove that (3) strictly increases with $j$. For one step with $a\ge1$, put $b=6s+2-4a$ and $u_i=\binom{2a-2}{i}$. Expanding two moved active sites and four added complement sites gives

$$
M_{j+1}-M_j=[t^K](1+t)^b(P_a(t)-Q_a(t)),
\tag{4}
$$

where

$$
\begin{aligned}
P_a(t)={}&2\sum_{i=a+1}^{2a-2}u_it^i
\bigl((1+t)^4-(1+t)^2\bigr)\\
&+u_at^a(4t+10t^2+8t^3+2t^4)\\
&+u_{a-1}t^{a-1}(1+2t+4t^2+4t^3+t^4),\\
Q_a(t)={}&t^{2a}(1+t)^{2a}(1+2t).
\end{aligned}
\tag{5}
$$

Empty sums and out-of-range binomial coefficients are zero. In deriving $P_a$, the sole negative term is canceled using $u_{a-2}=u_a$.

Both polynomials have nonnegative coefficients and total mass $3\cdot4^a$. Their supports lie in $[a-1,2a+2]$ and $[2a,4a+1]$, respectively. The only nonautomatic cumulative comparisons are:

* Above exponent $2a$, the $P_a$ tail has mass at most $4a+6$, while the $Q_a$ tail has mass $3\cdot4^a-1$.
* Above exponent $2a+1$, the $P_a$ tail has mass at most two, while the $Q_a$ tail has mass $3\cdot4^a-2a-3$.

The latter quantities are strictly larger for every $a\ge1$. Thus $P_a$ is stochastically smaller than $Q_a$.

If $a\le s-2$, the coefficient weight $e\mapsto\binom b{K-e}$ is nonincreasing for $e\ge a-1$, with a strict decrease where their cumulative distributions differ. Therefore (4) is positive.

At the first step $a=s-1$, the first two weights lie across the binomial center, but

$$
\binom b{K-(a-1)}=\binom b{K-(a+1)}.
$$

Move the mass of $P_a$ at $a-1$ to $a+1$. This leaves (4) unchanged. It also leaves the two tail comparisons above unchanged, because $a+1\le2a$. The folded distribution begins at $a$, where the coefficient weight is nonincreasing, and has positive mass before the support of $Q_a$. The comparison is again strict. This proves $M_{j+1}>M_j$ throughout the range.

At $j=0$, the primitive-level extraction formula gives exactly (2). A closed symplectic rank-drop locus in $\mathbb P(E_{2s-2})$ contains one of these highest Lefschetz types. Their rank minimum therefore controls every nonzero form, not only pure types. This proves the theorem.

## The last channel and arbitrary mixtures

A highest last-slot source $L^j e_1\cdots e_d$ has degree $2s-3$. Multiplying it by a fresh isotropic vector produces a highest middle-slot source at the same $j$. Restricting the last coefficient to that vector times an arbitrary middle coefficient reproduces the middle evaluation image. Hence every nonzero last-slot source also has evaluation rank at least $M_s$, by the same Borel reduction.

If a full source $z\in Z$ has a nonzero component in any of these three channels, vary only that channel's independent coefficient. Its image is contained in $I_z$, so

$$
\boxed{z_2\ne0\text{ or }z_3\ne0\text{ or }z_4\ne0
\quad\Longrightarrow\quad r(z)\ge M_s.}
\tag{6}
$$

This step permits arbitrary mixtures with the first channel and arbitrary complexity within the nonzero component.

## Separation from the surviving rank band

The binomial ratios give

$$
M_s=\left(4+\frac{2}{2s+1}\right)H_s
-\binom{4s+4}{2}.
$$

Also

$$
\frac{H_s}{\binom{4s+4}{2}}
\ge\frac{\binom{4s+2}{4}}{\binom{4s+4}{2}}
\ge\frac{35}{11}>\frac{79}{28}
\qquad(s\ge2).
$$

The middle ratio is the product

$$
\frac{(4s)(4s-1)}{12}
\frac{4s+2}{4s+4}\frac{4s+1}{4s+3},
$$

whose three factors increase with $s$; their lower endpoint product is $35/11$. Consequently

$$
\boxed{M_s>\frac{288}{79}H_s\ge\frac{144}{79}v.}
\tag{7}
$$

Equations (1), (6), and (7) prove the whole-source reduction:

$$
\boxed{
\ker[C_\gamma:Z\to T/V]\subseteq Z_1=E_{2s-1}
\quad\text{for generic actual base }\gamma.}
\tag{8}
$$

For a fixed carrier pair this is a nonempty base-open statement. Finitely many prescribed pairs can be handled on the same base by intersecting their opens.

## Sharper profile in the remaining odd channel

Once (8) is established, the remaining equation is simply $\gamma_a z_1\in V$. Only the first odd base coefficient acts on it. Its inherited actual channel metrics satisfy

$$
G_{Z_1}=I,\qquad G_{\mathcal B_1}\le\alpha_1I,
\qquad G_{T,1}=\beta_1I,
\qquad
\alpha_1<\frac14,\quad
\beta_1=\frac{2(s+1)}{3(4s+3)}\le\frac2{11}.
$$

Apply the same unprojected and projected tangent-incidence arguments to this channel alone. On a smooth conic source stratum of dimension $t$,

$$
t\le(\alpha_1+\beta_1)r,
\qquad
t\le(\alpha_1+\beta_1)\rho+\beta_1v.
$$

After excluding their proper bad coefficient projections, every surviving source satisfies

$$
\rho<\frac{\beta_1}{1-\alpha_1-\beta_1}v
<\frac8{25}v.
$$

Since $k\le v$, the complete first-channel profile is

$$
\boxed{
\rho<\frac8{25}v,\qquad
r<\frac{33}{25}v,\qquad
\dim(\text{remaining source cone})<\frac8{25}v.}
\tag{9}
$$

The exact whole-source minimum from [base-extraction-rank.md](base-extraction-rank.md) gives

$$
r\ge R_s^{\rm ex}>2H_s\ge v.
$$

Combining this with (9) yields

$$
\boxed{k>\frac{17}{25}r,\qquad
R_s^{\rm ex}\le r<\frac{66}{25}H_s.}
\tag{10}
$$

Thus a surviving source must lie in the one odd channel, have rank within a narrow band above the minimum, and place more than $68\%$ of its actual coefficient-evaluation image inside the complete carrier sum.

The generic first-coefficient open used here pulls back to the full independent base parameter space and intersects the prior base-injection and channel-reduction opens. The source may depend on all actual coefficients; no fixed-source assumption enters (8)--(10).

## Exclusion of every decomposable first source

There is a further uniform exclusion for a fixed pair of critical decomposable carriers. Put $p=2s$ and $N=3p+2$. If the carriers are proportional, the accepted one-carrier theorem already gives full injection. Otherwise their supporting $p$-planes have intersection dimension $c<p$.

The central Lefschetz map

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
$$

gives the following elementary carrier fact. If a decomposable form $\xi$ of degree $a\ge p$ satisfies $\xi u=Db$ in degree $2p$, wedging by every vector in its support makes $b$ divisible by all $a$ factors. If $a>p$, this forces $b=0$. If $a=p$, it forces $b$ to be a scalar multiple of $\xi$.

Consequently each critical carrier image has dimension $H_s-1$. Their raw intersection contains the image of the decomposable union carrier of degree $2p-c>p$, and this entire union-carrier image injects modulo $D$. Its dimension is

$$
\binom{N-(2p-c)}c=\binom{p+c+2}{c}\ge1.
$$

Thus, for two distinct critical carriers,

$$
\boxed{v\le2H_s-3.}
\tag{11}
$$

For every nonzero decomposable first source $z\in E_{p-1}$, the exact base evaluation theorem therefore gives projected coefficient rank at least

$$
R_s^{\rm ex}-v
\ge\frac{H_s}{2s+1}-4s.
$$

This is strictly greater than the dimension of its projective parameter space:

$$
\boxed{
\frac{H_s}{2s+1}-4s
>(2s-1)(4s+3)=\dim\operatorname{Gr}(2s-1,W).}
\tag{12}
$$

Indeed $H_s\ge\binom{4s+2}{4}$, and three times the resulting scalar margin is

$$
16s^3-24s^2-19s+9
=16(s-2)^3+72(s-2)^2+77(s-2)+3>0.
$$

Incidence over the full source Grassmannian now has dimension smaller than the actual first-base-coefficient space. Its projection is closed because the Grassmannian is projective. Hence one nonempty first-coefficient open has no decomposable source in the projected kernel. Intersecting with the earlier base opens proves:

$$
\boxed{
\text{Every surviving two-critical-carrier kernel source is a
nondecomposable form in }E_{2s-1}.}
\tag{13}
$$

This holds uniformly for all $s\ge2$ and for every fixed pair. Finitely many prescribed carrier pairs can again be treated on the same actual base. No assertion that an arbitrary low-rank source is decomposable is used.

## Remaining low-overlap obligation

The complete mixed-slot and high-overlap carrier consequences of (9) are recorded separately in the branch synthesis. The genuinely remaining case consists of two critical carriers with smaller overlap, acting on a nondecomposable first odd source subject to (10).

A higher pure Lefschetz highest type having large evaluation rank does not imply that the corresponding component of a mixed source can be discarded. Such a mixed form can degenerate to the primitive component, and the accepted rank theorem alone does not separate its projections. Likewise, small evaluation rank has not been identified with a low border rank or a prescribed common-factor model.

No general source classification inside (10), and no forced generic failure of the two-carrier map, is established here. The progress is the uniform removal of three full channels and the stronger one-channel profile. All primitive projections and the same actual carrier quotient are retained; no finite exterior instance or numerical rank certificate is used.

## Subsequent result

The full projected gap left open here, in the research range $p=2s\ge4$, $N=3p+2$, and $D=\omega^s$, is subsequently established in [grassmannian-normal-gap.md](grassmannian-normal-gap.md). Together with the actual carrier incidence, that theorem injects the full source after each fixed two-carrier quotient. A common base open for finitely many carrier tests then gives vanishing of the coefficient-linear universal response. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the universal-response conclusion without using the new rank-gap theorem. Both new derivations await separate independent review. The argument above is unchanged; general pencil/global-section descent and universal RC remain open.
