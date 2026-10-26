# Sign obstruction for corrected secondary conjugation

Date: 2026-10-27. Author: Lacia.

## Result

For a real primitive coefficient of rotation weights $\pm1$, correcting compact conjugation by the quarter rotation gives ordinary conjugation. This preserves the same coefficient's complex, but its secondary Hermitian pairing is indefinite even on explicit nonboundary cycle classes of one fixed bidegree. All coefficient-preserving corrections by a rotation have the same action on the even output degree. More generally, a phase correction depending only on total degree and rotation weight cannot remove the opposite signs of these two classes.

An exact formula also identifies two competing signs in the extreme component of an actual kernel derivative. Both channels occur as exterior operations, although the examples establishing this last assertion are not claimed to be actual kernel derivatives. A further restriction using the full cycle and kernel equations remains possible.

The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Same coefficient correction

Let $q=2p+5$, $p\ge2$, $N=6p+12=2n$, and $n=3p+6$. Use a real Darboux basis $e_i,f_i$, the symplectic form $L=\sum e_if_i$, and the compact rotation

$$
\mathsf Je_i=f_i,\qquad \mathsf Jf_i=-e_i.
$$

Write $W=X\oplus Y$ for its eigenvalue $i,-i$ spaces. A form of bidegree $(a,b)$ has rotation weight $a-b$. Let $\kappa$ be ordinary conjugation in the real Darboux basis. It interchanges $X,Y$. Compact conjugation is

$$
\sigma=R\kappa,\qquad R=\exp(\pi\mathsf J/2),
\qquad \sigma L=L.
\tag{1}
$$

Take an actual nonzero primitive coefficient

$$
\eta=\eta_++\eta_-,\qquad
\eta_+\in P^{p+3,p+2},\qquad
\eta_-=\kappa\eta_+\in P^{p+2,p+3}.
\tag{2}
$$

Thus $\kappa\eta=\eta$ and $\sigma\eta=\mathsf J\eta$. The proposed correction is exactly

$$
\boxed{R^{-1}\sigma=\kappa.}
\tag{3}
$$

It preserves $\eta$-cycles and boundaries, hence acts on the same actual cohomology. It also preserves $L$ and the radical of the secondary pairing

$$
B_L(d,e)=\int L^pde
\quad\text{on }H_\eta^{q+1}.
\tag{4}
$$

More generally, consider $\tau_\theta=e^{\theta\mathsf J}\kappa$. Since both components in (2) are nonzero, preserving the coefficient line requires

$$
e^{i\theta}\eta_++e^{-i\theta}\eta_-\in\mathbb C\eta
\quad\Longrightarrow\quad e^{2i\theta}=1.
\tag{5}
$$

Thus $\theta\in\pi\mathbb Z$. Every rotation weight in the output degree $q+1$ is even, so all these corrections act there as $\kappa$. A common phase depending only on total degree can change a global phase of the pairing, but cannot remove the relative signs below. The alternative expression $\mathsf J^{-1}\sigma$ is not an operator on the whole output space: that space has a nonzero weight-zero subspace, on which $\mathsf J$ is zero.

## Hodge and Lefschetz sign

Let $v=L^j\alpha$ have degree $q+1$, with $\alpha$ primitive of degree $q+1-2j$ and rotation weight $2\ell$. Use the standard compact Hermitian norm. Primitive positivity gives

$$
\int L^{p+2j}\alpha\sigma\alpha
=(-1)^{p+3-j}(p+2j)!\,\|\alpha\|^2.
$$

On this weight space, $\kappa\alpha=(-1)^\ell\sigma\alpha$. Therefore

$$
\boxed{
B_L(L^j\alpha,\kappa L^j\alpha)
=(-1)^{p+3-j+\ell}(p+2j)!\,\|\alpha\|^2.
}
\tag{6}
$$

Equivalently, the sign is $(-1)^b$ when $\alpha$ has primitive bidegree $(a,b)$. The positive scalar in terms of $\|L^j\alpha\|^2$ is $(p+j)!/j!$. Distinct primitive degrees are orthogonal for this pairing. Thus correcting the coefficient changes the compact sign into an alternating Hodge and Lefschetz sign.

## Opposite signs on actual nonboundary cycles

This indefiniteness is present on the same coefficient's cohomology, for every choice (2). Every form of bidegree $(2p+5,1)$ is an $\eta$-cycle: wedging either coefficient component makes its $X$ degree exceed $n=3p+6$.

Choose nonzero pure $X$ monomials $x_I,x_J$ with $|I|=2p+4$, $|J|=2p+5$, and a $Y$ generator $y_a$ whose paired index is outside $J$. Set

$$
d_+=Lx_I,\qquad d_-=x_Jy_a\in P^{2p+5,1}.
$$

The primitive parts are respectively $x_I$ and $d_-$. Both $d_+$ and $d_-$ have bidegree $(2p+5,1)$ and rotation weight $2p+4$. Their conjugates are cycles because $\kappa\eta=\eta$. Equation (6) gives

$$
\boxed{
B_L(d_+,\kappa d_+)=(p+2)!\,\|x_I\|^2>0,
\qquad
B_L(d_-,\kappa d_-)=-p!\,\|d_-\|^2<0.
}
\tag{7}
$$

These cycle classes are nonboundary. A boundary pairs to zero against every cycle under (4), whereas each displayed pairing is nonzero. Also, every bidegree of $\eta W$ has both coordinates at least $p+2$, so no boundary has this bidegree. Thus the corrected Hermitian pairing on actual cohomology is indefinite, independently of any generic-rank assumption.

Any additional phase depending only on total degree and rotation weight acts by the same scalar on the two conjugate classes. It therefore cannot remove their opposite signs. This statement does not require a classification of all grading corrections, and does not exclude a correction that distinguishes primitive Lefschetz levels and also satisfies the chain and derivative compatibility requirements.

This does not by itself exclude definiteness on the smaller span of kernel derivatives. The following edge calculation retains that distinction.

## Kernel support and an actual derivative

Let $d$ be an actual secondary output with

$$
L^pd=\eta c,\qquad \eta d=0,
\qquad \deg d=q+1,\quad\deg c=q-4.
\tag{8}
$$

Write $d_b$ for its component of $Y$ degree $b$. Every bidegree of $\eta c$ has both coordinates at least $p+2$. Since $L^p$ is an ambient isomorphism and preserves bidegree differences, (8) forces

$$
\boxed{d_b=0\quad\text{if }\min(b,2p+6-b)\le1.}
\tag{9}
$$

These components cannot be introduced by changing the output by a boundary: $\eta W$ has only rotation weights $0,\pm2$.

Suppose now that $L$ is on a constant-rank open for the fixed $\eta$, so an actual kernel section has derivatives $d_M,c_M$ satisfying

$$
L^pd_M+pL^{p-1}Md=\eta c_M,\qquad \eta d_M=0.
\tag{10}
$$

Take $M\in\Lambda^2X$. The $Y$-degree $p+1$ component of the right side is zero. On the left it involves precisely the $Y$-degree-one derivative and $d_2$. Consequently

$$
\boxed{
(d_M)_1=-p(L^p)^{-1}L^{p-1}Md_2.
}
\tag{11}
$$

This is independent of the unknown source derivative $c_M$ and of kernel-section ambiguity, since every kernel output has zero component there by (9).

Decompose the actual product, of bidegree $(2p+6,2)$, as

$$
Md_2=\alpha_0+L\alpha_1+L^2\alpha_2,
\quad
\alpha_1\in P^{2p+5,1},\quad
\alpha_2\in P^{2p+4,0}.
$$

The primitive $\alpha_0$ has degree $q+3$ and Lefschetz length $p-2$, so $L^{p-1}\alpha_0=0$. The literal central inverse in (11) therefore gives

$$
\boxed{(d_M)_1=-p(\alpha_1+L\alpha_2).}
\tag{12}
$$

Using primitive orthogonality and (6), its corrected Hermitian value is

$$
\boxed{
B_L((d_M)_1,\kappa(d_M)_1)
=p^2p!\left[-\|\alpha_1\|^2
+(p+1)(p+2)\|\alpha_2\|^2\right].
}
\tag{13}
$$

The two signs both occur as exterior operations. If $d_2=L^2\beta$ with $\beta$ pure $X$ of degree $2p+2$, and $M\beta\ne0$, then $\alpha_1=0$ and $\alpha_2=M\beta\ne0$. Conversely, take the primitive monomial $d_2=x_Iy_ay_b$ with $|I|=2p+4$ and $I$ disjoint from $a,b$, and take $M=x_ax_c$ with $c$ outside $I,a,b$. There is exactly one full pair in $Md_2$, so its second contraction is zero and its first contraction is a nonzero primitive form. Thus $\alpha_2=0$ and $\alpha_1\ne0$.

These last two examples establish only that bidegree and primitive decomposition do not remove either channel. They are not asserted to satisfy (8) for a chosen coefficient or to occur as derivatives of its actual kernel. The retained cycle equations may still impose a relation between the two terms of (13).

## Remaining positivity requirement

There is also a boundary obstruction to any globally positive ambient correction. Suppose an antiunitary $T$ on $E^{q+1}$ preserves $\ker(\eta\wedge-)$ and makes $B_L(v,Tv)$ definite on the ambient space. Since $0\ne\eta$ and $q<N$, some $w\in W$ has $b=\eta w\ne0$. The oddness of $\eta$ makes $b$ a cycle, and $Tb$ is then a cycle as well. Hence

$$
B_L(b,Tb)=\int L^p\eta w\,Tb=0,
$$

contradicting ambient definiteness. Thus a globally positive ambient level-sign correction cannot be a same-$\eta$ chain symmetry. This obstruction does not exclude a correction defined on a cohomology quotient, harmonic representatives, or only the span of actual kernel derivatives.

Ordinary conjugation gives the actual derivative compatibility
$\kappa\phi_M(d)=\phi_{\kappa M}(\kappa d)$ at a real base point, where $\phi$ denotes the kernel-bundle derivative modulo its radical. It does not give compatibility with compact $\sigma M$ instead. The positivity hypothesis in [varying-symplectic-secondary-curvature.md](varying-symplectic-secondary-curvature.md#a-precise-positivity-condition) therefore cannot be obtained merely by replacing compact conjugation with (3).

The full corrected cohomology pairing is indefinite by actual cycles (7), and the forced derivative edge has the competing terms (13). A finer inequality using both $\eta d=0$ and $\eta d_M=0$ remains open. No same-coefficient positive derivative structure, final-pairing nondegeneracy, or vanishing of the remaining secondary string multiplicity is proved here.
