# Fixed image fiber and the actual linear strand

Date: 2026-10-27. Author: Lacia research team.

Status: an exact description and a dimension bound for every fiber of the actual multiplier-image map, awaiting independent review. The linear strand of the quadratic coefficient module recovers the full literal annihilator of the orthogonal kernel. Two formal endpoint branches have especially small fibers, but the stronger cross-batch strand constraint excludes both for every odd $q\ge11$; those conditional conclusions are potentially relevant only at small $q$. The dimension of the moving-image family and the full $9\rho$ bound remain open.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The inputs are the [actual cycle converse](factor-koszul-cycle-and-shifted-pencil-20261025.md#every-cohomological-cycle-is-an-actual-column) and the established [linear-strand Betti bound](high-linear-strand-bound-20261025.md#saturated-quadratic-image). The subsequent [low-degree primitive and high-strand theorem](low-degree-primitive-rank-and-high-strand-20261027.md) further constrains which endpoint branches can occur. This note concerns fiber dimension rather than another minimum-rank estimate.

## Actual image projection

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $E=\Lambda R$, and $t=q-3$. Let $\gamma\in E_q$ be balanced and put

$$
H=\operatorname{Ann}(\gamma)/(\gamma),\qquad
A=H^q,\qquad B=H^{q+1},\qquad U=E_t.
$$

Fix a nonzero class $b\in B$ and its actual multiplier image

$$
W=Ub\subset H^{2q-2}=A^*,\qquad r=\dim W=\rho(b),\qquad C=W^\perp\subset A.
\tag{1}
$$

The relevant projection is the actual quotient

$$
\pi_W:A^*\twoheadrightarrow A^*/W\cong C^*.
\tag{2}
$$

Define the linear space

$$
F_W=\{c\in B:Uc\subseteq W\}
=\ker\left[B\longrightarrow\operatorname{Hom}(U,C^*),\ c\longmapsto\pi_W\circ\mu_c\right].
\tag{3}
$$

The fiber over $W$ of the rank-$r$ multiplier-image map is exactly the nonempty open subset

$$
\{[c]\in\mathbb P(F_W):\rho(c)=r\}.
\tag{4}
$$

Indeed, inclusion $Uc\subseteq W$ and equality of dimensions are equivalent to $Uc=W$. Thus the fiber is irreducible and has dimension $\dim F_W-1$. No replacement of (2) by unrestricted matrix rows is involved.

Literal top pairing gives another exact description:

$$
\boxed{
F_W=\{c\in B:ca=0\text{ literally for every }a\in C\},\qquad
\dim F_W=\dim\frac{H^{2q-3}}{UC}.
}
\tag{5}
$$

For the first equality, $Uc\subseteq W$ says that $\operatorname{top}(Fca)=0$ for every $F\in U$ and $a\in C$. Since $ca$ has degree $n-t$, perfect exterior pairing makes this equivalent to $ca=0$. The second equality is the perfect pairing between $B$ and $H^{2q-3}$. Products of cycle representatives used here are independent of all incoming boundary choices.

## Entire actual linear strand

Let $S=\operatorname{Sym}(R^*)$ and let

$$
\mathscr K=\ker\left[S\otimes A\xrightarrow{x\wedge}S(1)\otimes H^{q+1}\right]
$$

be the balanced kernel. Its pieces in degrees zero and one vanish. The quadratic presentation embeds $A^*$ as $\kappa(A^*)\subset\mathscr K_2$. Put

$$
M_W=S\cdot\kappa(W)\subset\mathscr K.
\tag{6}
$$

For each degree $k$, define the literal annihilator submodule

$$
N_W^k=\{c\in H^k:ca=0\text{ in }E\text{ for every }a\in C\}.
\tag{7}
$$

The word “literal” is essential: these products are tested in the exterior algebra, not after passing again to principal cohomology. The spaces (7) form an exterior submodule of $H$.

**Theorem.** For $0\le p\le q-2$, there are natural identifications

$$
\boxed{
\operatorname{Tor}^S_p(M_W,\mathbb C)_{p+2}
\cong
\{c\in H^{2q-2-p}:E_pc\subseteq W\}
\cong N_W^{2q-2-p}.
}
\tag{8}
$$

To prove this, a Koszul cycle in the indicated component has coefficients in $(M_W)_2=\kappa(W)$. There are no boundaries, because $(M_W)_1=0$. Its cycle equation is the same equation inside the ambient balanced kernel, since $M_W\subset\mathscr K$.

The complete quadratic resolution realizes every ambient cycle of this degree as

$$
\Phi_p(c)=\sum_{|I|=p}\kappa(e_Ic)\otimes e_I^*,
\qquad c\in\bigl(E/(\gamma)\bigr)^{2q-2-p}.
$$

The coefficients belong to the cohomological hyperplane $\kappa(A^*)$ exactly when $\gamma e_Ic=0$ for every $I$. The form $\gamma c$ has degree $n-p$, so perfect top pairing makes this equivalent to $\gamma c=0$. Requiring the coefficients to lie in the smaller space $\kappa(W)$ is then precisely $E_pc\subseteq W$. This proves the first identification in (8), retaining the actual coefficient and excluding the extra scalar quadratic generator.

For the second, $E_pc\subseteq W=C^\perp$ means $\operatorname{top}(Fca)=0$ for every $F\in E_p$ and $a\in C$. Since $ca$ has degree $n-p$, this is equivalent to literal vanishing of $ca$. In particular,

$$
N_W^{2q-2}=W,\qquad N_W^{q+1}=F_W.
\tag{9}
$$

Thus (8) recovers an actual annihilator module from the coefficient-preserving linear strand. It does not replace that module by all cycles of its saturated hull.

## Dimension bound for the fixed image

Let $h$ be the generic polynomial rank of $\kappa(W)$ and let

$$
G_W=\bigl(\operatorname{Frac}(S)\,\kappa(W)\bigr)\cap(S\otimes A),\qquad
M=\binom{h+2}{2}.
\tag{10}
$$

The saturated hull $G_W$ lies in $\mathscr K$, so $(G_W)_0=(G_W)_1=0$. Hence inclusion $M_W\subseteq G_W$ induces an injection on every component in (8): both homology spaces are literal cycle spaces with no incoming boundaries in that degree. The established high-strand theorem gives

$$
\boxed{
\dim N_W^{2q-2-p}
\le\binom M{p+2}-\binom{h+1}{p+2}.
}
\tag{11}
$$

At $p=t$, this is the fixed image fiber bound

$$
\boxed{
\dim F_W
\le B_t(h):=\binom{\binom{h+2}{2}}{t+2}-\binom{h+1}{t+2}.
}
\tag{12}
$$

Since $b\in F_W$, the right side is positive for an actual image. Formula (12) supplies dimension information, whereas the single-cycle argument only uses its nonvanishing to lower-bound $h$.

Two formal endpoint branches give especially small conditional bounds:

$$
\boxed{
M=t+2\quad\Longrightarrow\quad F_W=\mathbb Cb;
}
\tag{13}
$$

$$
\boxed{
M=t+3\quad\Longrightarrow\quad \dim F_W\le t+3=q.
}
\tag{14}
$$

The subtracted binomial in these two cases vanishes: the displayed equalities and $t\ge2$ give $h+1<t+2$. Thus (13) says that the actual projective multiplier-image map has a one-point fiber there, including the absence of any additional direction with stationary image. In (14), its fiber dimension is at most $q-1$.

The subsequent [low-degree primitive and high-strand theorem](low-degree-primitive-rank-and-high-strand-20261027.md) proves the additional necessary condition

$$
M\ge\max\{q-1,\,2q-10\}.
$$

Since $t+2=q-1$ and $t+3=q$, both branches (13)--(14) are therefore impossible for every odd $q\ge11$. Their small-fiber conclusions are potentially applicable only when $q\le9$, subject to the remaining actual constraints. They do not supply a nonvacuous large-$q$ estimate of $\dim F_W/r$. The general fiber bound (12) remains valid throughout the stronger permitted range of $M$.

Both branches also satisfy

$$
\boxed{N_W^q=0,\qquad E_{q-2}C=H^{2q-2}.}
\tag{15}
$$

For (13), apply (11) at $p=t+1$. For (14), the same application gives $\dim N_W^q\le1$. If $0\ne a\in N_W^q$, then $Ra\subseteq F_W$ and $\dim Ra\ge n-q=2q-2$, contradicting (14). The shadow estimate follows from the relative Cartan normalization: if a subspace $L$ kills $a$ cohomologically, the unique linear primitives and degree-two balanced injection give one boundary adjustment of $a$ killed literally by all of $L$. Its nonzero degree-$q$ representative has the factor $\operatorname{vol}(L)$, so $\dim L\le q$. Finally, duality between the literal annihilator (7) and $H/(EC)$ gives the second assertion in (15).

## First fixed-column generation loss

Fix an actual multiplier $D\in U$ whose column is surjective and assume $b\in K_D=\ker(D:B\to A^*)$. Put $Q_D=H/(DH)$, let $\pi:H\to Q_D$, and retain $J=\ker(U\xrightarrow{b}A^*)$.

The first generation loss in the restricted conormal target has the exact dual

$$
\boxed{
\left(\frac{Q_D^{2q-3}}{\pi(UC)}\right)^*
=F_W\cap K_D.
}
\tag{16}
$$

Consequently its dimension is at most $B_t(h)$. Conditionally, it is exactly one in branch (13), since $b$ belongs to the intersection, and is at most $q<r$ in branch (14), using the established $r\ge q+1$ bound. As established above, neither endpoint branch can occur for odd $q\ge11$.

For clarity, the full target still has the exact two-loss sequence

$$
0\longrightarrow
\frac{(U/J)\otimes C}{\overline{\mathcal R}_{D,C}}
\longrightarrow
\frac{Q_D^{2q-3}}{\pi(JC)}
\longrightarrow
\frac{Q_D^{2q-3}}{\pi(UC)}
\longrightarrow0,
\tag{17}
$$

where $\overline{\mathcal R}_{D,C}$ is the image in $(U/J)\otimes C$ of the actual kernel of $U\otimes C\to Q_D^{2q-3}$. Thus (12) controls the rightmost term while preserving the projection (2) and the actual principal boundaries. It does not bound the leftmost projected-relation loss.

More generally, the fibers of the actual image map have the dimensions in (4), with the cap (12); imposing $D$ replaces $F_W$ by $F_W\cap K_D$. A rank-stratum dimension estimate additionally needs control of the image of that map. Neither the Betti bound nor the actual cycle converse permits replacing the remaining moving-image problem by a freely chosen Grassmannian family. The full nine-column conormal estimate is therefore not claimed.
