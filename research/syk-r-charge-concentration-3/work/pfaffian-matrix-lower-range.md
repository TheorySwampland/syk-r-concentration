# Lower-range injection of the actual two-form matrix

Date: 2026-10-28. Status: complete consequence of the first-compound theorem and the established low socle lemma; independent review remains pending. Higher compounds and full Pfaffian exactness remain open.

Let $q\ge7$ be odd, let $\dim W=2q+3$, and let $\dim U=q$. Write $M=H_\eta(W)$ for a full generic odd q-form on W, and let $\boldsymbol\beta=(\beta_{ij})$ be the actual skew matrix of two-forms.

The [first-compound theorem](pfaffian-spin-eta.md) proves injection in degree q for a fixed spin-body witness, and then for generic independent entries:

$$
\boldsymbol\beta:U\otimes M^q\hookrightarrow U^*\otimes M^{q+2}.
\tag{1}
$$

This extends to the entire lower range on the same coefficient open:

$$
\boxed{\boldsymbol\beta:U\otimes M^b\hookrightarrow U^*\otimes M^{b+2}
\qquad(0\le b\le q).}
\tag{2}
$$

Indeed, the [low socle lemma](universal-normal-slice.md) and generic injectivity of $\eta$ in exterior degrees at most three give $\operatorname{Soc}(M)^d=0$ for every $d\le q+1$. For $d<q-1$, this is immediate because $vx=0$ in cohomology has no possible incoming boundary and hence holds literally for every vector v. In degree $q-1$, writing $vx=\eta c(v)$ and wedging by v reduces the assertion to injectivity of $\eta$ on W. The displayed socle lemma handles degrees q and $q+1$.

Suppose $x\in U\otimes M^b$ is killed by the matrix in (2), with $b<q$. For every $\gamma\in\Lambda^{q-b}W$, the even entries commute with $\gamma$, so (1) forces $\gamma x=0$. If x were nonzero, choose the largest $j<q-b$ with $\Lambda^jW\,x\ne0$. A nonzero component of that product is a socle element in degree $b+j\le q-1$, a contradiction. This proves (2).

The assertion also has an exact universal polynomial form. Let $S_\eta$ and $P_\beta$ be the polynomial rings in all independent coefficients of $\eta$ and the skew two-form entries. For every $b\le q$, the universal $\eta$-cohomology module $\mathcal H_\eta^b$ is $S_\eta$-torsion-free: there is no incoming term for $b<q$, while at $b=q$ it embeds in the quotient by the primitive scalar column $1\mapsto\eta$. Therefore generic injection (2), followed by localization and torsionfreeness of the source, gives

$$
\boxed{
\ker\left[
\boldsymbol\beta:
U\otimes P_\beta\otimes\mathcal H_\eta^b
\longrightarrow U^*\otimes P_\beta\otimes\mathcal H_\eta^{b+2}
\right]=0
\qquad(0\le b\le q).}
\tag{3}
$$

Arbitrary polynomial dependence on both coefficient families is retained. The fixed three-form spin-body witness also satisfies (2) after intersecting its established full $\eta$ open with the socle open.

This does not make higher exterior compounds injective automatically. Applying k matrix factors sequentially raises the physical degree by $2k$, and the later factors leave the range controlled by (2). In particular the required maps on $\Lambda^kU\otimes H_\eta^{q+1-k}$ for $k\ge2$ remain separate obligations. No full RC conclusion is drawn.
