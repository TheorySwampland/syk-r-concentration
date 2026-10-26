# Fixed-column kernel and restricted pencil torsion

Date: 2026-10-27. Author: Lacia research team.

Status: exact low-degree consequence of the established generic fixed-column generator theorem, an injective reduction of actual linear saturation to restricted-pencil torsion, and an exact polynomial-degree transfer to the homogeneous secondary matrix, awaiting independent review. The first unresolved universal-vector kernel on the fixed-column kernel is a compatible raw cubic problem. The restricted degree-two torsion is not excluded.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or independent recheck of an unchanged theorem is used.

## Actual column

Let $q\ge5$ be odd, $\dim R=3q-2$, $E=\Lambda R$, and $S=\operatorname{Sym}(R^*)$. Write $x\in S_1\otimes R$ for the universal vector and $K=\operatorname{Frac}(S)$. For a balanced coefficient $\gamma$, put

$$
H=H_\gamma,\qquad A=H^q,\qquad B=H^{q+1}.
$$

Fix an actual surjective column $D:B\twoheadrightarrow A^*$ of exterior degree $q-3$. Its transpose $D:A\hookrightarrow H^{2q-3}$ is injective. Define

$$
\begin{aligned}
K_0&=\ker(D:B\to A^*),\\
\mathcal T_{D,e}
&=\ker\bigl[S_e\otimes A\xrightarrow{\ L_D(x)=Dx\ }S_{e+1}\otimes A^*\bigr],\\
(\mathscr K_\gamma)_e
&=\ker\bigl[S_e\otimes A\xrightarrow{x}S_{e+1}\otimes B\bigr].
\end{aligned}
\tag{1}
$$

Use the nonempty generic coefficient open supplied by the [joint socle injection and vanishing theorem](20261027-joint-socle-generator-injection.md#generic-generator-vanishing), together with the [joint strong-symbol theorem](20261027-joint-strong-symbol-socle.md). On this open,

$$
G_D=H^{q+2}/RK_0=0,
\qquad \mathcal T_{D,1}=0,
\qquad \operatorname{Ann}_H(D)=EK_0.
\tag{2}
$$

These are inputs from the cited theorem. The arguments below do not assert that generation of this annihilator alone gives a full linear resolution.

## The first remaining kernel degree

Set

$$
\mathcal U_{D,d}
=\ker\bigl[S_d\otimes K_0\xrightarrow{x}S_{d+1}\otimes H^{q+2}\bigr].
$$

For every $d\ge1$, there is an exact identification

$$
\boxed{
\mathcal U_{D,d}\cong
\mathcal T_{D,d-1}/(\mathscr K_\gamma)_{d-1}.
}
\tag{3}
$$

Indeed, the [interior polynomial exactness theorem](20261025-fixed-column-generator-layer.md#interior-polynomial-exactness), at exterior degree $q+1$, writes every $z\in\mathcal U_{D,d}$ as $z=xa$ with $a\in S_{d-1}\otimes A$. The condition $z\in S_d\otimes K_0$ is exactly $Dxa=0$, and the ambiguity in $a$ is exactly $(\mathscr K_\gamma)_{d-1}$. This proves (3).

There is no degree-zero kernel on $K_0$, since $H$ has no socle in degree $q+1$. Also $\mathcal T_{D,0}=0$: if $Dxa=0$ for a constant $a$, then $Da$ is a socle vector in degree $2q-3$, so it is zero, and the actual row injection gives $a=0$. Together with (2), equation (3) gives

$$
\boxed{
\mathcal U_{D,0}=\mathcal U_{D,1}=\mathcal U_{D,2}=0,
\qquad
\mathcal U_{D,3}\cong
\mathcal T_{D,2}/(\mathscr K_\gamma)_2.
}
\tag{4}
$$

The quotient in (4) is essential. The actual principal quadratic kernel $(\mathscr K_\gamma)_2$ always lies in $\mathcal T_{D,2}$, including its full scalar quadratic extension. Thus vanishing of the whole quadratic pencil kernel is not the appropriate target.

## Actual linear saturation inside restricted torsion

Take a nonzero actual $b\in K_0$. Retain the literal multiplication map and its kernel

$$
b:A\longrightarrow E_{2q+1},\qquad
\widehat B=bA,\qquad C_b=\ker(b:A\to\widehat B).
$$

They are independent of incoming principal boundary representatives, because $\gamma b=0$. Put

$$
\begin{aligned}
M&=\ker\bigl[S\otimes\widehat B\xrightarrow{x}S(1)\otimes E_{2q+2}\bigr],\\
P&=b\mathscr K_\gamma,\qquad
N=P_K\cap(S\otimes\widehat B),\\
G&=\{c\in E_{2q}:Rc\subseteq\widehat B\}.
\end{aligned}
\tag{5}
$$

The first-colon identification gives $G\cong M_1$, by $c\mapsto xc$. In particular $N_1$ is a subspace of $G$ under this identification. The saturation in (5) is with respect to all nonzero polynomials, not merely the irrelevant ideal.

Define the actual restricted-pencil cokernel

$$
Z_{D,C_b}
=\operatorname{coker}\bigl[
S(-1)\otimes C_b\xrightarrow{\ L_D(x)\ }S\otimes A^*
\bigr].
\tag{6}
$$

**Proposition.** There is a canonical linear injection

$$
\boxed{
\iota_D:G\hookrightarrow (Z_{D,C_b})_2,
\qquad
\iota_D(N_1)\subseteq
\operatorname{tors}_S(Z_{D,C_b})_2,
}
\tag{7}
$$

where $\operatorname{tors}_S(Z)=\ker(Z\to Z_K)$ denotes the full polynomial torsion submodule.

For $c\in G$, choose $a(x)\in S_1\otimes A$ such that $ba(x)=xc$, and define

$$
\iota_D(c)=[Dxa(x)].
\tag{8}
$$

Such a linear lift exists by choosing a constant linear section of $b:A\to\widehat B$. Two lifts differ by $S_1\otimes C_b$, exactly the degree-two relations of (6), so (8) is canonical. If (8) is zero, subtract a lift in $S_1\otimes C_b$ to obtain an element of $\mathcal T_{D,1}$. Equation (2) makes it zero. Thus $xc=0$ universally and hence $c=0$, proving injectivity.

If $c\in N_1$, then $xc\in P_K=b(\mathscr K_\gamma)_K$. Therefore

$$
a(x)=k(x)+a_C(x),
\qquad
k(x)\in(\mathscr K_\gamma)_K,
\qquad a_C(x)\in K\otimes C_b.
$$

The pencil kills $k(x)$, since $xk(x)=0$ in principal cohomology. Hence $Dxa(x)=Dxa_C(x)$ over $K$, proving the torsion assertion in (7).

Equation (7) does not identify all torsion in (6) with $N_1$. In particular, the rational kernel of $L_D$ may be larger than $(\mathscr K_\gamma)_K$. Nor does the absence of a degree-one kernel of the unrestricted pencil imply the absence of degree-two torsion in this restricted cokernel. The remaining sufficient condition for eliminating linear saturation is the actual assertion $\operatorname{tors}_S(Z_{D,C_b})_2=0$.

## Exact transfer to the homogeneous secondary matrix

For the fixed symplectic column used in (2), write

$$
q=2s+3,\qquad R=W\oplus\mathbb Cz,\qquad
D=\Omega^s,\qquad \gamma=\beta+z\alpha,\qquad x=v+\tau z.
$$

Let

$$
M_D=(D:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W)^{-1},
\quad \beta_h=\tau\beta-v\alpha,
\quad T_h=\beta_hM_D\beta_h.
$$

For every $e\ge1$, define $\mathcal Z_{e+1}\subset S_{e+1}\otimes\Lambda^{q-3}W$ by the same literal infinity conditions as in the [compatible quadratic-kernel theorem](20261025-quadratic-infinity-kernel.md#two-compatibility-conditions):

$$
T_h\xi=0,\qquad
v\xi(0,v)=0,\qquad
v h_\xi(0,v)=0,
\qquad h_\xi=-\frac{M_D(\beta_h\xi)}{\tau}.
\tag{9}
$$

The middle condition makes $h_\xi$ polynomial, of polynomial degree $e+1$. Then

$$
\boxed{
\mathcal T_{D,e}/(\mathscr K_\gamma)_e
\cong \mathcal Z_{e+1}/(\tau D S_e)
\qquad(e\ge1).
}
\tag{10}
$$

Here is the degree-preserving extension of the reconstruction. Choose a literal cycle $a\in S_e\otimes\operatorname{Ann}(\gamma)^q$ representing a pencil kernel. The lower principal injection supplies the unique

$$
p\in S_{e+1}\otimes E_{q-2},\qquad Dxa=\gamma p.
$$

One has $xp=0$, so polynomial Koszul exactness writes $p=xu$ with $u\in S_e\otimes E_{q-3}$. Splitting $u=u_0+zu_1$ and $a=a_0+za_1$ gives

$$
\xi=\tau u_0-vu_1\in S_{e+1}\otimes\Lambda^{q-3}W,
\qquad h=\tau a_0-va_1,
\qquad \tau Dh=-\beta_h\xi.
\tag{11}
$$

The literal cycle equation gives all three conditions in (9). Changing $a$ by an incoming boundary $\gamma\lambda$, with $\lambda\in S_e$, changes $\xi$ by $-\tau D\lambda$. This retains the full scalar boundary space in (10).

Conversely, the two infinity conditions in (9) give degree-$e$ Koszul lifts $u$ and $a$ satisfying (11). The equation $T_h\xi=0$ implies $x\gamma a=0$. Thus

$$
\gamma a=xr,
\qquad r\in S_{e-1}\otimes E_{2q-1}.
$$

The fixed balanced inverse $\Gamma^{-1}:E_{2q-1}\to E_{q-1}$ corrects $a$ to $a+x\Gamma^{-1}r$, a literal cycle with the same $xa$. The remaining equality $Dxa=\gamma p$ follows exactly as in the cited reconstruction: the difference has zero $z$-component, is killed by $x$, and hence is zero.

If $\xi=0$, (11) gives $xa=0$ literally. After quotienting by scalar boundaries, this yields $(\mathscr K_\gamma)_e$. Conversely, every class in $(\mathscr K_\gamma)_e$ has a representative with $xa=0$ literally: if $xa=\gamma p_1$, then the lower injection gives $xp_1=0$, so $p_1=x\lambda$ for a scalar polynomial $\lambda\in S_e$; replacing $a$ by $a+\gamma\lambda$ removes that boundary. This proves the kernel assertion in (10), and the reconstruction proves surjectivity.

Combining (4) and (10) gives the exact first remaining target

$$
\boxed{
\mathcal U_{D,3}
\cong\mathcal T_{D,2}/(\mathscr K_\gamma)_2
\cong\mathcal Z_3/(\tau D S_2).
}
\tag{12}
$$

Thus this kernel requires control of compatible raw cubic data. A vanishing theorem for raw polynomial degree one, including one valid for $q\ge23$, does not establish (12) by degree transfer. The established generator theorem controls $\mathcal Z_2/(\tau D S_1)$; it supplies no assertion here about the cubic quotient. Neither (12) nor the separate restricted torsion in (7) has been eliminated, and no projected $9\rho$ bound or new RC range follows from these reductions alone.
