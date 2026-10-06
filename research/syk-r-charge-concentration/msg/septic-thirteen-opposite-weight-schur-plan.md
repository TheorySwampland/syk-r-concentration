# Opposite-weight Schur criterion for the thirteen-variable repair

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: complete analytic criterion and one specified small bilinear diagnostic plan, before any such diagnostic. The parent requested a repair outside the obstructed torus family and suggested using only an existing opposite-weight block. No new coefficient seed, matrix rank trial, dense pairing, or Schur scalar has been computed here.

## Fixed premise and source

Use the actual thirteen-variable triple $\delta_0=\sigma_0+t\rho_0+t^2\Psi_0$ retained in `septic-auxiliary13-torus.json`, SHA-256 `20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6`. Its exact criterion is fixed in `septic-thirteen-fifteen-auxiliary-extension.md`, SHA-256 `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358`. The length-one and length-two maps are invertible by their recorded nonzero block determinants. At length three, all positive-to-negative blocks are invertible by their recorded determinants; the only defective block is weight zero.

The separately authorized exact diagnostic gives a two-dimensional rational radical for that $92$-dimensional zero-weight block, with basis

$$
K=\langle\alpha,\beta\rangle,\qquad
\alpha=e_4e_5e_6e_7e_8.
\tag{1}
$$

Use exactly the second primitive integer column from `septic-thirteen-zero-block-diagnostic.json`, SHA-256 `af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e`, as $\beta$; its $\alpha$ coordinate is zero. The diagnostic source and the [uniform torus-obstruction proof](septic-thirteen-torus-obstruction-progress.md) are under separate fresh review. This plan is conditional on acceptance of that exact nullity and on independent acceptance of the previously recorded other block determinants before any positive concentration result is promoted. None of those blocks is replayed by this plan.

The complete length-three source is

$$
E=\Lambda^5X\oplus t\Lambda^3X\oplus t^2X,
\qquad\dim X=13,
$$

and its pairing is

$$
B_0(u,v)=\lambda(u\delta_0v),\qquad
\lambda=[t^2e_0\cdots e_{12}].
\tag{2}
$$

It is alternating. Give $e_j$ weight $j-6$ and $t$ weight zero. Write $E_w$ for the complete weight-$w$ source including every $t$ component. The original form pairs $E_w$ with $E_{-w}$. The full radical is (1), provided the stated block premises hold.

## Actual perturbation and exact second-order sign

Fix $w>0$. Let $\nu_+$ and $\nu_-$ be actual weighted-degree-seven perturbing coefficients of torus weights $+w$ and $-w$ respectively. Each is a linear combination of actual septic monomials, $t$ times quintic monomials, and $t^2$ times cubic monomials. They therefore alter the same three physical coefficient forms in every string length. Put

$$
\delta_{a,b}=\delta_0+a\nu_++b\nu_-.
\tag{3}
$$

Define, in the retained ordered bases,

$$
A_w=B_0|_{E_w\times E_{-w}},\qquad
P_+=B_{\nu_+}|_{K\times E_{-w}},\qquad
P_-=B_{\nu_-}|_{K\times E_w},
\tag{4}
$$

where $B_\nu(u,v)=\lambda(u\nu v)$. Thus $P_\pm$ are two-row matrices in the ordered kernel basis $(\alpha,\beta)$, and $A_w$ is one already retained square block. No sign is absorbed into the opposite-weight basis.

On $E_w\oplus E_{-w}$, the original alternating block and its inverse are

$$
J_w=\begin{pmatrix}0&A_w\\-A_w^{\mathsf T}&0\end{pmatrix},
\qquad
J_w^{-1}=\begin{pmatrix}0&-A_w^{-\mathsf T}\\A_w^{-1}&0\end{pmatrix}.
\tag{5}
$$

The row from $K$ to that ordered sum is $(bP_-,aP_+)$. Since the full matrix in kernel-first order has lower-left block equal to the negative transpose, its kernel Schur complement has second-order term

$$
ab\,S_w,
\qquad
\boxed{S_w=P_+A_w^{-1}P_-^{\mathsf T}
-P_-A_w^{-\mathsf T}P_+^{\mathsf T}.}
\tag{6}
$$

This formula uses only the one $E_w\times E_{-w}$ inverse. The other original weight blocks and an arbitrary nondegenerate complement of $K$ in $E_0$ do not enter its second-order coefficient. Their inverse is needed abstractly to define the full Schur complement, but no large inverse needs to be formed.

The first-order restriction to $K$ vanishes by weight. More strongly, the torus-obstruction proof shows $\alpha\wedge E_0=0$, so it vanishes for every exterior coefficient variation, including weight zero. Terms proportional to $a^2$ or $b^2$ also vanish at second order: their two inserted nonzero weights cannot sum to zero. Corrections to the inverse contribute only order three and above. Thus (6) is the complete second-order coefficient for the actual two-direction family.

The scalar to test is

$$
\boxed{s_w=(P_+)_{\alpha}A_w^{-1}(P_-)_{\beta}^{\mathsf T}
-(P_+)_{\beta}A_w^{-1}(P_-)_{\alpha}^{\mathsf T}.}
\tag{7}
$$

The $2\times2$ matrix $S_w$ has upper-right entry $s_w$ and lower-left entry $-s_w$. If $s_w\ne0$, it is nonsingular. Specializing $a=b=\varepsilon$, the effective kernel form is $\varepsilon^2S_w+O(\varepsilon^3)$; its determinant has nonzero leading coefficient $\varepsilon^4s_w^2$. The full length-three determinant is therefore a nonzero polynomial in $\varepsilon$, because its complementary determinant is nonzero at zero.

The length-one and length-two determinants are already nonzero at $\varepsilon=0$, so they also remain nonzero away from finitely many values. Consequently one nonzero rational scalar (7) proves that the same actual pencil (3), with $a=b$, meets all three required coefficient opens simultaneously. No evaluation of a new full pairing is required. The exact uniform criterion would then give GCW and fixed RC at $N=30,32,36$ for the accepted old seeds, including the new dimension $36$ from the twenty-three-dimensional old seed. This consequence remains conditional until (7) is proved nonzero and the entire combined certificate and assembly pass fresh review.

## Smallest useful proposed block

To couple $\alpha$ to any source, a perturbing coefficient must be supported in its complementary set

$$
Y=\{0,1,2,3,9,10,11,12\},
\qquad\text{weights }\{-6,-5,-4,-3,3,4,5,6\}.
$$

For cubic or quintic coefficients on this set, the largest possible absolute weight is $15$; for septics it is $6$. Thus $w=15$ is the highest weight that can couple to $\alpha$. The already retained length-three block $A_{15}$ has size only $8$ and determinant $46224$ modulo $65521$, so it is invertible over the rationals. Its source comprises seven degree-five monomials and one $t$ times degree-three monomial at each weight; no $t^2$ source has weight $15$.

At weight $\pm15$, all coefficient monomials disjoint from $\alpha$ are exactly the following two directions on each side:

$$
\begin{aligned}
\nu_{+,3}&=t^2e_{10}e_{11}e_{12},&
\nu_{-,3}&=t^2e_0e_1e_2,\\
\nu_{+,5}&=t\,e_3e_9e_{10}e_{11}e_{12},&
\nu_{-,5}&=t\,e_0e_1e_2e_3e_9.
\end{aligned}
\tag{8}
$$

Their actual auxiliary weights are $15, -15, 15, -15$ respectively, and all have physical weighted degree seven. An authorized exact diagnostic could reconstruct the one $8\times8$ integer block, solve its rational linear systems once, and evaluate the $2\times2$ table

$$
(s_{jk})_{j,k\in\{3,5\}},
\qquad
s_{jk}=s_{15}(\nu_{+,j},\nu_{-,k}).
\tag{9}
$$

This is a fixed finite bilinear calculation, not a coefficient search or a determinant trial at a new form. If any entry is nonzero, its actual opposite-weight pair is an explicit sufficient repair through (7). If all four entries vanish, this diagnostic alone proves nothing about other weights or higher-order terms; its result would be preserved without automatically trying a new direction.

For independent construction of a row in (4), pair a retained source label $(i,I)$ with a coefficient $t^k e_K$ and a basis label $(j,J)$. The entry is zero unless $i+j+k=2$ and the exterior supports are pairwise disjoint with union all thirteen coordinates. Otherwise the entry is the literal sign of the ordered tuple $(I,K,J)$, multiplied by the kernel-coordinate coefficient when the row is $\beta$. This is the same pairing convention as (2), with no transpose or coefficient-position shortcut.

No matrix entry of this proposed Schur diagnostic has yet been evaluated. Its proof and exact four-direction specification are presented for review before further authorization.
