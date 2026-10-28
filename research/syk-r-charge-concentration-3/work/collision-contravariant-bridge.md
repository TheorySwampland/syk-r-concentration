# The actual collision matrix and the master-function residue form

Date: 2026-10-28. Status: the resonant-edge obstruction and the exact factorization below are proved. The remaining actual row determinant is not evaluated. Independent review pending.

This note tests only the arrangement contravariant/Hessian route. The Specht ideal and rational Cherednik route is being pursued separately. The older [eventual-kernel transport note](actual-kernel-gaudin-closure.md) remains unchanged.

## The actual master arrangement is resonant

Let $p\ge2$, $N=3p-1$, and use the actual distinct site parameters $a_1,\ldots,a_N$. The logarithm of the $\mathfrak{sl}_2$ Bethe master function, with site-only factors omitted, is

$$
\varphi(t;a)
=2\sum_{1\le\alpha<\beta\le p}\log(t_\alpha-t_\beta)
-\sum_{\alpha=1}^p\sum_{i=1}^N\log(t_\alpha-a_i).
\tag{1}
$$

Its critical equations are the saved actual Bethe equations. The underlying discriminantal arrangement in $\mathbb C^p$ has weights

$$
\begin{array}{c|c}
\text{Hyperplane}&\text{Weight}\\ \hline
t_\alpha=a_i&-1\\
t_\alpha=t_\beta&2.
\end{array}
\tag{2}
$$

These are the fundamental-module specialization of Mukhin–Varchenko's master function in [section 2.2, equation (2)](https://arxiv.org/pdf/math/0402349).

For any site i and any two root indices $\alpha\ne\beta$, consider the edge

$$
E_{i;\alpha\beta}=\{t_\alpha=t_\beta=a_i\}.
\tag{3}
$$

The only arrangement hyperplanes containing this edge identically are $t_\alpha=a_i$, $t_\beta=a_i$, and $t_\alpha=t_\beta$. The transverse rank-two arrangement consists of the three lines $x=0$, $y=0$, and $x-y=0$. It is irreducible: a product of two nonempty rank-one arrangements would have only two distinct hyperplanes. Therefore (3) is a dense edge. Its weight is

$$
\boxed{-1-1+2=0.}
\tag{4}
$$

Varchenko's unbalanced condition requires every dense edge in the projective compactification to have nonzero total weight. His canonical-isomorphism theorem under that hypothesis identifies the arrangement residue and contravariant forms. Equation (4) violates the hypothesis for every $p\ge2$, already at a finite edge; no condition at infinity can repair it. See [section 2.11 and Theorem 2.12](https://armj.math.stonybrook.edu/html-articles/Files-2015-2024/15-20/).

Thus that general unbalanced-weight theorem cannot directly establish the desired determinant. This does not contradict the finite-dimensional Gaudin Bethe-basis theorem, which applies after passing to the actual tensor product of fundamental modules. Nor does it exclude a different theorem for a suitably identified resonant quotient.

## The exact finite Bethe factorization

Use the source, coefficient pairing, and adjoint from [the Gaudin mechanism](gaudin-mechanism.md):

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\quad
h=\pi_p(W_a^p),\quad
A_h(\beta)=\pi_p\star(h\beta),\quad
\beta\in(T_N)_{p-1}.
\tag{5}
$$

Both $(T_N)_{p-1}$ and $P_p$ have dimension $d=\binom{N}{p-1}$. Work on the generic open with a regular Bethe basis $v_1,\ldots,v_d$ and simple joint spectrum, as justified in the linked note. Choose one unordered root configuration $t^{(\nu)}$ for each eigenline, and retain the actual normalization

$$
v_\nu=\prod_{\alpha=1}^p
\left(\sum_{i=1}^N\frac{z_i}{t^{(\nu)}_\alpha-a_i}\right).
\tag{6}
$$

The vectors are pairwise orthogonal. In this normalization, the norm–Hessian theorem gives

$$
H_\nu:=\langle v_\nu,v_\nu\rangle
=\det\left(\frac{\partial^2\varphi}
{\partial t_\alpha\partial t_\beta}\right)_{t=t^{(\nu)}}\ne0.
\tag{7}
$$

The coefficient pairing is the tensor Shapovalov form with highest-vector norm one, so no further change of bilinear form is involved. The normalization and generic basis assertion are supplied by Mukhin–Varchenko, [equation (1), Theorem 6.1, and section 7](https://arxiv.org/pdf/math/0402349).

Let $\mathcal B_a$ be the algebra of functions on these d unordered critical configurations. Define

$$
\operatorname{Res}_a(g)=\sum_{\nu=1}^d\frac{g(t^{(\nu)})}{H_\nu},
\qquad
\mathcal E_a(g)=\sum_{\nu=1}^d
\frac{g(t^{(\nu)})}{H_\nu}v_\nu.
\tag{8}
$$

Equivalently, $\operatorname{Res}_a$ is $1/p!$ times the sum of the local Grothendieck residues on all labelled configurations belonging to these orbits. This convention removes the root-permutation multiplicity. By (7), $\mathcal E_a$ is an isomorphism and

$$
\langle\mathcal E_a(g),\mathcal E_a(k)\rangle
=\operatorname{Res}_a(gk).
\tag{9}
$$

This finite formula is proved directly from the Bethe basis. It does not invoke the inapplicable unbalanced hypothesis for the full flag space.

Put $C_p=(p-1)!(2p)!$ and define the actual row-function map

$$
\mathcal R_a:(T_N)_{p-1}\longrightarrow\mathcal B_a,
\qquad
\mathcal R_a(\beta)(t)
=\frac{[z_{[N]}]\,h(a)v(t)\beta}{C_p}.
\tag{10}
$$

The constant-overlap identity in the linked Gaudin note yields

$$
\mathcal R_a(L^{p-1})=1,
\qquad
h=(-1)^p(2p)!\,\mathcal E_a(1).
\tag{11}
$$

Expanding $A_h\beta$ in the orthogonal basis (6) gives the exact factorization

$$
\boxed{A_h=C_p\,\mathcal E_a\circ\mathcal R_a.}
\tag{12}
$$

Indeed $\langle A_h\beta,v_\nu\rangle=[z_{[N]}]h\beta v_\nu=C_p\mathcal R_a(\beta)(t^{(\nu)})$, so (12) follows from (7). All factors use the same site vector a and the actual projected-power coefficient h.

The existing complete row identity makes (10) concrete. For $|J|=r\le p-1$, let $f_J=\prod_{j\in J}f_j$ and $c_p=(-1)^p(2p)!$. Then

$$
\mathcal R_a(L^{p-1-r}z_J)(t)
=\frac{(p-1-r)!}{r!(p-1)!}
\frac{\langle\pi_p f_JL^rh,v(t)\rangle}{c_p}.
\tag{13}
$$

In particular, the function 1 in (11) is an actual row. Equations (10) and (13) do not replace the remaining rows by arbitrary elements of the Bethe algebra.

## What the Hessian theorem leaves to prove

Let $\beta_1,\ldots,\beta_d$ be the squarefree monomial basis of $(T_N)_{p-1}$ and set

$$
R_{\nu j}=\mathcal R_a(\beta_j)(t^{(\nu)}),
\qquad D_H=\operatorname{diag}(H_1,\ldots,H_d).
$$

The actual pullback of the source contravariant form is

$$
\boxed{
Q_{ij}:=\langle A_h\beta_i,A_h\beta_j\rangle
=C_p^2\operatorname{Res}_a
\bigl(\mathcal R_a(\beta_i)\mathcal R_a(\beta_j)\bigr),
\quad Q=C_p^2R^{\mathsf T}D_H^{-1}R.}
\tag{14}
$$

Consequently

$$
\boxed{\det Q
=C_p^{2d}\frac{(\det R)^2}{\prod_\nu H_\nu}.}
\tag{15}
$$

For any fixed primitive source basis with Gram matrix S, one also has $Q=A_h^{\mathsf T}SA_h$, so $\det Q=(\det S)(\det A_h)^2$. Thus (15) is an exact determinant reduction, and its unresolved factor is precisely

$$
\boxed{\det R\ne0,\quad\text{equivalently}\quad
\mathcal R_a((T_N)_{p-1})=\mathcal B_a.}
\tag{16}
$$

The norm–Hessian theorem proves that the denominator in (15) is nonzero. It does not prove (16). Likewise, a theorem asserting nondegeneracy of the residue form on the whole critical algebra does not prove that its pullback under the actual map (10) is nondegenerate. Establishing an invertible identification of the functions (13) with a known marked flag basis would prove (16), but that identification has not been obtained.

This is the precise limit of the arrangement/Hessian bridge found here. The actual row-span problem remains the one recorded in [the Bethe span bridge](bethe-span-bridge.md) and [the complete row generator](bethe-row-generating.md). No new multiplication rank, determinant nonvanishing, or RC conclusion follows from (12)–(15). No finite model instance or numerical rank calculation was used.
