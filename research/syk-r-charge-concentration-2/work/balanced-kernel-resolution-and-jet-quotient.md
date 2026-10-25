# Balanced kernel resolution and jet quotient

Date: 2026-10-25. Author: Lacia research team.

Status: complete linear resolution and exact exterior-module reductions, awaiting independent review. The remaining secondary common radical is identified with one specific graded piece of an actual jet quotient. Its vanishing is not proved. The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank certificate is used.

This note extends the [balanced quadratic-kernel presentation](20261025-balanced-quadratic-kernel.md) and the [linear-prolongation exclusion](secondary-linear-prolongation-exclusion.md). The first result determines the full polynomial resolution; the second retains the higher exterior relations in the hyperplane generator quotient.

## Balanced setup

Let $q\ge7$ be odd, let $V$ have dimension $n=3q-2$, and put $E_V=\Lambda V$. Let $\gamma\in E_V^q$ be balanced, so

$$
\Gamma=\gamma\wedge:E_V^{q-1}\xrightarrow{\sim}E_V^{2q-1}.
\tag{1}
$$

Write

$$
Q=E_V/(\gamma),\qquad
\mathcal H=H_\gamma,
\qquad A=\mathcal H^q,\quad B=\mathcal H^{q+1}.
$$

Let $S=\operatorname{Sym}(V^*)$, let $z=\sum_i y_ie_i$ be the universal vector, and write $\partial=z\wedge-$. The polynomial kernel module is

$$
\mathscr K_d
=\ker\bigl(S_d\otimes A\xrightarrow{\ \partial\ }
S_{d+1}\otimes B\bigr).
\tag{2}
$$

The preceding note gives its quadratic generators

$$
\kappa_u(z)=\bigl[z\Gamma^{-1}(zu)\bigr],
\qquad [u]\in Q^{2q-2},
\tag{3}
$$

and the presentation

$$
S(-3)\otimes Q^{2q-3}
\xrightarrow{\ \partial\ }
S(-2)\otimes Q^{2q-2}
\longrightarrow\mathscr K\longrightarrow0.
\tag{4}
$$

## Complete linear resolution

**Theorem.** The presentation (4) extends to the minimal $2$-linear resolution

$$
\boxed{
0\longrightarrow S(-2q)\otimes Q^0
\longrightarrow\cdots\longrightarrow
S(-4)\otimes Q^{2q-4}
\xrightarrow{\ \partial\ }
S(-3)\otimes Q^{2q-3}
\xrightarrow{\ \partial\ }
S(-2)\otimes Q^{2q-2}
\longrightarrow\mathscr K\longrightarrow0.
}
\tag{5}
$$

Every arrow preceding the final quotient is actual multiplication by the same universal vector $z$.

It suffices to prove exactness of the polynomial $\partial$-complex on $Q$ in exterior degrees $j\le2q-3$. Take a polynomial representative $f\in S_d\otimes E_V^j$ of a cycle in $Q$. There is a polynomial $g$ such that

$$
\partial f=\gamma g,
\qquad g\in S_{d+1}\otimes E_V^{j+1-q}.
$$

Applying $\partial$ gives $\gamma\partial g=0$, up to the immaterial common sign. The exterior degree of $\partial g$ is $j+2-q\le q-1$. Balancedness makes multiplication by $\gamma$ injective through that degree, so $\partial g=0$. Exactness of the ordinary polynomial Koszul complex on $E_V$ gives $g=\partial h$. Consequently

$$
\partial(f+\gamma h)=0,
$$

because $\partial\gamma=-\gamma\partial$. Koszul exactness again gives $f+\gamma h=\partial u$. Thus $[f]=\partial[u]$ in $Q$. Negative exterior or polynomial degrees are interpreted as zero, so the argument also includes the left endpoint of (5).

All entries in (5) have positive polynomial degree, so the resolution is minimal. Its Betti numbers are explicitly

$$
\boxed{
\beta^S_{i,i+2}(\mathscr K)
=\dim Q^{2q-2-i}
=\binom n{2q-2-i}-\binom n{q-2-i},
\quad 0\le i\le2q-2,
}
\tag{6}
$$

with all other graded Betti numbers zero. The binomial convention is zero outside the valid range. The dimension formula uses injection by $\gamma$ on every incoming degree at most $q-2$.

In particular, the projective dimension and regularity are

$$
\operatorname{pd}_S\mathscr K=2q-2,
\qquad \operatorname{reg}_S\mathscr K=2.
\tag{7}
$$

The last free term is nonzero. At the homogeneous maximal ideal, the [Auslander–Buchsbaum formula](https://stacks.math.columbia.edu/tag/090U) therefore gives

$$
\operatorname{depth}_S\mathscr K=q.
\tag{8}
$$

These statements concern the actual embedded polynomial kernel, not a matrix space chosen from its dimensions.

## Scalar generator and the second strand

Let $\mathscr K_{\mathrm{coh}}$ be the submodule generated in degree two by the cycle hyperplane

$$
\mathcal H^{2q-2}=A^*\subset Q^{2q-2}.
$$

The preceding scalar-extension theorem gives

$$
0\longrightarrow\mathscr K_{\mathrm{coh}}
\longrightarrow\mathscr K
\longrightarrow\mathbb C(-2)
\longrightarrow0.
\tag{9}
$$

The complete resolution makes the effect of this one scalar generator explicit. The long exact Tor sequence, together with (6), shows that the only possible shifts in homological degree $i$ for $\mathscr K_{\mathrm{coh}}$ are $i+2$ and $i+3$. Moreover, for $2q-1\le i\le n-1$,

$$
\boxed{
\operatorname{Tor}_i^S(\mathscr K_{\mathrm{coh}},\mathbb C)
\cong
\operatorname{Tor}_{i+1}^S(\mathbb C(-2),\mathbb C),
}
\tag{10}
$$

so this entire tail lies in degree $i+3$ and has dimension $\binom n{i+1}$. At $i=n-1$, it is nonzero. Therefore

$$
\operatorname{pd}_S\mathscr K_{\mathrm{coh}}=n-1,
\qquad \operatorname{reg}_S\mathscr K_{\mathrm{coh}}=3,
\qquad \operatorname{depth}_S\mathscr K_{\mathrm{coh}}=1.
\tag{11}
$$

Thus removing the scalar quadratic generator changes the resolution substantially, even though the two modules define the same sheaf away from the coefficient origin. The full module in (5), rather than only its cohomological quadratic submodule, is the relevant object for the jet calculation.

## Hyperplane coefficient

Fix a nonzero $x\in V$, choose $V=W\oplus\mathbb Cx$, and write

$$
\gamma=\eta+x\delta,
\qquad \eta\in\Lambda^qW,
\quad \delta\in\Lambda^{q-1}W,
\quad \dim W=N=3q-3.
\tag{12}
$$

Put $M=H_\eta$ and $A_0=M^{q-1}$. Balancedness implies that $\eta$ is injective on $\Lambda^{q-2}W$: a supposed kernel vector $u$ would make $xu$ a degree-$(q-1)$ kernel vector of $\gamma$, contrary to (1). This holds for every $x$, not only a general one.

Consequently $M$ is supported in degrees $q-1$ through $2q-2$. The block decomposition of (1) identifies its remaining middle action as

$$
\delta:A_0\xrightarrow{\sim}M^{2q-2}.
\tag{13}
$$

For example, the first block of $\Gamma(a+xb)$ is $\eta a$ and the second is $\delta a-\eta b$. The first has kernel $A_0$, while the cokernel of the incoming $\eta$ in the second block is $M^{2q-2}$. Since $\Gamma$ is invertible, the induced map is (13).

All other actions of $\delta$ on $M$ are zero for degree reasons. The actual mapping cone therefore gives a graded $\Lambda W$-module projection

$$
\pi:\mathcal H\longrightarrow M^{\ge q}
\tag{14}
$$

with kernel

$$
\boxed{\qquad
\ker\pi=x\mathcal H+K_x,
\qquad
K_x=\ker[x:A\to B]=xA_0\subset A.
\qquad}
\tag{15}
$$

Here $K_x$ is included in exterior degree $q$. To check the entire module statement, the cone kernel in degree $j$ is

$$
x\left(M^{j-1}/\delta M^{j-q}\right).
$$

In degree $q$ this is $xA_0$. In higher degrees it is filled by multiplication by $x$ on the preceding degree of $\mathcal H$, because (14) is onto $M^{\ge q}$. The only possible top exception is removed by (13). Thus (15) retains all degrees, not just the bottom vector-space sequence.

## First jet

Define the first-derivative span of the actual quadratic generators at $x$ by

$$
J_x=\operatorname{span}_{u,y}
\left\{
\left[y\Gamma^{-1}(xu)+x\Gamma^{-1}(yu)\right]
\right\}\subset A,
\tag{16}
$$

where $[u]\in Q^{2q-2}$ and $y\in V$. Euler's identity for the quadratic expression (3) gives $K_x\subseteq J_x$ once its values span $K_x$.

That spanning statement can be checked directly. For any $h\in A_0$, take $u=\delta h$ in the chosen complement. Then $\gamma h=xu$, so $\Gamma^{-1}(xu)=h$ and $\kappa_u(x)=xh$. Conversely, for arbitrary $u$, the reduction of $\Gamma^{-1}(xu)$ modulo $x$ is an $\eta$-cycle in degree $q-1$. Hence the values of (3) at $x$ are precisely $K_x$.

Projection (14) of the derivative in (16) is

$$
\left[y\,\bigl(\Gamma^{-1}(xu)\bmod x\bigr)\right]\in M^q.
$$

It follows that

$$
\boxed{\qquad
\pi(J_x)=W A_0,
\qquad
A/J_x\cong M^q/(W M^{q-1}).
\qquad}
\tag{17}
$$

Thus the remaining degree-$q$ generator space is exactly the first-jet deficiency. The fact that $\mathscr K$ is generated by quadrics with the resolution (5) does not itself imply that the first derivatives in (16) span $A$; the actual embedding through $\Gamma^{-1}$ remains part of the problem.

## Entire residual module

The first-jet description extends to the whole exterior module. Define

$$
\mathcal F_\eta=M/(\Lambda W\,A_0),
\qquad
G_\eta=M^q/(W A_0).
$$

Using (15)--(17), one obtains the canonical quotient

$$
\boxed{\qquad
\mathcal F_\eta
\cong
\frac{\mathcal H}{x\mathcal H+E_VJ_x}
\quad\text{as a graded }\Lambda W\text{-module}.
\qquad}
\tag{18}
$$

Indeed, $\pi(E_VJ_x)=\Lambda W\,(WA_0)$, which is exactly the part of $\Lambda W A_0$ in degrees at least $q$. Its preimage under (14) is $E_VJ_x+x\mathcal H+K_x$. The last term is already contained in $J_x$. The bottom degree $A_0$ has been removed on the left, and $\mathcal H$ starts in degree $q$, so the quotient is precisely (18).

Equation (18) retains all relations in the balanced cohomology module. Replacing its right side by a free exterior module on $A/J_x$ would generally discard relations needed at the target degree.

## One remaining generator layer

The injection of $\eta$ through degree $q-2$ is enough to prove

$$
\boxed{\qquad M=\Lambda W\,M^{q-1}+\Lambda W\,M^q.\qquad}
\tag{19}
$$

For completeness, let $Q_\eta=\Lambda W/(\eta)$. A socle class $[z]\in Q_\eta^d$ with $d\le2q-4$ satisfies

$$
xz=\eta P_x\quad(x\in W),
\qquad \deg P_x=d+1-q\le q-3,
$$

whenever the primitive degree is nonnegative. The primitives are unique. Multiplying by $x$ and using injection in the next degree gives $xP_x=0$. Polarization, or the ordinary vector Koszul complex, gives $P_x=xu$ for one $u$. Then $x(z+\eta u)=0$ for every $x$, and $d<N$ forces $z=-\eta u$. The smaller degrees with no possible primitive vanish directly. Thus

$$
\operatorname{soc}(Q_\eta)_d=0\qquad(d\le2q-4).
$$

Exterior duality identifies minimal annihilator generators in degree $j$ with the dual socle in degree $N-j$. Hence $\operatorname{Ann}(\eta)$ has no generators in degrees $j\ge q+1$. It has none below $q-1$ by the lower injection. Quotienting by the principal incoming ideal proves (19).

It follows that $\mathcal F_\eta$ is generated in the single degree $q$, with generator space $G_\eta$. In particular,

$$
\Lambda^{q-6}W\otimes G_\eta
\twoheadrightarrow\mathcal F_\eta^{2q-6}.
\tag{20}
$$

This is a canonical surjection, not an equality with a free module.

## Unique radical transition

Put $t=q-5$ and let

$$
R^p=\bigcap_{H\in\Lambda^tW}
\ker(H:M^p\to M^{p+t}).
$$

Cohomological exterior duality gives

$$
(R^p)^*
\cong M^{N-p}/\bigl(\Lambda^tW\,M^{N-p-t}\bigr).
\tag{21}
$$

By (19), if $N-p\ge q+t=2q-5$, every generator can supply the first degree-$t$ factor. The quotient in (21) is then zero. If $p\ge q+4$, its multiplication target is at least $2q-1$, outside the support of $M$. Consequently

$$
\boxed{
R^p=0\quad(p\le q+2),
\qquad
R^p=M^p\quad(p\ge q+4).
}
\tag{22}
$$

The only undecided transition degree is $p=q+3$. At that degree, the exact description is

$$
\boxed{\qquad
(R^{q+3})^*
=\mathcal F_\eta^{2q-6}
\cong
\left(\frac{\mathcal H}{x\mathcal H+E_VJ_x}\right)^{2q-6}.
\qquad}
\tag{23}
$$

This is the target that occurs in the injective quadratic-curvature obstruction of the linear-prolongation theorem. In particular,

$$
\dim R^{q+3}
\le\binom N{q-6}\dim G_\eta.
\tag{24}
$$

Vanishing of $G_\eta$ would suffice, but it is stronger than necessary: (23) only asks that its particular degree-$(q-6)$ exterior shadow vanish after the actual relations are imposed.

## Remaining question

The balanced polynomial kernel now has a fully determined minimal resolution, including the long second strand created by removing its scalar generator. The secondary radical is reduced to the single transition quotient (23), with its complete balanced-module presentation (18). Neither the first-jet deficiency nor its required exterior shadow is proved to vanish. The next step must use the actual inverse $\Gamma^{-1}$, the geometry of $J_x$, or the multiplication relations of $\mathcal H$ to control that graded quotient. The linear-resolution statement alone does not provide a new RC range.
