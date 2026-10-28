# Actual adjoint rows in the Bethe coordinate algebra

Date: 2026-10-28. Status: the identities below have complete general derivations; independent review is pending. They refine the bridge from the [Gaudin cyclic vector](gaudin-mechanism.md) to the actual projected-power multiplication map. Full rank of that map is not proved.

The first nonconstant actual adjoint rows are explicit quadratic functions of the Gaudin eigenvalues. Their weighted sum gives the first symmetric function of the Bethe roots. This identifies actual elements of the row space, rather than replacing it by the whole Gaudin algebra.

## Setup

Let $p\ge2$, $N=3p-1$, and

$$
T=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\quad
L=\sum_i z_i,\quad f=\sum_i f_i,\quad
P_p=\ker(f:T_p\to T_{p-1}).
$$

Here $f_i$ is squarefree deletion, not a derivation of Boolean multiplication. Use the coefficient bilinear pairing in the monomial basis, write $\pi_p$ for its orthogonal primitive projection, and put

$$
W=\sum_i a_i z_i,\qquad h=\pi_p(W^p),\qquad
A_h(\beta)=\pi_p\star(h\beta),\quad \beta\in T_{p-1}.
$$

The map $A_h$ is the transpose of $\star M_h:P_p\to T_{p-1}$. Let $N_i=z_if_i$ be the number operator and let $H_i=\sum_{j\ne i}\sigma_{ij}/(a_i-a_j)$ be the permutation-normalized Gaudin Hamiltonian.

For a regular solution $t_1,\ldots,t_p$ of

$$
\sum_{i=1}^N\frac1{t_\alpha-a_i}
-2\sum_{\gamma\ne\alpha}\frac1{t_\alpha-t_\gamma}=0,
\tag{1}
$$

write

$$
v(t)=\prod_{\alpha=1}^p B(t_\alpha),\qquad
B(t)=\sum_i\frac{z_i}{t-a_i},\qquad
U_i=\sum_\alpha\frac1{t_\alpha-a_i},\quad
T_1=\sum_\alpha t_\alpha,\quad S=\sum_i a_i.
$$

The parent derivation proves $v(t)\in P_p$ and

$$
c:=\langle h,v(t)\rangle=(-1)^p(2p)!.
\tag{2}
$$

The constant $c$ is independent of the regular Bethe solution.

## Compressed number operator

On the whole degree-$p$ space one has the operator identity

$$
\sum_{j\ne i}\sigma_{ij}
=(N-p-1)I+Lf_i+z_if-(N-2p+2)N_i.
\tag{3}
$$

For a monomial containing $i$, the two middle operators each contribute that monomial and $Lf_i$ also supplies every swap of $i$ with an absent site. For a monomial not containing $i$, $z_if$ supplies the swaps and $Lf_i=0$. These two cases prove (3).

Projecting (3) to $P_p$ gives

$$
\boxed{\pi_pN_i\big|_{P_p}
=\frac{(2p-2)I-\sum_{j\ne i}\sigma_{ij}}{p+1}.}
\tag{4}
$$

Consequently

$$
\boxed{\Theta:=\pi_p\sum_i a_iN_i\big|_{P_p}
=\frac{(2p-2)S I-\sum_i a_i^2H_i}{p+1}.}
\tag{5}
$$

The identity $\sum_i a_i^2H_i=\sum_{i<j}(a_i+a_j)\sigma_{ij}$ proves (5). In particular $\Theta$ belongs to the actual commuting Gaudin algebra.

For the convention in (1), the eigenvalue of $H_i$ on $v(t)$ is $c_i+U_i$, where $c_i=\sum_{j\ne i}(a_i-a_j)^{-1}$. Pair cancellation in (1) gives

$$
\sum_iU_i=0,\qquad
\sum_i a_iU_i=-2p^2,\qquad
\sum_i a_i^2U_i=-(p+1)T_1-pS.
\tag{6}
$$

Also $\sum_i a_i^2c_i=(N-1)S$. Hence (5) yields the exact spectral identification

$$
\boxed{\Theta v(t)=T_1v(t).}
\tag{7}
$$

No simplicity assertion for $\Theta$ alone is used.

## An actual first row formula

For every regular Bethe solution,

$$
\boxed{
\frac{\langle\pi_pN_i h,v(t)\rangle}{c}
=\frac{2p^2-
\bigl(2p(p-1)a_i+(p+1)T_1-pS\bigr)U_i}
{2p(p+1)(2p-1)}.}
\tag{8}
$$

Here is a lowering derivation retaining the primitive projection. For $0\le r\le p$, let $\mathcal S_r$ be the sum of all products $\prod_{\alpha\in I}B(t_\alpha)$ over $r$-subsets of the roots. The calculation proving (2) gives

$$
f_a\mathcal S_r
=-(p-r+1)(N-p-r+2)\mathcal S_{r-1},
\qquad f_a=\sum_i a_if_i.
\tag{9}
$$

In particular, set

$$
A=(-1)^{p-1}(p-1)!\frac{(2p-1)!}{p!},\qquad
B=(-1)^{p-2}(p-2)!\frac{(2p-2)!}{p!}.
$$

Then $f_a^{p-1}v=A\mathcal S_1$, $f_a^{p-2}v=B\mathcal S_2$, and $A=-(p-1)(2p-1)B$. The adjointness of $f_a$ and multiplication by $W$ gives

$$
\langle W^p,N_iv\rangle=p a_i A U_i.
\tag{10}
$$

Since $fN_iv=f_iv$ and $f^2N_iv=0$, its primitive part is

$$
\pi_pN_iv=N_iv-\frac1{p+1}Lf_iv.
\tag{11}
$$

Put $f_{a^2}=\sum_i a_i^2f_i$. The commutators

$$
[f_a,L]=\sum_i a_i(1-2N_i),\qquad
\left[f_a,\sum_i a_i(1-2N_i)\right]=-2f_{a^2}
$$

give

$$
\langle W^p,Lf_iv\rangle
=pSAU_i-p(p-1)B f_{a^2}f_i\mathcal S_2.
\tag{12}
$$

The last scalar can be evaluated without a matrix. Define

$$
Q_\alpha=\sum_j\frac{a_j^2}{t_\alpha-a_j}.
$$

Using (1),

$$
\sum_\alpha Q_\alpha=-(p+1)T_1-pS,
$$

and pairing the terms indexed by $\alpha,\gamma$ gives

$$
\sum_\alpha\frac{Q_\alpha}{t_\alpha-a_i}
=-2p^2-((3p-1)a_i+S)U_i
-a_i^2\left(U_i^2-\sum_\alpha\frac1{(t_\alpha-a_i)^2}\right).
$$

Expanding the two deletions on $\mathcal S_2$ therefore yields

$$
f_{a^2}f_i\mathcal S_2
=2p^2+\bigl((3p-1)a_i-(p+1)T_1-(p-1)S\bigr)U_i.
\tag{13}
$$

Substitute (13) into (12), use $pA=-c/(2p)$, and then apply (10)--(11). The result is exactly (8). This proof is symbolic in $p$ and uses no finite-instance rank calculation.

## Placement in the actual adjoint image

The Boolean Lefschetz complement identity is

$$
\star h=\frac{(-1)^p}{(p-1)!}L^{p-1}h.
$$

For any $r$-subset $J$, $0\le r\le p-1$, it gives

$$
\boxed{
A_h(L^{p-1-r}z_J)
=(-1)^p\frac{(p-1-r)!}{r!}\,
\pi_p f_J L^r h.}
\tag{14}
$$

Indeed $\star$ changes multiplication into deletion, and
$f^{p-1-r}L^{p-1}h=(p-1)!(p-1-r)!L^rh/r!$.

The cases $r=0,1$ are

$$
A_h(L^{p-1})=(-1)^p(p-1)!h,
$$

$$
\boxed{
A_h(L^{p-2}z_i)=(-1)^p(p-2)!\pi_p(1-2N_i)h.}
\tag{15}
$$

Thus (8) describes actual row functions of the square multiplication map. In particular,

$$
\boxed{
A_h(L^{p-2}W)=(-1)^p(p-2)!(S I-2\Theta)h.}
\tag{16}
$$

The actual row space contains the constant Bethe function and the root sum $T_1$. It also contains all the quadratic functions in (8). Formula (6) can replace $T_1$ by a linear combination of $U_i$, so these are explicitly polynomials in the commuting Gaudin eigenvalues.

On the generic simple regular Bethe locus used in [gaudin-mechanism.md](gaudin-mechanism.md), (8) is equivalently the operator-on-vector identity

$$
\pi_pN_i h=
\frac{2p^2 I-
\bigl(2p(p-1)a_i I+(p+1)\Theta-pS I\bigr)(H_i-c_iI)}
{2p(p+1)(2p-1)}h.
\tag{17}
$$

This is not an identity of endomorphisms with $h$ removed. The displayed commuting polynomial has been identified only on the specified cyclic vector.

There is also a direct rational interpolation form. For $Q(t)=\prod_\alpha(t-t_\alpha)$, one has $U_i=-Q'(a_i)/Q(a_i)$, and hence (8) becomes

$$
\frac{\langle\pi_pN_i h,v(t)\rangle}{c}
=\frac{2p^2Q(a_i)+
\bigl(2p(p-1)a_i+(p+1)T_1-pS\bigr)Q'(a_i)}
{2p(p+1)(2p-1)Q(a_i)}.
$$

Regularity supplies $Q(a_i)\ne0$. This identifies the first rows as specified evaluations of one rational function of the Bethe polynomial. It does not imply that dividing by other functions preserves the actual row space.

## Second row operator

For $p\ge3$ and $i\ne j$, equation (14) also gives

$$
A_h(L^{p-3}z_iz_j)=(-1)^p(p-3)!\,\mathcal D_{ij}h,
$$

where

$$
\mathcal D_{ij}
=\pi_p\bigl[(1-2N_i)(1-2N_j)-z_if_j-z_jf_i\bigr]\big|_{P_p}.
$$

Indeed, commuting $f_if_j$ through $L^2$ and discarding left multiples of $L$ under $\pi_p$ gives twice the displayed operator.

Put $X_i=\pi_pN_i|_{P_p}$. These compressed number operators need not commute. The exact second-row expression is

$$
\boxed{
\mathcal D_{ij}
=\frac{(2p+1)I-3(p+1)(X_i+X_j)
+3(p+1)(X_iX_j+X_jX_i)-(p-1)\sigma_{ij}}{p+2}.}
\tag{18}
$$

For a derivation, (11) gives

$$
X_iX_j=\pi_pN_iN_j\big|_{P_p}
-\frac1{p+1}\pi_pz_if_j\big|_{P_p}.
$$

The elementary permutation formula

$$
\sigma_{ij}=I-N_i-N_j+2N_iN_j+z_if_j+z_jf_i
$$

then expresses both $\pi_pN_iN_j$ and $\pi_p(z_if_j+z_jf_i)$ in terms of $X_i,X_j$, their anticommutator, and $\sigma_{ij}$. Substitution yields (18).

Thus the second rows include the Gaudin transposition terms together with a specific anticommutator correction. The correction cannot be discarded using the fact that (17) holds on $h$: that formula does not authorize replacing $X_iX_jh$ by the product of the two commuting polynomials from (17).

## Remaining closure problem

Let $\mathcal W_h=\operatorname{im}A_h$. It contains $h$. Because the Gaudin Hamiltonians are symmetric in the coefficient pairing, $\mathcal W_h$ is Gaudin-invariant exactly when its orthogonal complement $\ker M_h$ is Gaudin-invariant. The cyclic-vector theorem would then force $\mathcal W_h=P_p$.

The exact closure equation retains the product correction

$$
H_iA_h\beta-A_hH_i\beta
=-2p\,A_{\partial_{a_i}h}\beta
+\pi_p\star\sum_{j\ne i}
\frac{(\sigma_{ij}h-h)(\sigma_{ij}\beta-\beta)}{a_i-a_j}.
\tag{19}
$$

The scalar connection term cancels because $H_ih=c_ih-2p\partial_{a_i}h$. Neither term on the right of (19) is known to lie in $\mathcal W_h$ separately or in their displayed combination. Constant rank of a family does not put derivatives of all its image vectors back in the same fiber.

Equations (8), (16), and (17) supply the first actual Bethe-coordinate rows, while (18) exhibits the next operator correction. They do not prove that products of these functions remain in the row space, nor that this space contains all functions on the finite Bethe set. A continuation should calculate the higher rows in (14) with that multiplicative closure question in view. The full projected-power determinant and RC remain unresolved.
