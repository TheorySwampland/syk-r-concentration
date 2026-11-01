# The adjoint auxiliary endpoint is injective

Date: 2026-11-01. Status: the uniform actual-net theorem below has a complete derivation and awaits independent review. The bottom adjoint auxiliary three-space has no raw second-compound kernel on the entire critical exterior body. The proof uses two actual coefficient rows and an elementary quantitative Lefschetz bound. No body-label case, coefficient-shadow assumption, or finite physical-parameter computation is needed.

The [entry](../ENTRY.md) was read in full. The [exact auxiliary response theorem](spin-chain-response.md) identifies the endpoint treated here. This is a new body argument, not an independent review of that response calculation. It does not by itself exclude the remaining top-index-one auxiliary family or settle RC.

## Actual source and normalization

Let $n=2h\ge4$, let $U=\operatorname{Sym}^n\mathbb C^2$, and use the actual alternating net

$$
\Omega_*=xF-yH-zE.
\tag{1}
$$

For the physical body put $r=h+1$, let $E_{2r}$ have symplectic basis $e_i,f_i$, and set $Z=E_{2r}\otimes\mathbb C^2$. In a flavor basis $u,v$, the actual two-forms are

$$
\begin{aligned}
x&=\sum_{i=1}^r(e_i\otimes u)\wedge(f_i\otimes u),\\
z&=\sum_{i=1}^r(e_i\otimes v)\wedge(f_i\otimes v),\\
y&=\frac12\sum_{i=1}^r\bigl(
(e_i\otimes u)\wedge(f_i\otimes v)
+(e_i\otimes v)\wedge(f_i\otimes u)\bigr).
\end{aligned}
\tag{2}
$$

Thus $Ey=x$, $Ez=2y$, and the critical source and target are

$$
\mathcal B=\Lambda^{2r-2}Z,
\qquad \mathcal B^{[2]}=\Lambda^{2r+2}Z.
\tag{3}
$$

Every scalar and positive-label body module and all its full multiplicities are retained inside (3).

On the auxiliary affine chart put

$$
\delta=t_2-t_1,\qquad\tau=t_1+t_2,\qquad p=t_1t_2,
\qquad k=n-1.
$$

The bottom auxiliary three-space is the complete irreducible $V_2\subset\Lambda^2U$, with basis

$$
A=\tfrac12p\delta^k,
\qquad B=-\tfrac12\tau\delta^k,
\qquad C=\delta^k.
\tag{4}
$$

Its raising operator $\mathsf E=E_1+E_2$ satisfies $\mathsf EA=-B$, $\mathsf EB=-C$, $\mathsf EC=0$. This is the constrained endpoint $a=-1/8$ of the full three-step auxiliary family; no free highest correction exists here.

## A quantitative body isomorphism

Equip the displayed basis of $Z$ with the standard Hermitian inner product and its exterior powers with the induced inner product. Let multiplication by a form denote its wedge operator.

**Lemma.** For every complex scalar $\lambda$ with $|\lambda|>(r+1)^2$, the actual map

$$
\mathcal L_\lambda=2xz+\lambda y^2:
\Lambda^{2r-2}Z\longrightarrow\Lambda^{2r+2}Z
\tag{5}
$$

is an isomorphism. More precisely,

$$
\boxed{
\|\mathcal L_\lambda\alpha\|
\ge\frac{|\lambda|-(r+1)^2}{2}\,\|\alpha\|
\qquad(\alpha\in\Lambda^{2r-2}Z).}
\tag{6}
$$

To prove this, first recall the normalized exterior Lefschetz ladder for a form consisting of $m$ orthonormal symplectic pairs. On a primitive string of length $\ell\le m$, its wedge operator has coefficients

$$
\sqrt{(j+1)(\ell-j)},\qquad0\le j<\ell.
$$

This follows from the creation-annihilation commutator and the orthogonal decomposition into finite-dimensional unitary $\mathfrak{sl}_2$ strings. The coefficient is at most $(\ell+1)/2\le(m+1)/2$.

The forms $x$ and $z$ each consist of $r$ such pairs, on separate flavors. Therefore

$$
\|x\|_{\mathrm{op}},\ \|z\|_{\mathrm{op}}
\le\frac{r+1}{2},
\qquad
\|xz\|_{\mathrm{op}}\le\frac{(r+1)^2}{4}.
\tag{7}
$$

On the other hand, $2y$ consists of $2r$ disjoint orthonormal symplectic pairs, after reordering the displayed basis. On a primitive string meeting degree $2r-2$, write its position as $j$. Its length is then $2j+2$. The coefficient of multiplication by $(2y)^2$ from degree $2r-2$ to degree $2r+2$ is

$$
\sqrt{(j+1)(j+2)(j+2)(j+1)}
=(j+1)(j+2)\ge2.
$$

All primitive strings are orthogonal. Since $y^2=(2y)^2/4$, this proves

$$
\|y^2\alpha\|\ge\tfrac12\|\alpha\|.
\tag{8}
$$

The reverse triangle inequality, (7), and (8) give (6). Source and target in (5) have equal dimensions by exterior duality, so injection is an isomorphism.

In the physical range, put

$$
\nu=n(n+2)=4h(h+1),\qquad r=h+1.
$$

Then

$$
\nu-(r+1)^2=3h^2-4>0
\qquad(h\ge2),
\tag{9}
$$

so $\mathcal L_\nu$ is an isomorphism on the entire critical exterior body. The lemma also applies more generally whenever $n(n+2)>(r+1)^2$; the physical specialization is all that is required below.

## Two actual rows at the adjoint endpoint

The net (1) and the auxiliary three-space (4) are invariant under the diagonal $\operatorname{SL}_2$. A nonzero restricted raw kernel would therefore contain a highest tensor. Write it without assuming independent body coefficients as

$$
a=A\otimes\gamma+B\otimes\beta+C\otimes\theta.
\tag{10}
$$

The highest-tensor equation is exactly

$$
E\gamma=0,\qquad E\beta=\gamma,
\qquad E\theta=\beta.
\tag{11}
$$

The actual second compound has coefficient list

$$
x^2FF-xyFH-xzFE+y^2HH+yzHE+z^2EE.
\tag{12}
$$

Put $\kappa=(n-1)(n-2)\ne0$. The lowest auxiliary polynomial-degree row is solely $EEC\otimes z^2\theta$, with $EEC=-\kappa\delta^{k-2}$. Hence

$$
z^2\theta=0.
\tag{13}
$$

Raising (13) twice and three times gives the literal body identities

$$
4xz\theta+8y^2\theta+8yz\beta+z^2\gamma=0,
\tag{14}
$$

$$
2xy\theta+xz\beta+2y^2\beta+yz\gamma=0.
\tag{15}
$$

Now take auxiliary polynomial degree $k$. Its four actual contributions are

$$
EEA\otimes z^2\gamma
+HEB\otimes yz\beta
-FEC\otimes xz\theta
+HHC\otimes y^2\theta.
\tag{16}
$$

The complete auxiliary coefficients in the basis $\delta^k,p\delta^{k-2}$ are

$$
\begin{aligned}
EEA&=\tfrac n2\delta^k-\tfrac\kappa2p\delta^{k-2},\\
HEB&=-(n+\kappa)\delta^k-4\kappa p\delta^{k-2},\\
FEC&=-2(n-1)\delta^k+2\kappa p\delta^{k-2},\\
HHC&=-n(n-2)\delta^k-4\kappa p\delta^{k-2}.
\end{aligned}
\tag{17}
$$

The $p\delta^{k-2}$ coefficient of (16) is $-\kappa/2$ times (14), so it already vanishes. Substitute (14) into the $\delta^k$ coefficient. The remaining exact equation is

$$
\boxed{
R_0:=2xz\theta+\nu y^2\theta+(\nu+2)yz\beta=0.}
\tag{18}
$$

Apply $E$ to (18), then subtract $(\nu+2)$ times (15). All terms involving $\theta$ and $\gamma$ cancel, leaving

$$
\boxed{2xz\beta+\nu y^2\beta=0.}
\tag{19}
$$

This cancellation retains the same body representatives and the same actual auxiliary matrices. It is not an Euler-index or dimension substitution.

## Uniform exclusion

By (9), the actual operator $\mathcal L_\nu$ in (5) is injective. Equation (19) therefore gives $\beta=0$. Equation (11) gives $\gamma=E\beta=0$. The remaining equation (18) becomes $\mathcal L_\nu\theta=0$, so $\theta=0$ as well.

Thus the putative highest tensor (10) is zero. Since every nonzero invariant kernel contains a highest vector, the entire restricted raw kernel vanishes.

**Theorem.** For every $h\ge2$, $n=2h$, $r=h+1$, and the actual net (1),

$$
\boxed{
\Lambda^2\Omega_*:
V_2\otimes\Lambda^{2r-2}(E_{2r}\otimes\mathbb C^2)
\hookrightarrow
\Lambda^2U^*\otimes\Lambda^{2r+2}(E_{2r}\otimes\mathbb C^2),}
\tag{20}
$$

where $V_2\subset\Lambda^2U$ is the full bottom adjoint auxiliary summand. Every scalar and positive body label, every depth, and every complete multiplicity are included. No coefficient-rank or shadow hypothesis is needed in (20).

For the active rank-three exploration with $q\ge9$, equation (20) removes the entire $k=n-1$, $c(K)=10$, $\sigma=8$ endpoint of the exact auxiliary response classification. The only remaining highest three-step auxiliary family allowed by $c(K)\le10$ is $k=1$, including its full free parameter.

The theorem is a fixed-net raw injection on one invariant auxiliary summand. It does not assert full raw injection on every auxiliary subspace, transfer a generic-open condition to an unrelated family, or remove incoming eta boundaries and higher corrected differential terms. Those remain necessary for the first-wall and all-dimensional RC objective.
