# The actual compact Spin-four completion and its polarization

Date: 2026-11-15. Status: the compact Lie algebra, complete three-spin Jacobi operator, and polarization obstruction below have uniform derivations. They give an actual finite-dimensional route toward the physical-wall signature problem, but do not establish that signature. Independent review is pending.

The [entry](../ENTRY.md) was read in full. The body is the actual Schur-harmonic module $M=M_{s,2c}$ with $m=s+c$. The [middle Frobenius theorem](body-primitive-frobenius-sign.md) fixes $B=4^mw_0$, and the [complete next embedding](higher-label-next-embedding.md) fixes the actual next kernel. The [highest-coordinate metric](one-site-highest-metric.md) remains essential when this compact description is converted to the stabilized highest chart. No physical-parameter enumeration or numerical rank calculation is used.

## Actual compact Lie algebra

In each column of the harmonic Schur realization, write the two flavor spinors as $E,U$. All operators in this section are summed over the columns. Put

$$
S_i=\frac12U^{\mathsf T}\sigma_i\partial_E,
\qquad R_i=S_i^\dagger=\frac12E^{\mathsf T}\sigma_i\partial_U,
\qquad J_i=\frac12(E^{\mathsf T}\sigma_i\partial_E+U^{\mathsf T}\sigma_i\partial_U),
\qquad Z=\frac{N_U-N_E}{2}.
\tag{1}
$$

Thus $Z$ acts by $d-m$ in body degree $d$. These are the actual compact adjoints and degree operator; no new metric is assigned to an abstract copy of $M$. Multiplying the Pauli matrices gives

$$
[R_i,S_j]=-\frac12\delta_{ij}Z+\frac i2\epsilon_{ijk}J_k,
\qquad [S_i,S_j]=[R_i,R_j]=0.
\tag{2}
$$

For example, the first bracket is one quarter of $E^{\mathsf T}\sigma_i\sigma_j\partial_E-U^{\mathsf T}\sigma_j\sigma_i\partial_U$. Its scalar and vector parts are exactly those in (2).

Define the Hermitian triples

$$
A_i=S_i+R_i,
\qquad C_i=i(S_i-R_i).
$$

Equation (2) and the degree brackets give the complete compact $\mathfrak{so}_5$ presentation

$$
\begin{gathered}
[J_i,J_j]=i\epsilon_{ijk}J_k,
\quad [J_i,A_j]=i\epsilon_{ijk}A_k,
\quad [J_i,C_j]=i\epsilon_{ijk}C_k,\\
[A_i,A_j]=[C_i,C_j]=i\epsilon_{ijk}J_k,
\quad [A_i,C_j]=-i\delta_{ij}Z,\\
[Z,A_i]=-iC_i,
\qquad [Z,C_i]=iA_i.
\end{gathered}
\tag{3}
$$

In particular

$$
\boxed{L_i^+=\frac{J_i+A_i}{2},\qquad L_i^-=\frac{J_i-A_i}{2}}
\tag{4}
$$

are two commuting compact $\mathfrak{su}_2$ triples. This is a literal $\operatorname{Spin}_4$ subgroup of the body's compact $\operatorname{Sp}_4$, not an analogy with an infinite-dimensional symplectic Dirac module.

One can see the subgroup directly: in coordinates $V_\pm=(E\pm U)/\sqrt2$, the two triples in (4) are $\tfrac12V_\pm^{\mathsf T}\boldsymbol\sigma\partial_{V_\pm}$. The row involution satisfies

$$
w_0S_iw_0^{-1}=-R_i,
\qquad w_0A_iw_0^{-1}=-A_i,
\qquad w_0L_i^\pm w_0^{-1}=L_i^\mp,
\qquad w_0Zw_0^{-1}=-Z.
\tag{5}
$$

As in the Frobenius theorem, $iw_0$ lies in the compact symplectic group; on tensor degree $2m$, its difference from $w_0$ is the common scalar $(-1)^m$.

## Complete compact branching

The type-$C_2$ weight $(s+2c,s)$ is the type-$B_2$ weight $(m,c)$. For the subgroup (4), the complete restriction is

$$
\boxed{
M\big|_{\operatorname{Spin}_4}
=\bigoplus_{p=c}^{m}\ \bigoplus_{q=-c}^{c}
R_{(p+q)/2}\boxtimes R_{(p-q)/2}.
}
\tag{6}
$$

All summands occur once. Here $R_l$ denotes compact spin $l$, so half-integral values in (6) are allowed even though the diagonal flavor spins are integral.

For completeness, (6) follows directly from a rank-two character identity. Set $f_n(x)=x^{n+1}-x^{-n-1}$ and $\delta=x+x^{-1}-y-y^{-1}$. Finite geometric summation gives

$$
\begin{aligned}
\delta\sum_{p=c}^{m}\sum_{q=-c}^{c}f_{p+q}(x)f_{p-q}(y)
={}&(x^{m+c+2}-x^{-m-c-2})(y^{m-c+1}-y^{-m+c-1})\\
&-(y^{m+c+2}-y^{-m-c-2})(x^{m-c+1}-x^{-m+c-1}).
\end{aligned}
\tag{7}
$$

Divide by $(x-x^{-1})(y-y^{-1})\delta$. The right side is the type-$C_2$ Weyl character of $(m+c,m-c)=(s+2c,s)$, while each term on the left is the product of the two spin characters in (6). This proves the complete branching and its multiplicities. It agrees with the standard orthogonal interlacing rule $m\ge p\ge c\ge|q|$, recorded, for example, in the [SO(5)/SO(4) branching calculation, §6.5](https://www.omu.ac.jp/sci/math-ryokanda/ocami/publications/preprint-series/pdf/2010/10_23.pdf).

The labels in (6) do **not** label body degrees. In the $V_\pm$ coordinates,

$$
Z=-\frac12\left(V_+^{\mathsf T}\partial_{V_-}+V_-^{\mathsf T}\partial_{V_+}\right).
\tag{8}
$$

Thus the middle projection is not obtained by selecting a subset of the summands in (6). It is the actual spectral projector

$$
\Pi_0=\frac1{2\pi}\int_0^{2\pi}e^{itZ}\,dt,
\tag{9}
$$

and generally mixes the branching labels. Keeping (8) or (9) is the essential polarization obligation.

## Exact three-spin Jacobi operator

Let $\mathbf K$ be the auxiliary spin-$h$ generators and retain the actual first factor

$$
\Omega=2\mathbf K\cdot\mathbf S.
$$

Its Hermitian completion is

$$
\boxed{\mathscr D=\Omega+\Omega^\dagger
=2\mathbf K\cdot\mathbf A
=2\mathbf K\cdot(\mathbf L^+-\mathbf L^-).}
\tag{10}
$$

It preserves every summand (6). Within one such summand, couple the body spins $l_+=(p+q)/2$ and $l_-=(p-q)/2$ first to flavor spin $L$, then couple $L$ with $h$ to total spin $t$. The multiplicity basis has

$$
\max\{|q|,|h-t|\}\le L\le\min\{p,h+t\},
\tag{11}
$$

with consecutive integral $L$. Write $H=h(h+1)$ and $T=t(t+1)$. A choice of phases makes the matrix of $\mathscr D$ real symmetric and tridiagonal. Its diagonal, for $L>0$, is

$$
\boxed{a_L=\frac{q(p+1)}{L(L+1)}\bigl(T-H-L(L+1)\bigr),}
\tag{12}
$$

and its adjacent squared entry between $L-1$ and $L$ is

$$
\boxed{
b_L^2=
\frac{(L^2-q^2)((p+1)^2-L^2)
(L^2-(h-t)^2)((h+t+1)^2-L^2)}{L^2(4L^2-1)}.
}
\tag{13}
$$

The $L=0$ diagonal is zero and involves no division by its Casimir. Every adjacent entry inside (11) is strictly positive in magnitude.

Here is a direct normalization derivation. The vector $\mathbf A=\mathbf L^+-\mathbf L^-$ satisfies

$$
\mathbf J\cdot\mathbf A=l_+(l_++1)-l_-(l_-+1)=q(p+1).
$$

Projection to body spin $L$ gives $\mathbf A_{LL}=q(p+1)\mathbf J/[L(L+1)]$. Since $2\mathbf K\cdot\mathbf J=T-H-L(L+1)$, this proves (12). The compact ladder calculation for the only neighboring reduced matrix element gives

$$
\left|\langle L,M|A_z|L-1,M\rangle\right|^2
=\frac{(L^2-M^2)(L^2-q^2)((p+1)^2-L^2)}{L^2(4L^2-1)}.
\tag{14}
$$

To derive (14) without choosing a reduced tensor independently, write its right side as $(L^2-M^2)f_L$. Rotation covariance fixes this dependence on $M$. Taking the trace over magnetic weights in the identity $\mathbf A^2=p(p+2)+q^2-\mathbf J^2$ gives the recurrence

$$
L(2L-1)f_L+(L+1)(2L+3)f_{L+1}
+\frac{q^2(p+1)^2}{L(L+1)}
=p(p+2)+q^2-L(L+1).
$$

The top boundary is $f_{p+1}=0$. Substitution gives the unique descending solution displayed in (14); at $L=0$ one uses the undivided trace identity. Contracting the same rank-one tensor with $2\mathbf K$ at fixed total spin multiplies the squared entry in (14) by

$$
\frac{(L^2-(h-t)^2)((h+t+1)^2-L^2)}{L^2-M^2},
$$

as follows by the auxiliary raising/lowering cancellation in a total highest vector. This proves (13) with its actual factor two. Thus (12)–(13) are a complete compact operator, with no unchosen reduced normalization or suppressed multiplicity.

## Uniform extra zero mode

The balanced block $q=0$ has zero diagonal. When $h\ge m$ and $t=h+d$, its range is $|d|\le L\le p$, provided $|d|\le p$. It is therefore an irreducible zero-diagonal Jacobi matrix of size $p-|d|+1$. Its kernel is one-dimensional precisely when $p-|d|$ is even, and is zero otherwise.

Indeed, the determinant recurrence at zero is $D_n=-b_{n-1}^2D_{n-2}$, with $D_0=1,D_1=0$. All relevant $b$ are nonzero. For odd size, the same recurrence for a kernel vector fixes every other coordinate from its first coordinate and forces the remaining parity to vanish, proving nullity exactly one.

This supplies a uniform obstruction to replacing the next kernel by the kernel of (10). For every $s\ge c\ge2$, set $d=s$. The balanced blocks

$$
p=s,s+2,\ldots,s+2\lfloor c/2\rfloor
$$

are all present in (6), and each contributes one copy of $R_{h+s}$ to $\ker\mathscr D$. Consequently

$$
\boxed{[\ker\mathscr D:R_{h+s}]\ge\lfloor c/2\rfloor+1\ge2.}
\tag{15}
$$

The actual next kernel, by contrast, is

$$
N_h=\ker(\Omega:M_m\otimes R_h\to M_{m+1}\otimes R_h)
\cong\bigoplus_{a=0}^{s}R_{h+s-2a},
\tag{16}
$$

and has exactly one copy of $R_{h+s}$. This is a symbolic family for all $s\ge c\ge2$ and $h\ge m$, not a collection of physical instances. It does not imply any failure of the desired signature of (16).

## Exact middle polarization and Weitzenböck identity

The completion (10) also imposes an extra equation even after its source is restricted to the middle. Since $\Omega v$ and $\Omega^\dagger v$ have distinct body degrees for $v\in M_m\otimes R_h$,

$$
\boxed{
\ker\mathscr D\cap(M_m\otimes R_h)
=\ker\Omega\cap\ker\Omega^\dagger\cap(M_m\otimes R_h)
=N_h\cap w_0N_h.
}
\tag{17}
$$

The last equality uses $w_0\Omega w_0^{-1}=-\Omega^\dagger$. Thus neither the whole compact kernel nor its middle intersection can be substituted for $N_h$ without a further theorem.

There is a useful exact identity retaining the missing interaction. Put

$$
X=\mathbf K\cdot\mathbf A,
\qquad Y=\mathbf K\cdot\mathbf C,
\qquad \mathbf V=\mathbf A\times\mathbf C,
\qquad V_k=\epsilon_{kij}A_iC_j.
$$

The terms with $i\ne j$ commute, so each $V_k$ is Hermitian. The compact brackets (3) give

$$
[X,Y]=i(\mathbf K\cdot\mathbf V-HZ).
$$

Since $\Omega=X-iY$, the exact identities are

$$
\boxed{
\begin{aligned}
\Omega^\dagger\Omega&=X^2+Y^2+\mathbf K\cdot\mathbf V-HZ,\\
\Omega\Omega^\dagger&=X^2+Y^2-\mathbf K\cdot\mathbf V+HZ,\\
[\Omega^\dagger,\Omega]&=2(\mathbf K\cdot\mathbf V-HZ).
\end{aligned}}
\tag{18}
$$

In particular the term proportional to the auxiliary Casimir disappears on $Z=0$, while the actual quadratic body-vector term remains. Dropping that term would turn (18) into a false scalar Bochner formula. Compact selfadjointness of $\mathscr D$ therefore does not supply a positive Frobenius form on $N_h$.

The remaining physical-wall target is specific: determine the compression of $4^mw_0$ to the full kernel (16), or its vector insertion, while retaining the charge projector (9) and the first-order equation $\Omega v=0$. In the highest chart this is exactly the kernel of $D_h=zE-2hy$ paired with $BG_{h,d}$ from the highest-coordinate metric note. Equations (6), (12)–(13), and (18) now supply an actual compact recoupling model for that problem. They do not exclude a zero of $\Gamma_a$ or $\gamma_a$ in the remaining interval below the proved eventual-sign threshold, and do not remove the established canonical label-two vector zero.
