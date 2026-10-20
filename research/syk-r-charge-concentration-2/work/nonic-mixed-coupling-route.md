# Nonic mixed coupling

Status: the newly allowed physical coefficient has explicit injective coupling channels, so the old full-Fano degree cut does not persist unchanged. This note also gives the first-order and second-order kernel reductions. It does not prove that the moving old kernels pair nondegenerately, or that the complete mixed grading reaches the target. No physical rank calculation was used for the local results below.

The separate [second-order pilot](nonic-mixed-second-order-result.md) records the attained rank for its character pair. The [higher-order reduction](nonic-mixed-coupling-higher-order.md) extends the algebraic protocol to two old kernels, exact moving-incoming removal, and further obstruction stages.

## Coefficient

Start with the old \(G_{11}\) grading and quotient its character group by

$$
v=(1,1,0,0,1).
$$

Write \(X,Y\) for the two full Fano regions, \(P,Q\) for the two projected regions, and \(x,y,z\) for the old spectator coordinates. The \(x,y\) charges are equal and nonzero; \(z\) is neutral. Put

$$
R=P\oplus Q\oplus\langle z\rangle,\qquad \dim R=15.
$$

The new invariant physical coefficients have the form

$$
C=C_0+xF_x+yF_y,
$$

where \(C_0\) has old character zero and \(F_x,F_y\in\Lambda^8(X\oplus Y\oplus R)\) have old character \((1,1,0,0)\). Thus the new terms couple old character spaces \(\chi\) and \(\chi+v\).

The relevant old forced sectors have one full-Fano character zero and the other equal to the distinguished character \(1\). Write

$$
A=E_{\mathrm{full},0},
\qquad M=E_{\mathrm{full},1}.
$$

Their local Hilbert functions are

$$
A(t)=1+7t^3+7t^4+t^7,
\qquad
M(t)=t+3t^2+4t^3+4t^4+3t^5+t^6.
$$

The old Hall subspace uses \(I=A^3\oplus A^7\). New coefficients have positive local degree in each full region, so they annihilate \(A^7\). On the opposite Hall subspaces, only the \(A^3\)-to-\(A^3\) channels remain.

## Actual local multiplication

In one full Fano region, choose coordinates

$$
z_0=e_1,\qquad
t_1=e_2e_3,\quad t_2=e_4e_5,\quad t_3=e_6e_7.
$$

Here the displayed coordinate labels are the seven nonzero vectors of \(\mathbb F_2^3\); all three pairs have character \(1\). Thus \(M^1=\langle z_0\rangle\) and \(M^2=\langle t_1,t_2,t_3\rangle\).

Split

$$
A^3=L\oplus T,
\qquad
L=\langle z_0t_1,z_0t_2,z_0t_3\rangle,
\qquad \dim T=4.
$$

The four basis monomials of \(T\) are the invariant Fano triples avoiding \(z_0\). Their complements after adjoining \(z_0\) give a basis \(m_1,\ldots,m_4\) of \(M^3\). Choose orientations so the pairing

$$
T\times M^3\longrightarrow\mathbb C,
\qquad
(a,m)\longmapsto\operatorname{top}(a z_0 m)
$$

is the identity.

The only local products relevant to \(A^3\) have degrees

$$
M^1M^3,\qquad M^2M^2,\qquad M^3M^1.
$$

The first and third span the four-dimensional part of \(A^4\) dual to \(T\). Products of distinct \(t_i,t_j\) span the other three-dimensional part, dual to \(L\). Together they span all of \(A^4\), so no nonzero element of \(A^3\) is annihilated by all new local coupling channels.

This is an assertion about literal exterior multiplication. It does not replace the physical coefficient tensor by a matrix with independently variable entries.

## Nondegenerate local channel

Use subscripts \(X,Y\) for the two full regions and define the actual degree-four coefficient

$$
\Omega=\sum_{r=1}^3 t_r^X t_r^Y.
$$

It has character \((1,1)\). Its pairing between

$$
L_X\otimes M_Y^2
\quad\text{and}\quad
M_X^2\otimes L_Y
$$

is an invertible \(9\times9\) matrix. Index source coordinates by \((i,j)\) and target coordinates by \((k,l)\). Up to a fixed overall orientation sign, the entry is one precisely when the same \(r\) completes both \(\{i,k\}\) and \(\{j,l\}\) to \(\{1,2,3\}\).

For \(i\ne j\), this pairs \((i,j)\) only with \((j,i)\). On the three diagonal indices, the matrix is

$$
\begin{pmatrix}
0&1&1\\
1&0&1\\
1&1&0
\end{pmatrix},
$$

whose determinant is two. The six off-diagonal indices form three invertible transposition blocks. Hence the full determinant is nonzero, with magnitude two.

There are two further exact channels:

* The degree-two coefficient \(z_Xz_Y\) pairs \(T_X\otimes M_Y^3\) perfectly with \(M_X^3\otimes T_Y\), a \(16\times16\) tensor product of the local perfect pairings.
* The degree-six coefficient \(\sum_{s=1}^4m_s^X m_s^Y\) pairs \(T_X\otimes M_Y^1\) perfectly with \(M_X^1\otimes T_Y\), a \(4\times4\) matrix.

## Physical degree-eight coupling

There is an invariant rank-fourteen two-form \(\omega\) on \(R\): use the six charged coordinate pairs in the two projected regions, together with a pair of their neutral coordinates. The last neutral coordinate is a spectator.

The actual allowed even form

$$
F=
z_Xz_Y\,\omega^3
+\Omega\,\omega^2
+\left(\sum_{s=1}^4m_s^X m_s^Y\right)\omega
\tag{1}
$$

has degree eight and character \((1,1,0,0)\). Therefore \(\delta C=yF\) is a permitted perturbation of old character \(v\).

The three channels above, with (1), give an injective pairing from \(xS\) to \(S'^*\), where

$$
\begin{aligned}
S={}&
(T_X\otimes M_Y^1)\otimes E^6(R)\\
&\oplus(L_X\otimes M_Y^2)\otimes E^5(R)\\
&\oplus(T_X\otimes M_Y^3)\otimes E^4(R),
\end{aligned}
$$

and

$$
\begin{aligned}
S'={}&
(M_X^1\otimes T_Y)\otimes E^7(R)\\
&\oplus(M_X^2\otimes L_Y)\otimes E^6(R)\\
&\oplus(M_X^3\otimes T_Y)\otimes E^5(R).
\end{aligned}
$$

All summands in \(xS\) and \(S'\) have physical degree eleven. The cross terms between the displayed channels vanish by local degree or by the \(L/T\) multiplication rules. Their remaining pairings are, respectively,

$$
\omega:E^6(R)\to E^8(R),\qquad
\omega^2:E^5(R)\to E^9(R),\qquad
\omega^3:E^4(R)\to E^{10}(R).
$$

Each is injective. On the fourteen-dimensional symplectic part this is the exterior Lefschetz injection; the remaining neutral coordinate gives the same statement one degree lower. Because \(\omega\) is invariant, injection holds separately in every projected-region character.

The total source dimension of this explicit coupled subspace is

$$
4\binom{15}{6}+9\binom{15}{5}+16\binom{15}{4}
=68887.
$$

This gives a concrete coefficient and exact injectivity on the stated physical subspace. It does not imply injectivity after projecting the target onto the old cohomology, which is the moving-kernel question.

## First-order kernel pairing

The following reduction identities hold over any field \(\mathbb k\) of characteristic different from two.

For a character pair \(\chi,\chi+v\), write the old alternating wall blocks as \(A_0,B_0\), and the physical perturbation cross block as \(G\). Then

$$
A(t)=
\begin{pmatrix}
A_0&tG\\
-tG^{\mathsf T}&B_0
\end{pmatrix}
$$

is the actual wall form for \(C_0+t\delta C\). On \(K=\ker A_0\) and \(L=\ker B_0\), the first-order pairing is

$$
\begin{pmatrix}
0&G|_{K\times L}\\
-(G|_{K\times L})^{\mathsf T}&0
\end{pmatrix}.
$$

Incoming boundaries pair to zero with old cycles because \(C_0\delta C+\delta C C_0=0\). Thus this first-order form descends to the old cohomology. Its nondegeneracy requires information about the actual \(C_0\)-dependent kernels; the local perfect channels alone do not establish it.

In the decomposition \(C_0=\beta+xy\gamma\), an old spectator-one vector \(x\kappa\) pairs under the new perturbation only with the spectator-zero component avoiding both \(x,y\), through \(F_y\). The corresponding statement for \(y\kappa\) uses \(F_x\). The spectator-zero component containing \(xy\) cannot contribute.

## Invertible partner and second order

If \(B_0\) is invertible, the first-order kernel pairing is zero, but exact elimination gives

$$
A_0+t^2G B_0^{-1}G^{\mathsf T}.
\tag{2}
$$

On a basis matrix \(K\) of \(\ker A_0\), define

$$
H_2=K^{\mathsf T}G B_0^{-1}G^{\mathsf T}K.
\tag{3}
$$

This matrix is alternating. If it has rank \(r\), the leading term of a suitable minor of (2), after eliminating an invertible complement of \(A_0\), gives

$$
\operatorname{rank}_{\mathbb k(t)}A(t)
\ge\operatorname{rank}A_0+\dim B_0+r.
$$

The leading determinant contains a nonzero rank-\(r\) minor of \(H_2\), with factor \(t^{2r}\). Thus the rank statement defines a nonempty open along the actual one-parameter coefficient family; it does not require arbitrary cross-block entries.

For an invertible old spectator-one partner, use the two spectator halves to write

$$
B_0=
\begin{pmatrix}0&B\\-B^{\mathsf T}&0\end{pmatrix},
\qquad
K^{\mathsf T}G=(U\ V).
$$

Then the same second-order form is

$$
H_2=V B^{-1}U^{\mathsf T}
-U B^{-\mathsf T}V^{\mathsf T}.
\tag{4}
$$

A perturbation using only \(xF_x\) or only \(yF_y\) makes one of \(U,V\) zero, so (4) vanishes. More generally, in matching body bases the degree-ten pairing on the twenty-nine-dimensional complement is symmetric; if \(F_x,F_y\) are proportional, (4) again vanishes. Thus the explicit one-sided perturbation (1), although injective on its stated physical channels, has zero second-order form in this particular configuration.

Also, both new terms annihilate every old spectator-zero vector containing \(xy\). Consequently (3) depends only on the projection of the old kernel to the component avoiding \(x,y\). A pure-\(xy\) old cycle is invisible to this perturbation. Determining whether such cycles contribute beyond incoming boundaries requires the actual degree-nine kernel of \(\beta\); the local channel calculation does not decide it.

For the proposed old-character pair \(64\) and \(1097=64+1033\), the retained certificates over \(\mathbb F_{251}\) give a \(452\)-dimensional kernel in the first block and an invertible second block. The first old character has ten degree-two incoming dimensions, and the second has none. The calculation and leading-minor argument can be performed over \(\mathbb F_{251}(t)\); the resulting nonzero polynomial minor then lifts to characteristic zero.

Every vector \(C_0u\), for \(u\) in the ten-dimensional first degree-two character, remains an exact kernel vector of the Schur matrix (2). Indeed, the incoming vector \((C_0+t\delta C)u\) has components \(C_0u\) and \(t\delta C\,u\). Eliminating the second component leaves the constant first component \(C_0u\). The identity \((\delta C)^2=0\) makes it a kernel vector of (2) for every \(t\). This identity does not by itself certify linear independence of these ten vectors at the stored specialization.

Independently of that specialization issue, the mixed family inherits generic incoming rank ten in this merged character from the old incoming-injection open. The resulting raw-nullity lower bound ten is a closed rank condition, hence holds throughout the family. Its vanishing minors are integer polynomial identities, so the same rank bound holds after reduction modulo \(251\).

Consequently (3) has rank at most \(452-10=442\). An actual nonzero minor of size \(442\) would attain the maximum and prove raw nullity ten for this merged character block on a nonempty physical coefficient open. This note supplies the implication, not the result of that separate calculation.
