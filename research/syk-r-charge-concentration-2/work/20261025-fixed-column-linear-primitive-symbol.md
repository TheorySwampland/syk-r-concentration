# Linear primitive symbol and the fixed-column socle

Date: 2026-10-25. Author: Lacia research team.

Status: exact symbol classification, actual coefficient-image quotient, and elimination of one full-kernel branch, awaiting independent review. The linear infinity condition has an unavoidable vector-Koszul family. Its quotient is precisely a socle component of the actual algebra $E/(D,\alpha)$. For a full linear kernel in that family, a zero primitive component is impossible on the surjective-column open. Generic constant- or linear-kernel vanishing remains unproved.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used. The actual multiplication injection and infinity formula from the [primitive moment-map note](20261025-fixed-column-primitive-moment-map.md) are retained without replacing either coefficient by an independent matrix.

## Primitive symbol

Let $W$ be symplectic of dimension $2n$, let $L$ be its symplectic two-form, and write $P^j=\ker\Lambda\cap\Lambda^jW$. Set $P^{n+1}=0$. Use the contraction

$$
\iota_v=[\Lambda,v\wedge-],\qquad
[\iota_v,L\wedge-]=-v\wedge-,\qquad
\rho_v=v\wedge\iota_v.
$$

For $2\le k\le n$, define

$$
\mathcal Z_k
=\{p\in W^*\otimes P^k:\rho_vp(v)=0\text{ for every }v\in W\}.
$$

**Theorem.** Every member has a unique expression

$$
\boxed{
p(v)=\iota_vh+\pi_k(vg),
\qquad h\in P^{k+1},\quad g\in P^{k-1},
}
\tag{1}
$$

where

$$
\pi_k(vg)=vg-\frac{L}{n-k+2}\iota_vg.
\tag{2}
$$

The first term is absent when $k=n$. Thus

$$
\mathcal Z_k\cong P^{k+1}\oplus P^{k-1}.
\tag{3}
$$

The one-box symplectic Pieri rule gives the multiplicity-free decomposition

$$
W^*\otimes P^k
\cong P^{k+1}\oplus P^{k-1}
\oplus V_{\omega_1+\omega_k}.
\tag{4}
$$

This is the column-diagram specialization of [Howe–Lávička–Lee–Souček, Proposition 5.5 and its boundary extension, Proposition 5.6](https://arxiv.org/html/1611.08473#S5.SS4). Adding one box to the column gives the longer column or the hook; removing one box gives the shorter column. At column length $n$, the longer-column representation vanishes.

Both displayed maps in (1) are equivariant and nonzero, hence embed the first two summands in (4). Contraction of a primitive form is primitive. Formula (2) is primitive because $\Lambda(vg)=\iota_vg$ and $\Lambda(L\iota_vg)=(n-k+2)\iota_vg$. Moreover

$$
\rho_v\iota_vh=0,
\qquad
\iota_v\pi_k(vg)
=-\left(1-\frac1{n-k+2}\right)v\iota_vg,
$$

so both terms lie in $\mathcal Z_k$.

The symbol is nonzero on the remaining irreducible hook. In a Darboux basis, its highest-weight tensor is represented by

$$
p(v)=\omega(e_1,v)e_1\cdots e_k.
$$

At $v=f_1$, its image under $\rho_v$ is a nonzero multiple of $f_1e_2\cdots e_k$. Thus the hook is not in the kernel. Equivariance and irreducibility now prove (1)–(3), including uniqueness.

## Actual multiplication image

Return to

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
D=L^s,\qquad E=\Lambda W,\qquad \mathsf A=E/(D),
$$

and put $k=q+1=2s+4$. Let $\alpha\in E^{q-1}$ lie in the established open on which

$$
C_\alpha:B=\mathsf A^{q-3}\hookrightarrow P^k,
\qquad
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod D
\tag{5}
$$

is injective. Define the actual linear compatibility space

$$
\mathcal L_\alpha
=\{u_1\in W^*\otimes B:
\rho_v C_\alpha(u_1(v))=0\text{ for every }v\in W\}.
\tag{6}
$$

This is exactly the second infinity condition for a putative linear polynomial kernel $u(\tau,v)=\tau u_0+u_1(v)$ after multiplication by $\tau$.

The two adjacent top degrees of $\mathsf A$ have the actual Lefschetz descriptions

$$
\begin{aligned}
\mathsf A^{2q-4}&=L^{s-1}P^k,\\
\mathsf A^{2q-5}&=L^{s-2}P^{k+1}\oplus L^{s-1}P^{k-1}.
\end{aligned}
\tag{7}
$$

When $s=1$, the first summand on the second line is absent. For $s\ge2$, primitiveness gives $L^{s-1}h=0$ for $h\in P^{k+1}$. Contracting this identity proves

$$
vL^{s-2}h=\frac1{s-1}L^{s-1}\iota_vh.
$$

Also $vL^{s-1}g\equiv L^{s-1}\pi_k(vg)\pmod D$. Consequently multiplication by the universal vector identifies $\mathsf A^{2q-5}$ injectively with $L^{s-1}\mathcal Z_k$. The injectivity follows from the two inequivalent embedded summands in (4); the same argument with only the second summand applies at $s=1$.

Combining this fact with (1) and (5) gives an exact characterization:

$$
\boxed{
u_1\in\mathcal L_\alpha
\quad\Longleftrightarrow\quad
\text{there is a unique }t\in\mathsf A^{2q-5}
\text{ such that }\alpha u_1(v)=vt\text{ in }\mathsf A.
}
\tag{8}
$$

All occurrences of $\alpha$ in (8) refer to the same actual coefficient.

## Socle quotient and forced family

Put $\mathsf Q=E/(D,\alpha)$, and let $\operatorname{Soc}(\mathsf Q)^r$ denote the classes in degree $r$ killed by every vector in $W$. Then

$$
\boxed{
0\longrightarrow E^{q-4}
\xrightarrow{\ w\mapsto(v\mapsto vw)\ }
\mathcal L_\alpha
\longrightarrow\operatorname{Soc}(\mathsf Q)^{2q-5}
\longrightarrow0.
}
\tag{9}
$$

To prove this, associate to $u_1$ the unique $t$ from (8), and then take its class modulo $\alpha\mathsf A^{q-4}$. Equation (8) says exactly that this class is in the stated socle. Conversely, for a representative $t$ of a socle class, every $vt$ belongs to $\alpha\mathsf A^{q-3}$. The injection (5) supplies a unique linear family $u_1(v)$ satisfying (8), proving surjectivity.

If $t=\alpha w$, then (8) and injectivity imply $u_1(v)=vw$. The map from $E^{q-4}=\mathsf A^{q-4}$ is injective. Indeed, if every $vw$ is a scalar multiple of $D$, each such scalar is zero: $D$ has no vector factor, since $vD\ne0$ for nonzero $v$ by Lefschetz injection. Thus $vw=0$ for every $v$, which forces $w=0$ in this degree. This proves (9). The same reasoning shows that multiplication by $\alpha$ is injective on $\mathsf A^{q-4}$, as also required by the kernel description.

In particular,

$$
\boxed{
\dim\mathcal L_\alpha
=\binom{3q-3}{q-4}
+\dim\operatorname{Soc}(E/(D,\alpha))^{2q-5}.
}
\tag{10}
$$

Therefore the linear infinity condition can never by itself exclude all nonzero leading families. The vector-Koszul family is unavoidable even on the generic multiplication-injection open. These leading families are not asserted to extend to kernels of the full quadratic pencil.

## Full pencil on the vector-Koszul family

Let $\gamma=\beta+z\alpha$ be balanced on $R=W\oplus\mathbb Cz$, and assume the actual column of $D$ is surjective, so its transposed row

$$
D:H_\gamma^q\hookrightarrow H_\gamma^{2q-3}
\tag{11}
$$

is injective. Consider a linear family whose infinity value belongs to the forced part of (9):

$$
u(\tau,v)=\tau u_0+vw,
\qquad u_0\in E^{q-3},\quad w\in E^{q-4}.
$$

Define

$$
a=\alpha u_0+\beta w\in E^{2q-4},
\qquad b=M(\beta u_0)\in E^q,
\qquad M=(D\wedge-)^{-1}.
$$

Direct multiplication, with the odd sign of $\beta$, gives

$$
(\tau\beta-v\alpha)u
=\tau(\tau\beta u_0-va).
$$

Thus the full equation $T_hu=0$ is equivalent to the three actual identities

$$
\boxed{
\beta b=0,\qquad
\beta M(va)+v\alpha b=0,\qquad
v\alpha M(va)=0
\quad\text{for every }v\in W.
}
\tag{12}
$$

Write $a=Dc+L^{s-1}p$ with $p\in P^k$. The last equation and the product of the middle equation with $v$ imply

$$
\alpha\rho_vp=\beta\rho_vp=0.
$$

Since $p$ is constant, the rank-one operators span the symplectic Lie algebra, so

$$
\boxed{\gamma\,\rho(\mathfrak{sp}(W))p=0.}
\tag{13}
$$

There is a concrete elimination in this reduction: $p=0$ forces the reduced linear family to vanish. Indeed, then $a=Dc$, and the middle equation in (12) becomes

$$
v(\alpha b-\beta c)=0\qquad\text{for every }v.
$$

The form in parentheses has degree $2q-1<\dim W$, so $\alpha b=\beta c$. Together with $\beta b=0$, this says that $b+zc$ is an actual $\gamma$-cycle. Moreover

$$
D(b+zc)=\gamma(u_0-zw).
$$

Row injection (11) forces $b+zc=\lambda\gamma$, because the incoming boundary in degree $q$ is the scalar line of $\gamma$. Balanced lower-degree injection then gives

$$
\gamma(u_0-zw-\lambda D)=0
\quad\Longrightarrow\quad u_0-zw=\lambda D.
$$

Hence $w=0$ and $u_0=\lambda D$, which is zero in the reduced source. Every nonzero full kernel in this leading family therefore yields a nonzero primitive $p$ satisfying (13), with

$$
p\in C_\alpha(B)+C_\beta(E^{q-4}),
\qquad
\beta w\equiv L^{s-1}C_\beta(w)\pmod D.
\tag{14}
$$

The same $\beta$ occurs in this image, in (12), and in (13). No generic-position replacement of the enlarged image is made.

## Scope

The linear symbol and the coefficient-image quotient are now exact. Any vanishing argument must first retain the forced family in (9), then use the full $\beta$ identities (12), or control the socle in (9). The zero-primitive branch of (12) is eliminated by the actual row injection. The remaining nonzero primitive branch (13)–(14), the socle term, and generic constant- or linear-kernel vanishing remain unresolved. No compatible quadratic-kernel vanishing or RC range follows from these results alone.
