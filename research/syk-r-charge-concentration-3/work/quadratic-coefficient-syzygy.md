# Constraint on a quadratic coefficient syzygy

Date: 2026-10-28. Status: full raw quadratic faithfulness, failure of the canonical Lefschetz-gradient candidate, and an all-degree Jacobian-rank bound are proved below. Existence or exclusion of an arbitrary quadratic syzygy after the same actual base quotient remains open.

The unit [entry](../ENTRY.md) was reread in full. The investigation retains all four coefficient and source slots. It does not review the completed coefficient-linear proof, infer a full-coefficient degree bound from a binary pencil bound, or use a finite exterior matrix.

## Actual degree-two target

Use the exact module from [coefficient polynomial module](coefficient-polynomial-module.md). Write $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, and $D=\omega^s$. The coefficient degrees and source degrees are

$$
(a_a,a_b,a_c,a_d)=(p,p+1,p+1,p+2),
\qquad r_i=2p-a_i.
$$

The actual source and target remain

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad \overline T=T/CZ,\quad T=E_{2p}/DE_p,
$$

with the same injective actual base map

$$
C:Z=E_{p-1}\oplus E_{p-2}^{\oplus2}\oplus E_{p-3}\longrightarrow T.
$$

A quadratic candidate is a symmetric bilinear map $B:\mathcal A^2\to P$, with $L_2(\theta)=B(\theta,\theta)$, satisfying

$$
F_\alpha B(\beta,\gamma)+F_\beta B(\alpha,\gamma)
+F_\gamma B(\alpha,\beta)=0\quad\text{in }\overline T.
\tag{1}
$$

Its response has one unique cubic lift through $C$. With chosen raw representatives, this means

$$
\sum_i\theta_iL_{2,i}(\theta)
=D H_3(\theta)+C_{\rm raw}Z_3(\theta),
\tag{2}
$$

where $H_3$ has exterior degree $p$, and the four components of $Z_3$ have exterior degrees $(p-1,p-2,p-2,p-3)$. Every component has coefficient degree three. The fixed parity signs in the actual base are included in $C_{\rm raw}$. Injectivity of $C$ makes $Z_3$ unique, and injectivity of $D:E_p\to E_{2p}$ makes $H_3$ unique once representatives have been chosen. Changing $L_{2,a}$ by $Dq_2$ changes $H_3$ by $\theta_aq_2$; it does not create a new source class.

The companion module theorem already proves that some higher-degree coefficient-polynomial syzygy exists, that the first possible degree is at least two, and that a determinantal upper bound is finite. Those facts do not decide (1).

## Ordinary Koszul boundary has the wrong exterior degree

A usual Koszul source involving coefficient slots $i,j$ has a component $\theta_j h$ in row $i$, so the exterior degree of $h$ would be

$$
\deg h=r_i-a_j=2p-a_i-a_j.
$$

This is negative except at the single critical repeated slot $i=j=a$, where it is zero. That generator has even exterior degree, and its repeated ordinary Koszul row is zero. The repeated self-annihilator row for an exterior-odd coefficient would again require a negative exterior degree.

Consequently ordinary exterior Koszul boundaries give no nonzero source in this slice, in any coefficient-polynomial degree. The actual base generators have degree greater than $p$ and likewise cannot occur as a nonzero ordinary boundary in a source row of degree at most $p$; the sole degree-$p$ generator $D$ gives only the prescribed zero class in the critical source. Multiplication by scalar coefficient polynomials does not repair the exterior-degree mismatch. A nonzero quadratic syzygy would need additional contraction structure or the actual relations in (2).

## Full raw quadratic faithfulness

The unquotiented quadratic identity has no nonzero solution, with arbitrary mixing of all four slots and no restriction on the form of the bilinear operator.

**Theorem.** Replace coefficient and source spaces by their full exterior spaces in the stated degrees. If a symmetric bilinear $B$ satisfies

$$
\sum_i\theta_i B_i(\theta,\theta)=0\quad\text{in }E_{2p}
\qquad\text{for every }\theta,
\tag{3}
$$

then $B=0$. The proof only requires $N\ge2p+2$, which holds here.

Polarization of (3) gives the raw version of (1). Fix decomposable inputs $x\in E_{a_j}$ and $y\in E_{a_k}$, in their indicated slots. The two supporting subspaces admit a common adapted basis of $W$, so write $x=e_X$, $y=e_Y$ up to nonzero scalars.

Consider a nonzero coefficient $e_S$ in $B_i(x,y)$, where $|S|=r_i$. Suppose $S$ contains neither $X$ nor $Y$. Choose

$$
u\in X\setminus S,\qquad v\in Y\setminus S.
$$

There is an $a_i$-set $U$ disjoint from $S$ and avoiding both $u,v$: at most $r_i+2$ basis vectors are forbidden, while

$$
N-r_i-2\ge a_i
$$

follows from $a_i+r_i=2p$ and $N\ge2p+2$. Put $t=e_U$ in coefficient slot $i$. In the polarized equation on $(t,x,y)$, the coefficient of $e_{U\cup S}$ in $tB_i(x,y)$ is a nonzero signed copy of the selected coefficient. The other two summands are divisible by $x$ or $y$, respectively, and contribute zero to this monomial because it omits $u$ and $v$. This is a contradiction.

Therefore every monomial in $B_i(x,y)$ contains $X$ or $Y$. The degree inequalities $r_i\le p\le a_j,a_k$ now force:

* Every noncritical output row of $B$ is zero.
* The critical output is zero on two noncritical input slots.
* If exactly one input is critical, say $y$, the critical output is a scalar multiple of $y$.
* For two critical decomposable inputs, $B_a(x,y)\in\operatorname{span}(x,y)$.

These statements extend from decomposable inputs by bilinearity where appropriate. For a fixed noncritical decomposable input $x$, the linear map $y\mapsto B_a(x,y)$ preserves every decomposable line in $E_p$. The Grassmannian is irreducible and spans $\mathbb P(E_p)$, so this map is scalar. Varying $x$ gives a linear functional on each noncritical input space.

For completeness, the critical-critical statement has the following exact consequence:

$$
B_a(x,y)=\ell(x)y+\ell(y)x
\qquad(x,y\in E_p)
\tag{4}
$$

for one linear functional $\ell$. Indeed, fix decomposable $x$. Since $B_a(x,x)\in\mathbb Cx$, the linear map $B_a(x,-)$ induces an endomorphism of $E_p/\mathbb Cx$. Every projected decomposable line is an eigenline. The projected Grassmannian is irreducible and spans the quotient, so the induced endomorphism is a scalar $\lambda(x)$. Thus

$$
B_a(x,y)=\lambda(x)y+\phi_x(y)x.
$$

Symmetry on independent decomposable $x,y$ gives $\phi_x(y)=\lambda(y)$. Fixing one $x$ identifies $\lambda$ on a dense set of decomposable vectors with the restriction of the linear functional $\phi_x$. Bilinearity and density then give (4) on all inputs.

Combining the blocks, the diagonal map has the form

$$
B(\theta,\theta)
=\bigl(f(\theta)\theta_a,0,0,0\bigr)
$$

for a linear scalar functional $f$ on the full coefficient tuple. Equation (3) becomes

$$
f(\theta)\theta_a^2=0.
$$

The polynomial vector $\theta_a^2$ is nonzero, since $p$ is even and two disjoint decomposable $p$-forms have nonzero product. The coefficient polynomial ring is a domain, so $f=0$. This proves the theorem.

The isolation argument is stronger than requiring the test carrier to avoid both complete input supports: only one missing factor from each input must be avoided. It therefore applies uniformly in the present dimension. The theorem does not permit omission of the $D H_3$ or $C Z_3$ terms in (2).

## Failure of the canonical Lefschetz gradient

There is a natural quadratic critical candidate which uses the central Lefschetz isomorphism

$$
\omega^{s+1}:E_p\xrightarrow{\sim}E_{2p+2}.
$$

Define

$$
K=(\omega^{s+1})^{-1}\circ\omega:E_{2p}\longrightarrow E_p.
\tag{5}
$$

This is canonical division by $D$ on the summand $DE_p$ and is zero on the complementary top primitive summand $T\simeq\omega^{s-1}P^{p+2}W$. In particular $K(Du)=u$.

Let $\tau:E_p\to\mathbb C$ be the symplectic-invariant projection onto $\mathbb CD$, normalized by $\tau(D)=1$. The map

$$
Q([\theta])=
\left[K\bigl((\theta-\tau(\theta)D)^2\bigr)\right]
\in E_p/\mathbb CD
\tag{6}
$$

is a well-defined equivariant quadratic map. The trace subtraction matters: without it, changing $\theta$ by $cD$ changes $[K(\theta^2)]$ by $2c[\theta]$.

**Proposition.** The critical map (6) is not a universal quadratic syzygy, for every $s\ge2$. No proper actual base quotient makes this fixed map universal.

Choose decomposable forms $\alpha,\beta\in E_2$ and $\gamma\in E_{2s-2}$ with mutually disjoint supports inside one isotropic $(2s+2)$-plane. Such a plane exists because $2s+2\le3s+1$. Each form has square zero, and

$$
\lambda=\alpha\beta\gamma\in P^{2s+2}W
$$

is nonzero. Put

$$
\theta=\omega^{s-1}(\alpha+\beta)+\omega\gamma.
\tag{7}
$$

Both summands are in nontrivial primitive Lefschetz components, so $\tau(\theta)=0$. Direct multiplication gives

$$
\theta^2
=2D\left[\omega^{s-2}\alpha\beta+(\alpha+\beta)\gamma\right].
$$

Therefore

$$
K(\theta^2)
=2\left[\omega^{s-2}\alpha\beta+(\alpha+\beta)\gamma\right],
$$

while the response is

$$
\boxed{
\theta K(\theta^2)=6\omega^{s-1}\alpha\beta\gamma
\ne0\quad\text{in }T.}
\tag{8}
$$

The nonzero assertion is exact: $\lambda$ is primitive of degree $2s+2$, its Lefschetz string has length $s-1$, and the displayed form is its nonzero top vector. It belongs to the precise summand retained by $T$ rather than to $DE_p$.

The response of (6) is equivariant, and (8) shows it is nonzero. Its linear span is therefore the whole irreducible target $T$. If this candidate were a syzygy after a base quotient, that span would lie in $CZ$. This is impossible whenever $CZ$ is proper in $T$, in particular on the actual base-injection open.

The construction proves failure for all $s\ge2$ in one identity. It does not infer failure from a finite parameter example, and it does not exclude cancellation with another unrestricted quadratic operator.

## Jacobian rank of every polynomial syzygy

The same actual quotient imposes a quantitative constraint in every coefficient degree. Let $d_s$ be the uniform projected coefficient-evaluation floor from [zero free rank](zero-free-rank.md): on one nonempty actual base open,

$$
\operatorname{rank}\left[\mathcal A\longrightarrow\overline T,
\quad\eta\longmapsto F_\eta u\right]\ge d_s
\qquad(0\ne u\in P),
$$

where

$$
d_s=1+\left\lfloor\frac12+\frac{3\rho_s}{88}\right\rfloor,
\qquad
\rho_s=\min\left\{
\frac{2\cdot4^{s-1}}s\operatorname{Cat}_{s+2},
\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3}
\right\}.
\tag{9}
$$

**Theorem.** If $L_d\in\mathcal M_d$ is nonzero and homogeneous of positive degree, then at every $\theta$ with $u=L_d(\theta)\ne0$,

$$
\boxed{\operatorname{rank}(dL_d|_\theta)\ge d_s+1.}
\tag{10}
$$

Differentiate the actual identity $F_\theta L_d(\theta)=0$ in an arbitrary coefficient direction $\eta$. It gives

$$
F_\eta u=-F_\theta\bigl(dL_d|_\theta\cdot\eta\bigr).
\tag{11}
$$

Let $U_\theta=\operatorname{im}(dL_d|_\theta)$. Equation (11) identifies the coefficient-evaluation image of $u$ with $F_\theta U_\theta$. Its dimension is at least $d_s$. Euler's identity gives

$$
dL_d|_\theta\cdot\theta=d\,u,
$$

so $0\ne u\in U_\theta$. Since $F_\theta u=0$, the restriction $F_\theta|_{U_\theta}$ has a nonzero kernel. Hence $\dim U_\theta\ge d_s+1$, proving (10).

In characteristic zero the generic Jacobian rank is the affine image dimension. Thus every nonzero universal polynomial syzygy has projective image dimension at least $d_s$, and its source-coefficient span has dimension at least $d_s+1$. In particular every genuine quadratic candidate needs an exponentially growing moving source image. The conclusion is not restricted to a prescribed family of quadratic operators and allows arbitrary dependence on the fixed actual base.

## Precise remaining question

The all-four-slot raw quadratic module is zero, the canonical quadratic Lefschetz gradient fails even before actual base division, and every actual polynomial syzygy has the large Jacobian rank (10). Ordinary Koszul boundaries do not enter the required exterior degrees.

None of these statements eliminates an arbitrary large-image quadratic map with the cubic lift (2). The completed two-carrier theorem removes the actual base term from repeated-input polarizations, but a triple-distinct response has three carrier images and can retain a cubic $Z$-valued lift. Controlling that lift, or classifying the full repeated-input constraints strongly enough to remove it, is the remaining degree-two obligation.

No nonzero actual universal quadratic is constructed here, and no all-degree vanishing is claimed. The all-degree module is already known to have positive rank; the unresolved question is whether its first nonzero coefficient degree equals two.
