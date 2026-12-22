# Global pair summation and the exact one-site closure pencil

Date: 2026-10-28. Status: the global summation, equivalent closure conditions, and correlated pencil below are proved; independent review pending. They use the accepted actual defect and pair-source decomposition from [gaudin-dunkl-closure.md](gaudin-dunkl-closure.md). Full Dunkl closure remains unproved.

The pair defects can be summed exactly before imposing the kernel equations. The result is a one-site formula on the entire source $\ker F^2$, with two explicit product conditions equivalent to closure. The actual kernel supplies an affine pencil on this same source. Its leading coefficient leaves a specified product obstruction; a solution of that pencil has not been shown to eliminate the obstruction.

## One-site source

Fix $i$. Work on the remaining $M=3p-2$ Boolean sites, with algebra $T'$, deletion $F$, and raising operator $L$. Put

$$
G=\pi_{p-1}^{T'}\left(\sum_{j\ne i}a_jz_j\right)^{p-1},
\qquad
H=\pi_p^{T'}\left(\sum_{j\ne i}a_jz_j\right)^p.
$$

Every primitive degree-$p$ source has a unique form

$$
\boxed{k=u-z_iFu,\qquad u\in E_i:=\ker(F^2:T'_p\to T'_{p-2}).}
\tag{1}
$$

Indeed, writing $k=u+z_iv$, the two primitive equations are $Fu+v=0$ and $Fv=0$. Conversely (1) is primitive for every $u\in E_i$. Thus the one-site restriction is onto $E_i$; no source component is removed.

For $j\ne i$, let $R_j$ set $z_j=0$, let $f_j$ be deletion at $j$, and let $h'_{ij}$ be the actual degree-$(p-1)$ projected power on the sites excluding $i,j$. The primitive component of $R_jG$ is exactly $h'_{ij}$. The primitive decomposition on those $M-1$ sites gives

$$
\boxed{
h'_{ij}=R_jG+\frac{L-z_j}{p+1}f_jG
=G+\frac{L}{p+1}f_jG-\frac{p+2}{p+1}z_jf_jG.
}
\tag{2}
$$

To check the coefficient, $F_{\widehat j}R_jG=-f_jG$ and $f_jG$ is primitive of degree $p-2$. On that primitive space, $F_{\widehat j}L_{\widehat j}=p+1$. The identification with the actual smaller projected power follows by projecting the reproducing vector onto the primitive subspace independent of $z_j$.

## Summing every pair

The accepted pair formula is

$$
\mathcal E_i k
=\star\sum_{j\ne i}(z_i-z_j)h'_{ij}R_ju.
\tag{3}
$$

Define

$$
\mathcal C(G,u)=\sum_{j\ne i}z_j(f_jG)(f_ju).
$$

The Boolean product rule, with $FG=0$, is

$$
F(Gu)=GFu-2\mathcal C(G,u).
\tag{4}
$$

Insert (2) into the two sums in (3). Euler degree gives $\sum_jz_jf_ju=pu$ and $\sum_jz_jf_jG=(p-1)G$, while $\sum_jf_jG=0$. Consequently,

$$
\sum_{j\ne i}h'_{ij}R_ju
=\frac{p(p-1)Gu-L\mathcal C(G,u)}{p+1},
$$

$$
\sum_{j\ne i}z_jh'_{ij}R_ju
=\frac{2p}{p+1}LGu.
$$

Thus all pair terms combine to the exact identity

$$
\boxed{
\mathcal E_i k
=\frac1{p+1}\star\left(
z_i\left[p(p-1)Gu-\frac L2\bigl(GFu-F(Gu)\bigr)\right]
-2pLGu\right).
}
\tag{5}
$$

Formula (5) uses the full source $E_i$ and every pair in (3). In particular, the defect matrix for this fixed $i$ is independent of $a_i$.

## Two equivalent product conditions

The terms in (5) containing and not containing $z_i$ are independent. Therefore $\mathcal E_i k=0$ first requires $LGu=0$. The vector $Gu$ has degree $2p-1$ in $M=3p-2$ sites, so $[F,L]$ acts on it by $-p$. Under $LGu=0$ this gives $LF(Gu)=pGu$. Substitution in (5) proves

$$
\boxed{
\mathcal E_i k=0
\quad\Longleftrightarrow\quad
LGu=0,\qquad LGFu=p(2p-1)Gu.
}
\tag{6}
$$

This is a full equivalent closure test for the one-site restriction of an actual kernel section. It does not require individual pair summands to vanish.

## The actual affine coefficient

Set $t=a_i$. On squarefree coefficient polynomials in the remaining parameters define the Boolean raising operator

$$
\mathscr L_a=\sum_{j\ne i}a_j-\sum_{j\ne i}a_j^2\partial_{a_j},
\qquad J_0=\mathscr L_aG,\qquad J(t)=J_0-ptG.
$$

The exact one-site branching of the reproducing vector is

$$
\boxed{
h=H+\frac{L-pz_i}{p+1}J(t).
}
\tag{7}
$$

Here $J(t)$ remains primitive in the Boolean variables. To derive (7), decompose $P_p(T_N)$ orthogonally into $P_p(T')$ and the vectors $(L-pz_i)v$ with $v\in P_{p-1}(T')$. Their squared norm is $p(p+1)\lVert v\rVert^2$: the two disjoint terms have squared norms $p\lVert v\rVert^2$ and $p^2\lVert v\rVert^2$. Apply the actual degree-$p$ reproducing formula to these two summands. The factor $p!/[p(p+1)]$ becomes $1/(p+1)$ times the degree-$(p-1)$ reproducing vector $G$.

Put

$$
g(t)=h|_{z_i=0}=g_0-\frac p{p+1}tLG,
\qquad
g_0=H+\frac L{p+1}J_0.
$$

Since $F H=FJ_0=FG=0$ and $FLJ=pJ$,

$$
Fg(t)=\frac p{p+1}J_0-\frac{p^2}{p+1}tG,
\qquad h=g(t)-z_iFg(t).
\tag{8}
$$

Multiplication with (1) now retains both one-site coefficients:

$$
\boxed{
hk=0
\quad\Longleftrightarrow\quad
g(t)u=0,\qquad g(t)Fu+(Fg(t))u=0,
\quad u\in E_i.
}
\tag{9}
$$

Equations (9) are equivalent to the original product for this site; they are not a relaxation of the four correlated pair equations. Their pair restrictions recover those equations.

## The complete polynomial pencil chain

Define two maps on the fixed source $E_i$ by

$$
A_0u=\left(g_0u,\ g_0Fu+\frac p{p+1}J_0u\right),
\qquad
A_1u=\left(LGu,\ LGFu+pGu\right).
$$

Then the full actual kernel condition is the affine pencil

$$
\boxed{
\left(A_0-\frac p{p+1}tA_1\right)u(t)=0.
}
\tag{10}
$$

The maps and their shared coefficient $G$ are fixed by (7); they are not independent generic matrices. Over the rational field of the other parameters, write a polynomial kernel section as $u(t)=\sum_{r=0}^m t^ru_r$, with $u_r\in E_i$. Equation (10) is precisely the full chain

$$
\boxed{
A_0u_0=0,\qquad
A_0u_r=\frac p{p+1}A_1u_{r-1}\ (1\le r\le m),
\qquad A_1u_m=0.
}
\tag{11}
$$

In particular, the leading coefficient obeys

$$
LGu_m=0,\qquad LGFu_m=-pGu_m.
\tag{12}
$$

Comparing (12) with the required closure relation (6) isolates a specific missing product. Because the defect is independent of $t$, its highest coefficient is

$$
\boxed{
[t^m]\mathcal E_i k(t)
=\frac{p^2}{p+1}\star(z_iGu_m).
}
\tag{13}
$$

Thus full closure would force $Gu_m=0$. The leading pencil condition alone supplies the different coefficient $-p$ in (12), so it does not establish that requirement. No claim is made that a nonzero $Gu_m$ extends through the full chain (11).

More generally, put $X=LGu$ and $Y=LGFu+pGu$, the two entries of $A_1u$. Without assuming either entry vanishes, (5) becomes

$$
\boxed{
\mathcal E_i k
=\frac1{p+1}\star\left(
-2pX+z_i\left[p^2Gu-\frac12Y+\frac12FX\right]\right).
}
\tag{14}
$$

Equation (14) is an exact reduction of the global defect modulo the two leading-pencil rows. The remainder is the multiplication $u\mapsto Gu$, with coefficient $p^2/(p+1)$. A homotopy proving closure must handle this remainder through the complete correlated chain or through the simultaneous conditions from the other sites.

## Exact elimination using the accepted lower-degree inverse

The accepted zero-cluster theorem gives a generic isomorphism

$$
m_{g(t)}:T'_{p-1}\longrightarrow T'_{2p-1}.
\tag{15}
$$

The precise source is [projected-power-collision-reduction.md, Section 4, Theorem 4, equation (F6), pinned at `3849a09`](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-collision-reduction.md), with zero-cluster size $a=1$. Translate all original weights by $-a_i$; the final site has weight zero and the theorem's old-site coefficient is exactly $g(t)$. This is a dominant affine reparametrization. This accepted invertibility input is used without an additional review.

On this generic open set define the actual rational operator

$$
\mathcal A_g:T'_p\longrightarrow T'_{p-1},
\qquad \mathcal A_g u=m_g^{-1}\bigl((Fg)u\bigr).
$$

The second row in (9) is then exactly $Fu=-\mathcal A_g u$. Hence (9) and the closure test (6) become, respectively,

$$
gu=0,\qquad Fu=-\mathcal A_g u,\qquad u\in\ker F^2,
\tag{16}
$$

and

$$
\boxed{
LGu=0,\qquad -LG\mathcal A_g u=p(2p-1)Gu.
}
\tag{17}
$$

This elimination retains the actual source equation; it does not replace $Fu$ by an independently chosen primitive vector. In particular, (16) also requires $F\mathcal A_g u=0$.

The derivative of this inverse operator retains the same pencil obstruction. Put $\alpha=p/(p+1)$ and

$$
\Lambda_g=m_g^{-1}m_G:T'_p\to T'_{p-1},
\qquad
\mathcal B_g=m_g^{-1}m_{LG}:T'_{p-1}\to T'_{p-1}.
$$

Using $\partial_tg=-\alpha LG$ and $\partial_tFg=-\alpha pG$ gives the exact rational identity

$$
\partial_t\mathcal A_g
=-\alpha p\Lambda_g+\alpha\mathcal B_g\mathcal A_g.
$$

For an actual source satisfying (16), this specializes to

$$
(\partial_t\mathcal A_g)u
=-\alpha m_g^{-1}\bigl(LGFu+pGu\bigr).
\tag{18}
$$

Thus invertibility of the lower-degree multiplier supplies an exact elimination and derivative formula, but does not itself remove the second leading-pencil row or the product remainder in (14).

## Remaining simultaneous condition

For each $i$, an actual global section has the one-site restriction $u_i=k|_{z_i=0}$. These restrictions are not independent: for $i\ne j$, $R_ju_i=R_iu_j$, and each reconstructed primitive vector $u_i-z_iF_i u_i$ is the same $k$. The exact global closure question is whether the actual equations (9) for these common restrictions force (6) for every $i$.

The pair sum has therefore been evaluated completely, and the remaining obstruction is an explicit one-site product rather than an unevaluated collection of pair terms. No identity eliminating that product from the full pencil chain or from simultaneous site compatibility has been proved. The original determinant scalar and universal RC remain unresolved.

All statements above hold in symbolic $p$ and use no finite physical matrix, numerical rank, or parameter enumeration. The result record and repository commit are untouched.
