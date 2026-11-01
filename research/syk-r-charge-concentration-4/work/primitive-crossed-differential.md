# The primitive crossed differential and the permutation obstruction

Date: 2026-11-01. Status: the exact differential criterion and the obstruction to an operator made only from three-factor permutations below have complete uniform derivations. They do not determine the full crossed radical or its actual antisymmetric lift. Independent review is pending.

The [entry](../ENTRY.md) was read in full. The accepted input is the complete matched embedding and canonical intersection in [primitive-next-embedding.md](primitive-next-embedding.md). No finite physical instance or numerical matrix rank is used.

## The complete radical is a polynomial differential kernel

Put $h\ge2$, $q=2h+1$, $U=\operatorname{Sym}^{2h}H$, and $S=\mathbb C[x_1,x_2,x_3]$. Use the matched Pfaffian vector $P$, the actual middle body inverse $\Phi_B^{-1}$, and the invariant quadratic $Q=x_1^2+x_2^2+x_3^2$ from the accepted embedding. Write

$$
\mathcal L_hR=Q\nabla R-2h\,xR,
\qquad
\Psi(R)^a=\Phi_B^{-1}\bigl(P_a(\partial)\mathcal L_hR\bigr),
\qquad R\in S_{2h-1}.
\tag{1}
$$

Here $a$ is an auxiliary index, and $\Phi_B^{-1}$ retains the full body quotient, including every lower harmonic correction. Choose an auxiliary orthonormal basis for its fixed invariant symmetric form.

A general element of $U\otimes K_+$ is uniquely represented by a tuple $T=(R_b)_{b=1}^q$ of degree-$(2h-1)$ scalar polynomials. Set

$$
Y_{ab}=\Psi(R_b)^a,
\qquad
Z_a=\sum_{b=1}^qP_bY_{ab}\in S_{2h}\otimes\mathbb C^3.
\tag{2}
$$

The representative for $Y_{ab}$ may be taken to be the explicit one in equation (13) of the accepted embedding. Define the scalar differential

$$
\mathcal D_hZ=x\cdot\Delta Z-2h\,\operatorname{div}Z
\in S_{2h-1}.
\tag{3}
$$

The Laplacian acts componentwise. The full crossed radical has the exact criterion

$$
\boxed{
T\in\operatorname{rad}\mathcal C
\quad\Longleftrightarrow\quad
\mathcal D_hZ_a=0\quad\text{for every }a.
}
\tag{4}
$$

To prove it, test $T$ against an arbitrary elementary parameter $e_a\otimes R$. The crossed pairing, its actual body inverse, and Fischer adjointness give

$$
\begin{aligned}
\mathcal C(T,e_a\otimes R)
&=\sum_b\mathscr F\bigl(Y_{ab},\Psi(R)^b\bigr)\\
&=\sum_b\left\langle Y_{ab},P_b(\partial)\mathcal L_hR\right\rangle_F\\
&=\left\langle Z_a,\mathcal L_hR\right\rangle_F.
\end{aligned}
\tag{5}
$$

Multiplication by $Q$ is Fischer adjoint to $\Delta$, and $\partial_i$ is Fischer adjoint to multiplication by $x_i$. Consequently

$$
\left\langle Z,Q\nabla R-2h\,xR\right\rangle_F
=\left\langle x\cdot\Delta Z-2h\,\operatorname{div}Z,R\right\rangle_F.
\tag{6}
$$

The Fischer pairing on $S_{2h-1}$ is nondegenerate, proving (4). In particular, the operator

$$
\boxed{
\mathfrak C_h(T)_a
=\mathcal D_h\left[
\sum_bP_b\,\Phi_B^{-1}
\bigl(P_a(\partial)\mathcal L_hR_b\bigr)
\right]
}
\tag{7}
$$

is a complete finite differential realization of the crossed form after raising the parameter index with the Fischer pairing. Its kernel is exactly the original crossed radical. It is not obtained by keeping only the leading harmonic term.

Formula (4) is independent of the representative of the body class. Indeed, a change of representative in (2) adds a Cartan relation to each $Y_{ab}$. Such a relation pairs to zero with every $P_b(\partial)\mathcal L_hR$, because those polynomials are the actual dual-body images of $\Psi(R)^b$. Equations (5)–(6) then show that the resulting change in $\mathcal D_hZ_a$ is zero.

The full raw second-compound kernel still requires the unique preceding first-factor lift to be antisymmetric in its two auxiliary positions. Criterion (4) determines only membership in the other first-factor image, exactly as the original crossed pairing does. It does not remove that final condition.

## The three-factor permutation algebra is too small

The accepted character theorem gives an equivariant isomorphism

$$
K_+\cong\Lambda^2U.
\tag{8}
$$

Choose any such isomorphism. This includes the concrete [binary Bezout identification](primitive-binary-polarization.md), whose complete harmonic normalization is explicit. Under every choice, the canonical spin-one subspace of $K_+$ goes to the unique spin-one summand

$$
\rho(\mathfrak{sl}_2)\subset\mathfrak{so}(U)\cong\Lambda^2U.
\tag{9}
$$

Use the invariant form of $U$ and its induced exterior form to raise an index of the transported crossed bilinear form on

$$
W=U\otimes\Lambda^2U.
$$

Denote the resulting endomorphism by $A_{\mathcal C}$. The following obstruction concerns ordinary permutations of the three copies of $U$ in $U^{\otimes3}$, with coefficients that may depend on $h$ but not on the vector.

**Permutation obstruction.** For every integer $h\ge2$, $A_{\mathcal C}$ does not belong to the compressed permutation algebra

$$
e\,\mathbb C[\mathfrak S_3]\,e\big|_W,
\qquad e=\frac{1-(23)}2.
\tag{10}
$$

The compression is essential: $W$ is not preserved by each individual three-factor permutation. The proof uses only the known canonical intersection and two elementary Schur projections. The diagonal $\operatorname{GL}(U)$ decomposition is multiplicity free:

$$
W=\Lambda^3U\oplus\mathbb S_{(2,1)}U.
\tag{11}
$$

Every operator in (10) commutes with this $\operatorname{GL}(U)$ action. It therefore has the form

$$
A=\lambda_3\pi_3+\lambda_{21}\pi_{21},
\tag{12}
$$

where the two $\pi$ are the projections in (11).

The canonical-intersection theorem in the accepted embedding is

$$
\operatorname{rad}\mathcal C\cap
\bigl(U\otimes\rho(\mathfrak{sl}_2)\bigr)
\cong\operatorname{Sym}^{2h+2}H.
\tag{13}
$$

Its highest vector has nonzero components under both projections in (11). To see this uniformly and explicitly, put $n=2h$, take $e_i=X^{n-i}Y^i$ for $0\le i\le n$, and let $v=e_0$. A highest vector of the spin-one summand of $\Lambda^2U$ is

$$
E_\wedge
=\sum_{i=0}^{h-1}(-1)^i\binom{n-1}{i}
e_i\wedge e_{n-1-i}.
\tag{14}
$$

Its weight is two. The raising operator $X\partial_Y$ kills it: if $a_i=(-1)^i\binom{n-1}{i}$, adjacent terms cancel by

$$
(n-1-i)a_i+(i+1)a_{i+1}=0,
$$

and the last remaining wedge has equal factors and vanishes. Thus $E_\wedge$ spans the required highest line in (9). The tensor

$$
t_0=e_0\otimes E_\wedge
\tag{15}
$$

is the highest vector in (13), so $A_{\mathcal C}t_0=0$.

First, $\pi_3t_0\ne0$. The coefficient of $e_1\wedge e_{n-2}$ in (14) is $-(n-1)$, which is nonzero; its factors are distinct for every even $n\ge4$. Consequently

$$
e_0\wedge E_\wedge\ne0.
\tag{16}
$$

This wedge is the alternating projection up to its nonzero normalization.

Second, $\pi_{21}t_0\ne0$. A nonzero pure tensor $v\otimes\omega\in U\otimes\Lambda^2U$ cannot be fully alternating. For example, in a basis starting with $v$, its first slot is supported only in that basis direction; full alternation with either of the other slots forces every coefficient to vanish. Equivalently, with

$$
j(u\wedge v\wedge w)
=u\otimes(v\wedge w)+v\otimes(w\wedge u)+w\otimes(u\wedge v),
$$

one has $\pi_3=\tfrac13j\circ\operatorname{wedge}$. Equation (16) supplies a nonzero first-slot-$e_1$ coefficient in $\pi_3t_0$, whereas $t_0$ has no such coefficient. Hence $t_0\ne\pi_3t_0$, proving the second assertion.

If $A_{\mathcal C}$ had the form (12), its vanishing on $t_0$ and these two nonzero projections would force

$$
\lambda_3=\lambda_{21}=0.
$$

It would therefore vanish on all of $W$. This contradicts (13): its right side has dimension $2h+3$, strictly smaller than

$$
\dim\bigl(U\otimes\rho(\mathfrak{sl}_2)\bigr)=3(2h+1),
$$

so the actual crossed form is not identically zero. This proves (10).

The argument is unchanged by nonzero independent rescaling of the odd-spin summands in (8). On the canonical spin-one summand such a change only rescales $t_0$.

## The retained obstruction

Equation (7) gives a precise starting point for a binary transvectant or pairwise-Casimir calculation of the full mixed radical. The permutation theorem rules out replacing it by scalar combinations of exchanges of three copies of $U$, or by a condition selecting only the two corresponding Schur summands. It does not rule out contraction diagrams, spin Casimirs, transvectants, or bracket divisibility that carries information beyond that permutation algebra.

No radical dimension, mixed-channel vanishing, antisymmetric-lift theorem, eta budget, or generic RC conclusion follows from these identities. The full body inverse in (7), and then the original antisymmetric lift condition, remain the substantive requirements.
