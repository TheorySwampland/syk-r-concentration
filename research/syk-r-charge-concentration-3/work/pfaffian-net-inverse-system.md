# Matrix inverse systems for a general ternary Pfaffian net

Date: 2026-10-28. Status: the image and inverse-system theorem below is proved for every ternary linear Pfaffian net satisfying the stated height-three condition. No exterior-specialization rank or second-compound injection is inferred.

The unit [entry](../ENTRY.md) was reread in full. This note extends the accepted [spin-factor inverse system](spin-compound-factor-inverse.md) by using the complete factor socle and scalar Frobenius pairing. It keeps the actual coefficient matrices and the actual factor presentation. No independent audit or finite parameter rank calculation is used.

## The allowed coefficient net

Let $q=2h+1$, $h\ge2$, and let U have dimension q. Put $S=\mathbb C[x_1,x_2,x_3]$. Take an arbitrary linear alternating matrix

$$
\Omega(x)=x_1A_1+x_2A_2+x_3A_3,
\qquad A_a\in\Lambda^2U^*.
$$

Let $P=(P_1,\ldots,P_q)$ be its signed maximal Pfaffian vector, and assume

$$
\boxed{\operatorname{ht}(P_1,\ldots,P_q)=3.}
\tag{1}
$$

Equivalently, Omega has rank $2h$ at every nonzero point of the ternary parameter space. Set $I=(P)$ and $A=S/I$.

The actual Pfaffian resolution is minimal, because its nonzero entries have positive degree. Hence its q degree-h generators are linearly independent. In particular

$$
\operatorname{span}\{P(x):x\in\mathbb C^3\}=U.
\tag{2}
$$

The scalar algebra A is Artinian Gorenstein with socle degree $t_A=2h-2$. Let $\Phi(y)$ be its homogeneous inverse form, normalized by its Frobenius functional, so $I=\operatorname{Ann}\Phi$.

The space of matrices satisfying (1) is a nonempty open in the full space of three alternating coefficient matrices: the spin net supplies an actual point. No condition that the matrices form an $\mathfrak{sl}_2$ representation is imposed in this note.

## The full factor survives the restriction

For $0\le i\le h-1$, let $V_i=\Lambda^iU$, and let $M_i$ be the actual restricted factor with first map $D_i(\Omega)$ from the [cofactor construction](spin-compound-factor-inverse.md). Its universal coefficient module is Cohen--Macaulay of codimension three and is annihilated by the universal Pfaffian ideal. Condition (1) makes the linear equations cutting out this ternary net a full parameter sequence on that module. They are therefore regular, and the actual pure resolution restricts without higher base-change Tor.

Consequently $M_i$ is finite length, generated in degree zero by $V_i$, and is level with its entire socle in degree

$$
t_i=2h-i-2,
\qquad \dim\operatorname{Soc}M_i=\dim V_i.
\tag{3}
$$

This regular restriction concerns only the polynomial coefficient ring and its actual factor. It does not assert that substitution of exterior two-forms is flat.

## The actual cofactor pairing

Retain the full degree-i cofactor inverse $\mathscr R_i(\Omega)$, including its trace components. The accepted polynomial identities are

$$
\mathscr R_iD_i=\varepsilon_i\,\iota_P,
\qquad
\mathscr R_i^{\mathsf T}=(-1)^i\mathscr R_i,
\tag{4}
$$

where $\varepsilon_i\ne0$ is a fixed volume sign. At rank $2h$,

$$
\ker\mathscr R_i=P\wedge\Lambda^{i-1}U
\quad(i\ge1),
\qquad \mathscr R_0=1.
\tag{5}
$$

Define the matrix inverse form

$$
\boxed{\mathcal T_i(y)=\mathscr R_i(\Omega(\partial_y))\Phi(y).}
\tag{6}
$$

It has degree $t_i$ and transpose parity $(-1)^i$. Its apolar pairing is exactly

$$
\mathcal B_i(F,G)
=\ell_A\bigl(F^{\mathsf T}\mathscr R_i(\Omega)G\bigr),
\qquad \deg F+\deg G=t_i.
\tag{7}
$$

By (4), the true presentation image $D_i$ annihilates this pairing: the resulting coordinates lie in I. Therefore there is a surjection

$$
M_i\longrightarrow
N_i:=(S\otimes V_i)/\operatorname{Ann}\mathcal T_i.
\tag{8}
$$

The perfect scalar Frobenius pairing identifies the same quotient with the actual image of $\mathscr R_i$ on A. Thus (8) is an actual image map, with every presentation relation retained.

## Constants and the complete level socle force equality

Suppose a constant $v\in V_i$ annihilates the pairing (7). Scalar Frobenius nondegeneracy gives

$$
\mathscr R_i(\Omega)v=0\quad\text{in }A\otimes V_i^*.
$$

The entries of this expression have degree i, whereas I has no nonzero element below degree h. Since $i\le h-1$, it is a literal polynomial identity over S. For $i\ge1$, equation (5) implies

$$
P(x)\wedge v=0\qquad(x\ne0).
$$

Together with (2), this says $u\wedge v=0$ for every $u\in U$. Since $i<q$, it forces $v=0$. The case $i=0$ follows directly from $\mathscr R_0=1$.

Hence the degree-zero catalecticant of $\mathcal T_i$ has full rank $\dim V_i$. Transpose parity gives the same rank for the degree-$t_i$ quotient map in (8). By (3), this is the full socle dimension of $M_i$. The kernel of (8) is a graded submodule of a finite-length level module; if it were nonzero, it would intersect the socle. The quotient map is already injective on that full socle, so its kernel is zero.

We obtain the theorem

$$
\boxed{
M_i\cong
(S\otimes V_i)/\operatorname{Ann}\!\left[
\mathscr R_i(\Omega(\partial))\Phi
\right]
\cong
\operatorname{im}\left[
\mathscr R_i(\Omega):A\otimes V_i
\longrightarrow A(i)\otimes V_i^*
\right],
\quad0\le i\le h-1.}
\tag{9}
$$

The argument does not require a positive real form, a harmonic basis for P, or a scalar inverse form equal to a power of a quadric. The only scalar hypotheses are the actual ternary linear net and (1). The complete socle, rather than matching pure shifts alone, is what proves equality.

## Consequence and retained specialization gap

For $i=1$, formula (9) gives the matrix potential $\Omega(\partial)\Phi$ and the exact image of Omega on A. The [conormal bridge](spin-image-conormal-bridge.md) therefore applies to these general nets as well: $C\cong(I/I^2)(h)$, $I^2=(x_1,x_2,x_3)^{2h}$, and the explicit image-kernel resolution retains the same Omega and P.

One may now substitute the three fixed actual body forms $B_+,B_0,B_-$ into an arbitrary net satisfying (1). The [strong cubic eta theorem](pfaffian-second-primitive.md) is already uniform over every alternating matrix with entries in that body three-space, for $q\ge9$. The [canonical eta injection](pfaffian-canonical-second-eta.md) also holds on a nonempty open of these arbitrary triples, by its actual matched witness and rank openness.

Thus the scalar-factor algebra and the eta repair permit a larger candidate family than relative spin-plane reparametrizations. This does not establish a body-Tor rank for that larger family. The actual derived tensor, the conormal corrections, the noncanonical first-image intersection, and the complete eta connecting maps remain necessary. No full second-compound or RC conclusion follows merely from (9).
