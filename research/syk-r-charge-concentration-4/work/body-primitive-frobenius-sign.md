# The actual middle primitive Frobenius form is definite

Date: 2026-11-15. Status: the complete middle Riesz involution and its primitive sign below are proved in the fixed matrix-potential normalization. They retain the physical compact real structure and every primitive multiplicity. Definiteness is not inferred from a Lefschetz isomorphism or a nonzero determinant. Independent review is pending.

The [entry](../ENTRY.md) was read in full. Inputs are the actual [Schur harmonic realization](body-schur-branching.md), the fixed [exterior matrix potential](body-spherical-pairing.md), and the complete [middle primitive character](body-middle-quotient.md). The preceding unit's [channel-signature theorem](../../syk-r-charge-concentration-3/work/spin-compound-channel-spectrum.md) already supplies compatible definiteness in its exterior orientation; the argument here fixes the sign and scale in the present potential normalization. No finite physical-parameter enumeration or numerical rank calculation is used.

## Fixed form and compact metric

Let $M=M_{s,2c}$, $s,c\ge0$, and put $m=s+c\ge1$. Its highest symplectic weight is $(s+2c,s)$ and its relative degrees are $0,\ldots,2m$. Normalize its actual graded Frobenius pairing by the retained potential

$$
\mathcal F_{s,c}(x)=Q(x)^s\operatorname{Sym}^{2c}R(x),
\qquad Q=x_1^2+x_2^2+x_3^2,
\qquad R(x)=i\,x\cdot\boldsymbol\sigma.
\tag{1}
$$

Generator spin $c$ carries its standard compact Hermitian norm. Choose the unique positive compact-$\operatorname{Sp}_4$-invariant Hermitian norm on $M$ whose restriction to that generator agrees with this norm. Inner products below are conjugate linear in the first argument.

Let $\rho$ be the compact real structure induced by real Cartesian coefficient variables and the real integer-spin generator. The physical Hermitian Frobenius form on the middle body is

$$
\mathfrak b(u,v)=\mathscr F(\rho u,v),
\qquad u,v\in M_m.
\tag{2}
$$

Its Riesz operator $B$ is defined by $\mathfrak b(u,v)=\langle Bu,v\rangle$. The result below identifies this actual signed operator relative to the stated positive compact norm.

## Two row real structures

Realize $M$ as the top harmonic symplectic summand of the Schur module $\mathbb S_{(s+2c,s)}(E\oplus U)$. Its total tensor degree is $2m$. Use the row basis $(E,U)$ and the flavor doublet. Let

$$
r=\begin{pmatrix}1&0\\0&-1\end{pmatrix}_{\rm row},
\qquad
q=\begin{pmatrix}0&1\\1&0\end{pmatrix}_{\rm row},
\qquad
\epsilon=\begin{pmatrix}0&-1\\1&0\end{pmatrix}_{\rm flavor}.
$$

On the fundamental four-dimensional space, the compact symplectic antiunitary and the physical antiunitary are respectively

$$
C=(q\otimes\epsilon)\,\overline{\phantom v},
\qquad
\rho=(r\otimes\epsilon)\,\overline{\phantom v}.
\tag{3}
$$

The latter fixes the actual Cartesian body multipliers $S_i$: flavor time reversal negates the Pauli vector, while the row factor $r$ negates the $E\to U$ transfer, giving two cancelling signs. On the bottom generator, which is entirely in the $E$ row, it is the standard integer-spin compact real structure. Thus the induced $\rho$ is precisely the real structure in (2), not a substitute chosen to change a signature.

Define the unitary row operator

$$
\boxed{
w_0=qr\otimes I_{m flavor}:
E\longmapsto U,\qquad U\longmapsto-E.
}
\tag{4}
$$

On the fundamental space, $C\rho=-w_0$. On the degree-$2m$ Schur realization the common minus sign disappears, so $C\rho=w_0$. Also $w_0^2=(-I)^{2m}=I$. Hence $w_0$ is a Hermitian unitary involution on that whole realization.

All these operators preserve the actual harmonic symplectic summand. The operator $iw_0$ is a compact symplectic matrix; on total degree $2m$ it differs from $w_0$ by the scalar $(-1)^m$. The antiunitary $C$ is the compact symplectic real structure. Both therefore preserve each irreducible symplectic summand, and so does their composition $\rho$. Equivalently, the exact harmonic projector commutes with these operators. This argument does not assume that arbitrary infinitesimal complement operators preserve a Schur summand.

## The physical Frobenius form and the row involution

The invariant bilinear form

$$
\mathscr C(u,v)=\langle Cu,v\rangle
$$

is nondegenerate and symmetric on $M$, since its total tensor degree is even. Each symplectic Lie algebra generator is skew-transpose for $\mathscr C$. To obtain the physical self-adjoint multiplication convention, define on complementary relative degrees

$$
\widetilde{\mathscr F}(u_d,v_{2m-d})
=(-1)^{d-m}\mathscr C(u_d,v_{2m-d}).
\tag{5}
$$

The degree phase makes each body multiplier $S_i$ self-adjoint: the minus sign from its invariant transpose is cancelled by the phase change from $d$ to $d+1$. Flavor angular momentum, which preserves degree, retains its invariant skew transpose. Thus (5) is a nondegenerate graded Frobenius pairing with the actual multiplication and flavor action.

Such a pairing is unique up to one scalar on $M$. Indeed every element is generated from bottom spin $c$ by the commuting coefficient variables. Moving all multipliers to the other slot reduces the pairing to the bottom–top pairing; both bottom and top are the same irreducible spin $c$, so flavor invariance leaves only one scalar. Consequently the actual potential pairing (1) is a scalar multiple of (5).

At middle degree the phase in (5) is one. Using (3)–(4), its associated physical Hermitian form is

$$
\widetilde{\mathscr F}(\rho u,v)
=\langle C\rho u,v\rangle
=\langle w_0u,v\rangle.
\tag{6}
$$

It remains to fix the scalar and its sign from (1); nondegeneracy alone would not do so.

## Exact positive calibration

Choose a compact unit generator vector $g$ of flavor magnetic weight $M\in\{-c,-c+1,\ldots,c\}$ along the third axis. Let $\ell$ be the corresponding unit Cartesian coefficient multiplier. With the standard compact Lefschetz normalization, $e=2\ell$ is the raising operator, $f=e^\dagger$, and the generator is a lowest vector of Lefschetz spin $m$.

Put $v=\ell^m g\in M_m$. The complete compact ladder gives

$$
\boxed{\|v\|^2=\frac{(2m)!}{4^m}>0.}
\tag{7}
$$

Let $z_f=\sigma_z$ act on both flavor rows. The Lefschetz Weyl element is

$$
w_z=w_0z_f.
\tag{8}
$$

On the weight-zero vector of Lefschetz spin $m$, $w_z$ has eigenvalue $(-1)^m$. On a middle vector of flavor magnetic weight $M$, $z_f$ has eigenvalue $(-1)^{m-M}$, because there are $2m$ total flavor spinors and $m-M$ negative-flavor factors. These commuting actions give

$$
w_0v=(-1)^M v.
\tag{9}
$$

The fixed potential independently determines the actual value on this vector. Since $\rho$ fixes $\ell$ and multiplication is Frobenius self-adjoint,

$$
\mathfrak b(v,v)
=\mathscr F(\rho g,\ell^{2m}g).
$$

At the chosen unit axis, $Q=1$ and $\operatorname{Sym}^{2c}R$ has eigenvalue $(-1)^M$ on $g$. Differentiation of the degree-$2m$ potential in that same direction therefore gives

$$
\boxed{\mathfrak b(v,v)=(2m)!(-1)^M.}
\tag{10}
$$

Equations (6)–(10) fix the common scalar to the positive number $4^m$. Thus the Riesz identity on the **entire** middle body is

$$
\boxed{B=4^m w_0\quad\text{on }M_m.}
\tag{11}
$$

In particular its only eigenvalues are $\pm4^m$. The calibration uses a nonzero complete ladder vector and the actual matrix potential, so no channel-dependent sign remains unspecified.

## Primitive sign at every real coefficient direction

Let

$$
P_z=\ker(\ell:M_m\longrightarrow M_{m+1}).
$$

At middle Lefschetz weight zero, this is exactly the direct sum of the spin-zero Lefschetz strings. Thus $w_z$ acts as the identity on $P_z$. The complete primitive character retained in [the middle quotient](body-middle-quotient.md) has flavor magnetic weights

$$
M=s,s-2,\ldots,-s,
$$

each once. Therefore $\dim P_z=s+1$, and (8) gives, on every one of those weights,

$$
w_0=z_f=(-1)^{m-M}=(-1)^c.
$$

Combining this with (11) proves

$$
\boxed{
\mathfrak b|_{P_z}=(-1)^c4^m\langle\ ,\ \rangle|_{P_z}.
}
\tag{12}
$$

Every real unit coefficient direction $n$ is carried to the third axis by a compact flavor rotation. This rotation preserves the norm, physical real structure, and actual Frobenius form, while carrying $P_z$ to

$$
P_n=\ker(m_{n\cdot x}:M_m\to M_{m+1}).
$$

Consequently the complete uniform statement is

$$
\boxed{
\dim P_n=s+1,
\qquad
(-1)^c\mathfrak b(u,u)=4^m\|u\|^2
\quad(u\in P_n,\ n\in\mathbb S^2).
}
\tag{13}
$$

This is definite on the whole primitive multiplicity space. It is compatible with the mixed signs of the full middle form in (11), and does not replace the latter by a positive metric.

## Scope of the result

The exact sign in (13) is the sign of the fixed potential $Q^s\operatorname{Sym}^{2c}R(x)$. A different common normalization of the Frobenius pairing changes both (11) and (13) by that same scalar; it cannot change the relative definiteness among primitive directions.

The theorem supplies the definite primitive symbol required by a separate coherent localization argument for large auxiliary spin. No conclusion about the actual one-site next kernel follows merely from the invertibility of a same-auxiliary square. Such a conclusion must use the quantitative localization estimate and the actual kernel equation in addition to (13).
