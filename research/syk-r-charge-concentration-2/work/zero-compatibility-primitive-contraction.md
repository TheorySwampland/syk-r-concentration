# Primitive contraction bound for zero compatibility

Date: 2026-10-23. Author: Lacia research team. Status: uniform theoretical bound, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank computation was used.

This note bounds the zero-compatibility part of the [four-column kernel](four-column-compatibility-net.md). The bound retains the actual image determined by the coefficient and its boundary correction. It does not replace that image by the full ambient joint annihilator, and it does not prove that the residual vanishes.

The subsequent [uniform witness](paired-cube-zero-compatibility-witness.md) proves full generic elimination of this residual for every odd $q\ge5$. The estimate below remains a separate tensor bound on the original residual image.

## Statement

Let

$$
q=2s+3\ge7,\qquad m=3q-1,\qquad n=m/2,
$$

and fix a symplectic form $\omega$ on $W=\mathbb C^m$. Write $L=\omega\wedge-$. Set

$$
\begin{aligned}
b&=\binom m{q-4}-m,\\
t&=\dim P^{q+3}
=\binom m{q+3}-\binom m{q+1},\\
c&=\dim P^{q+1}
=\binom m{q+1}-\binom m{q-1},\\
\lambda&=\frac{t}{t+c}.
\end{aligned}
\tag{1}
$$

Here $P^j$ denotes the primitive symplectic representation in degree $j$. For a generic ordered quartet $Q_1=\omega,Q_2,Q_3,Q_4$, chosen on the parameter open of the compatibility note, and generic $\beta$ on the common accepted coefficient open, let $Z_{\beta,Q}$ denote the subspace of the actual common-column kernel whose compatibility tensor is zero.

**Theorem.** One has

$$
\boxed{\qquad
\dim Z_{\beta,Q}
\le
\left\lfloor\lambda
\left\lfloor\lambda
\left\lfloor\lambda b\right\rfloor
\right\rfloor
\right\rfloor
\le\left\lfloor\lambda^3b\right\rfloor
<\frac{64}{125}\,b.
\qquad}
\tag{2}
$$

At $q=5$, the zero-compatibility subspace vanishes: the ambient map $L:\Lambda^{2q-4}W\to\Lambda^{2q-2}W$ is injective in that range.

The estimate concerns only zero compatibility. It does not bound the other possible compatibility nets or establish four-column separation.

## Actual residual image

For $s\ge2$, the Lefschetz decomposition gives the canonical direct sum

$$
\Lambda^{2q-4}W
=I_\omega\oplus T_\omega,
\qquad
I_\omega=L^{s-1}\Lambda^{q+1}W,
\qquad
T_\omega=\ker L|_{\Lambda^{2q-4}W}
=L^{s-2}P^{q+3}.
\tag{3}
$$

Let $\pi_\omega$ denote projection onto $T_\omega$ along $I_\omega$. The actual multiplication tensor induces

$$
M_\beta:
B_\omega:=
\Lambda^{q-4}W/L^{s-1}W
\longrightarrow T_\omega,
\qquad
[h]\longmapsto\pi_\omega(\beta h).
\tag{4}
$$

This is well-defined because $\beta L^{s-1}v=L^{s-1}\beta v\in I_\omega$. The $t=1$ case of [almost-Lefschetz boundary alignment](symplectic-almost-lefschetz.md) says that $M_\beta$ is injective on a nonempty coefficient open. Thus its actual image has dimension $b$.

For a zero-compatibility class, the unique common division primitive $h$ gives

$$
r=L^{s-1}a-\beta h,\qquad Q_i r=0\quad(1\le i\le4).
\tag{5}
$$

Since $Q_1=\omega$, the residual belongs to $T_\omega$. Projecting (5) along (3) gives the exact formula

$$
\boxed{\qquad r=-M_\beta([h]).\qquad}
\tag{6}
$$

The compatibility note proves that the map from the zero-compatibility class to $r$ is injective. Equations (4)--(6) therefore constrain those residuals to a specified $b$-dimensional image. The additional cycle condition on $r$ and the requirement that its lift $a$ be a $\beta$-cycle remain necessary; discarding them can only enlarge the space whose dimension is being bounded.

## Primitive contraction

Use the isomorphism

$$
P^{q+3}\longrightarrow T_\omega,
\qquad \rho\longmapsto L^{s-2}\rho,
$$

and write $E_\beta\subset P^{q+3}$ for the inverse image of $\operatorname{im}M_\beta$. Then $\dim E_\beta=b$.

For a quadric $Q$, let $Q^\sharp\in\Lambda^2W^*$ be its image under the symplectic identification, and write $N_Q=\iota_{Q^\sharp}$. The symplectic star intertwines multiplication by $Q$ with contraction by $Q^\sharp$. On the last vector $L^{s-2}\rho$ of the primitive string, its star is a nonzero scalar multiple of $\rho$. Consequently,

$$
\boxed{\qquad
Q\,L^{s-2}\rho=0
\quad\Longleftrightarrow\quad
N_Q\rho=0.
\qquad}
\tag{7}
$$

Contraction by $Q^\sharp$ commutes with contraction by $\omega^\sharp$, so $N_Q$ sends $P^{q+3}$ into $P^{q+1}$. A scalar multiple of $\omega$ contracts a primitive form to zero. Thus (7) comes from the actual equivariant tensor

$$
N:P^2\otimes P^{q+3}\longrightarrow P^{q+1}.
\tag{8}
$$

This tensor is nonzero: contract an isotropic primitive monomial of degree $q+3$ in two of its factors. All three slots in (8) are irreducible symplectic representations.

It follows from (6) and (7) that

$$
Z_{\beta,Q}
\hookrightarrow
E_\beta\cap\ker N_{Q_2}
\cap\ker N_{Q_3}
\cap\ker N_{Q_4}.
\tag{9}
$$

The rest of the proof bounds the right side while keeping $E_\beta$ fixed.

## A rank lemma for an actual contraction

The following elementary tensor lemma supplies a quantitative separation statement.

**Lemma.** Suppose a bilinear map $N:V\otimes T\to C$ has Hermitian inner products and an orthonormal basis $(v_i)$ of $V$ such that its operators $N_i=N_{v_i}$ satisfy

$$
\sum_iN_i^*N_i=\alpha I_T,
\qquad
\sum_iN_iN_i^*=\gamma I_C,
\qquad \alpha>0.
\tag{10}
$$

Write $t=\dim T$ and $c=\dim C$, so $\gamma/\alpha=t/c$. For every subspace $U\subset T$ of dimension $r$, some actual parameter $v\in V$ satisfies

$$
\operatorname{rank}(N_v|_U)
\ge\left\lceil\frac{c}{t+c}\,r\right\rceil.
\tag{11}
$$

To prove the lemma, put $A_i=N_i|_U$, let $z_i$ be independent standard complex Gaussian variables, and set

$$
X=\sum_i z_iA_i,\qquad G=X^*X,\qquad
H=\sum_iA_iA_i^*.
$$

The first identity in (10) gives $\mathbb E\operatorname{tr}G=\alpha r$. The two complex Gaussian pairings give

$$
\mathbb E\operatorname{tr}(G^2)
=
\operatorname{tr}\!\left(\sum_iA_i^*A_i\right)^2
+
\operatorname{tr}\!\left(\sum_iA_iA_i^*\right)^2
=\alpha^2r+\operatorname{tr}(H^2).
\tag{12}
$$

Moreover,

$$
0\le H=\sum_iN_iP_UN_i^*\le\gamma I_C,
\qquad \operatorname{tr}H=\alpha r,
$$

so $\operatorname{tr}(H^2)\le\gamma\alpha r$. If $R$ is the maximum rank of an actual $N_v|_U$, the positive semidefinite matrix $G$ satisfies $(\operatorname{tr}G)^2\le R\operatorname{tr}(G^2)$ pointwise. Taking expectations and using $\mathbb E(\operatorname{tr}G)^2\ge(\mathbb E\operatorname{tr}G)^2$ yields

$$
\alpha^2r^2
\le R\alpha^2r\left(1+\frac tc\right).
$$

This proves (11). The random variables are used only to prove existence through exact moments; no numerical sampling is involved.

For (8), choose invariant Hermitian inner products for a compact symplectic subgroup. Equivariance and irreducibility make both sums in (10) scalar. They are positive because (8) is nonzero. Thus the lemma applies to every subspace of $P^{q+3}$, including the actual residual image $E_\beta$.

## Three contractions and genericity

Start with $U_0=E_\beta$. Apply the lemma to $U_0$, then to its kernel under the chosen first contraction, and then to the remaining kernel. Each step admits an actual quadric for which

$$
\dim U_{i+1}
\le\dim U_i-
\left\lceil(1-\lambda)\dim U_i\right\rceil
=\left\lfloor\lambda\dim U_i\right\rfloor.
\tag{13}
$$

This proves the first bound in (2) for some triple. Rank openness then proves it for a generic triple. These parameters are actual quadrics: the primitive representative can be altered by a multiple of $\omega$ without changing its contraction on $P^{q+3}$.

The relevant stacked matrix

$$
\begin{pmatrix}
N_{Q_2}\\N_{Q_3}\\N_{Q_4}
\end{pmatrix}M_\beta
$$

has polynomial entries in the coefficient and the three quadrics, after fixing the quotient and primitive identifications. The constructed triple for one $\beta$ on the almost-Lefschetz open gives a nonempty rank open in the joint parameter space. Therefore one can first fix a generic quartet and then take $\beta$ on a nonempty coefficient open. This joint open intersects the compatibility note's other nonempty parameter opens and the established coefficient opens.

Finally, the exact dimension ratio is

$$
\frac tc
=
\frac{(4s+5)(4s+6)(s-1)}
{(2s+5)(2s+6)(s+1)}
=
\frac{2q(2q-1)(q-5)}
{(q+2)(q+3)(q-1)}
<4.
\tag{14}
$$

Each of the first two factors in the first expression is less than two, and the last is less than one. Hence $\lambda<4/5$, proving the final inequality in (2).

The same argument works for any number $k$ of additional quadrics, giving the upper bound $\lfloor\lambda^k b\rfloor$ on the corresponding zero-compatibility residual. This is a separation estimate for the residual component, not a statement that the other compatibility types disappear.

## Scope

The primitive-image description (6), the contraction identity (7), and the generic bound (2) use the same coefficient, symplectic form, and actual quadrics throughout. The argument supplies a smaller quantitative zero-compatibility remainder. It does not prove that this remainder is zero for three additional quadrics, nor does it establish the full four-column assertion or RC.
