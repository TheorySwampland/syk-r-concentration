# Polynomial BGG transfer and the upper kernel

Date: 2026-10-23. Author: Lacia research team. Status: proved structural reduction, not independently reviewed; no new generic vanishing. The root entry was reread in full. No finite-instance calculation or enumeration was performed.

The quadratic transfer has a polynomial version that retains the upper coefficient torsion: its source is the kernel of the actual vector-action tuple. The analogous central transfer identifies its torsion kernel and its volume lifting ideal. That ideal is already trivial on the open where all physical cohomology below degree $q$ vanishes, so its unavoidable global depth defect occurs on an earlier bad locus. This separates that central obstruction from the remaining first-wall correction problem.

## Polynomial pairing

Let $q\ge7$ be odd, $N=3q+3$, and

$$
R=\operatorname{Sym}((\Lambda^qV)^*),\qquad
S=\operatorname{Sym}(V^*),\qquad
\mathcal C=\sum_Ic_Ie_I,\qquad
\ell=\sum_i x_i e_i.
$$

Write $\mathcal H^j$ for universal principal cohomology over $R$, and use the forward BGG modules

$$
\mathcal B^j_m=
\frac{\ker[S_m\otimes\mathcal H^j\xrightarrow{\ell}S_{m+1}\otimes\mathcal H^{j+1}]}
{\operatorname{im}[S_{m-1}\otimes\mathcal H^{j-1}\xrightarrow{\ell}S_m\otimes\mathcal H^j]}.
$$

Tensor products with $S_m$ are over $\mathbb C$. All displayed shifts below concern the independent coefficient grading, with $M(a)_d=M_{d+a}$. Put

$$
\mathcal T=\mathcal H^{2q+2},\qquad
\mathcal Q=\mathcal H^{2q+3},\qquad
\mathcal Q_+=\mathcal H^{2q+4},
$$

$$
\Psi:\mathcal T\longrightarrow S_1\otimes\mathcal Q,
\qquad
\psi:\mathcal Q\longrightarrow S_1\otimes\mathcal Q_+,
\qquad
B=\mathcal B^{q+4}_2,\quad K=\mathcal B^{q+5}_2.
$$

Both maps are the actual action $[z]\mapsto\ell[z]$. Then there is a canonical coefficient-graded isomorphism

$$
\boxed{B\cong(\ker\Psi)(1).}
\tag{1}
$$

In particular, this is a statement about polynomial modules, before taking a coefficient localization or a reflexive hull. It does not replace $\ker\Psi$ by all of $\mathcal T$.

To prove (1), use the universal filtered complex $D=\mathcal C+\ell$ from the [principal transfer](principal-quadratic-bgg-transfer.md). Give exterior generators weight one and $x_i$ weight $q-1$. Its total homology is $R\otimes\det V$ in weight $N$. The decreasing filtration by auxiliary degree is bounded at each weight, and its first two pages are $\mathcal H$ and $\mathcal B$. Its $r$-th differential has tridegree

$$
(\Delta\deg_c,\Delta\deg_x,\Delta j)
=(1-r,r,q-r(q-1)).
\tag{2}
$$

The accepted generic gap and the [universal lower-gap theorem](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md) give $\mathcal H^j=0$ for $j\le q$. The second-page source at $(j,m)=(2q+2,0)$ is exactly $\ker\Psi$. Every later outgoing differential from this source lands in physical degree at most five. The target at $(q+4,2)$ is $B$; all its outgoing differentials from the second page onward land in physical degree at most six, and it has no incoming differential of order at least three because its auxiliary degree is two. All these terms are zero. The source and target have weights $2q+2$ and $3q+2$, neither equal to $N$. Their second differential is consequently an isomorphism. Its coefficient degree is $-1$, giving (1).

## Central sequence and lifting ideal

The same argument at $(2q+3,0)$ and $(q+5,2)$ gives a canonical exact sequence

$$
\boxed{
0\longrightarrow(\ker\psi)(1)
\longrightarrow K
\longrightarrow I(2)\otimes\det V
\longrightarrow0,
}
\tag{3}
$$

where $I\subset R$ is the ideal in the [coefficient extension note](coefficient-hartogs-bgg-transfer.md). Here the later source targets have physical degree at most six, and the later target terms have physical degree at most seven, so universal lower vanishing still applies. The source cannot survive in total homology. The target has weight $N$ and its quotient is precisely the auxiliary-filtration-two part of $R\otimes\det V$. No filtration-three part survives: at weight $N$, all auxiliary degrees at least three have physical degree at most six.

Since $\mathcal Q$ is coefficient torsion and $I$ is torsion-free, (3) also proves

$$
\operatorname{tors}_R K\cong(\ker\psi)(1).
\tag{4}
$$

Thus the formerly unspecified torsion kernel of $K\to I(2)\otimes\det V$ is an actual principal vector-action kernel.

Choose a volume form to suppress the determinant factor. The ideal $I$ has the following polynomial description:

$$
\boxed{
f\in I
\iff
\begin{cases}
\mathcal C u=f\,\operatorname{vol},\\
\mathcal C v=\ell u
\end{cases}
\quad\text{for some}\quad
u\in R\otimes\Lambda^{2q+3}V,\quad
v\in S_1\otimes R\otimes\Lambda^{q+4}V.
}
\tag{5}
$$

For homogeneous $f$ of coefficient degree $e$, the primitives have degrees $e-1$ and $e-2$. The equations imply

$$
f\,\operatorname{vol}-D(u-v)=\ell v,
$$

so the volume class lies in filtration two. Conversely, comparing auxiliary degrees zero and one in any such filtered representative gives the two equations in (5). This also fixes the coefficient shift $+2$ in (3).

The filtration-one part of total homology is $\mathfrak m_c\otimes\det V$, where $\mathfrak m_c=(c_I)$: the filtration-zero quotient is $\mathcal H^N=R/\mathfrak m_c$, and its volume representative has no higher outgoing differential. Thus $I$ measures the second lift of the volume class, after the first lift has required membership in $\mathfrak m_c$.

More explicitly, for $f\in\mathfrak m_c$, choose $u$ with $\mathcal C u=f\operatorname{vol}$. The class of $\ell u$ gives a well-defined map

$$
\mathfrak m_c(1)\longrightarrow\mathcal B^{2q+4}_1.
$$

Changing $u$ changes this class by a linear BGG boundary. Its kernel is $I(1)$, and its image is

$$
\ker\!\left[
d_2:\mathcal B^{2q+4}_1\longrightarrow\mathcal B^{q+6}_3
\right].
\tag{6}
$$

Indeed, this is the surviving filtration-one term; its later outgoing terms have physical degree at most seven and hence vanish. The central hull defect is therefore tied to specified upper principal torsion, rather than to an arbitrary saturation quotient.

## Earlier support of the central defect

Define the larger coefficient open

$$
U_{<q}=\{C:H_C^j=0\text{ for every }0\le j<q\},
\qquad Z_{<q}=\operatorname{Spec}R\setminus U_{<q}.
$$

Then

$$
\boxed{I\mathcal O_{U_{<q}}=\mathcal O_{U_{<q}},\qquad V(I)\subseteq Z_{<q}.}
\tag{7}
$$

This is stronger than the previous containment in the bad locus that also allows degree-$q$ cohomology. Every point of $U_{<q}$ is a nonzero coefficient. Hence $\mathcal C:\Lambda^{2q+3}V\to\Lambda^NV$ is locally surjective, and the first equation of (5) has a local solution for every $f$. Specialized top-wedge duality gives $H_C^{2q+4}=0$ there because its complementary physical degree is $q-1$. Pointwise exactness of this finite free principal complex splits locally, so $\mathcal Q_+|_{U_{<q}}=0$. Thus $\ell u$ has a local principal primitive, proving the second equation and (7).

The accepted full generic concentration through dimension $3q+2$ supplies the seed

$$
H_C^j=0\quad(j\le q-1),\qquad \dim V=3q-1.
$$

Indeed, the strict lower window there ends at $q-1$. The accepted conormal-shadow growth theorem, with four added variables, therefore improves the support bound to

$$
\boxed{
\operatorname{codim}V(I)
\ge\operatorname{codim}Z_{<q}
\ge\binom{q+4}{q}.
}
\tag{8}
$$

The seed is part of the [accepted coverage](upstream-synthesis.md#main-result); the precise full-lower-gap growth statement is recorded in the [universal lower-gap theorem](../../syk-r-charge-concentration/msg/universal-lower-gap-bootstrap.md#accepted-geometric-input). No rank-stratum estimate is substituted for that full bad locus.

On $U_{<q}$, equations (3) and (7) specialize to

$$
0\longrightarrow\mathcal Q(1)
\longrightarrow K
\longrightarrow\mathcal O(2)\otimes\det V
\longrightarrow0.
\tag{9}
$$

In particular, the torsion-free quotient of $K$ is locally free there. At a local coefficient ring the sequence splits noncanonically. The forced global nonreflexivity of $I(2)$ is real, but it is not present at a degree-$q$ bad point whose entire earlier gap still holds.

## Exact local depth target

Let $\mathfrak p$ be a minimal support prime of $\mathcal Q$ lying in $U_{<q}$, and put $A=R_{\mathfrak p}$ with maximal ideal $\mathfrak m$. The module $\mathcal Q_{\mathfrak p}$ has finite length. Set

$$
M=\mathcal T_{\mathfrak p},\qquad
T=\operatorname{tors}_A M,\qquad L=M/T,
$$

$$
P=\ker\Psi_{\mathfrak p},\qquad
\overline P=P/\operatorname{tors}_A P,\qquad
C_{\mathrm{corr}}=\Psi(M)/\Psi(T).
$$

The polynomial pairing (1) identifies $\overline P(1)$ with the torsion-free quotient of $B_{\mathfrak p}$. There is an exact sequence

$$
0\longrightarrow\overline P
\longrightarrow L
\longrightarrow C_{\mathrm{corr}}
\longrightarrow0.
\tag{10}
$$

To identify its kernel, if $\Psi(z)=\Psi(t)$ for some $t\in T$, then $z-t\in P$. Also $\operatorname{tors}_A P=P\cap T$. Since $L$ and $\overline P$ are torsion-free and $C_{\mathrm{corr}}$ has finite length, local cohomology gives

$$
\boxed{
0\longrightarrow C_{\mathrm{corr}}
\longrightarrow H^1_{\mathfrak m}(\overline P)
\longrightarrow H^1_{\mathfrak m}(L)
\longrightarrow0.
}
\tag{11}
$$

Consequently

$$
\operatorname{depth}_A\overline P\ge2
\iff
C_{\mathrm{corr}}=0
\quad\text{and}\quad
\operatorname{depth}_A L\ge2.
\tag{12}
$$

The first condition is exactly the simultaneous representative correction from the [principal hook theorem](upper-torsion-image.md#principal-hook-factorization), with its full supported-coefficient formulation in the [descendant note](supported-coefficient-descendant.md). The second is the depth of the torsion-free top quotient itself. Thus the paired module's local depth problem has two specified components. The central volume ideal contributes neither component at this prime, by (9).

Equations (1), (3), (5), (7), and (11) retain all universal upper torsion and distinguish the paired and central modules. They do not prove either condition in (12), or eliminate the generic first-wall cohomology.
