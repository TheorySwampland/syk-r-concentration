# Pfaffian cone recursion and its corrected gauge

Date: 2026-10-28. Status: the full-family recursion, coefficient-derivation gauge, relative torsion bound, and first-wall pole reduction below have complete algebraic derivations; independent review is pending. They do not prove first-wall vanishing or a whole-family obstruction.

This continuation retains the actual coefficient family from [Pfaffian exterior transfer](pfaffian-exterior-transfer.md), every higher Pfaffian normal, and both terms of the one-site cone sequence. It uses no fixed normal-depth truncation, common-vector-factor specialization, or finite parameter rank calculation.

## Exact one-site recursion

Write $q=2h+1$ and split

$$
U=\mathbb Ce\oplus E,
\qquad\dim E=q-1,
\qquad\dim W=2q+3.
$$

Separate the actual skew matrix into its E block and its cross entries $\gamma_a\in\Lambda^2W$. With consistent contraction signs, put

$$
P=\exp(\Omega_E)\omega_E,
\qquad
\delta=\sum_a\gamma_a\iota_{u_a^*}.
$$

Then P is even of physical degree $q-1$, $\delta$ is an odd derivation of degree one with $\delta^2=0$, and the full Pfaffian form is

$$
\boxed{\Psi=eP+\delta P.}
\tag{1}
$$

Indeed, the cross-contraction part of $\Omega$ squares to zero because every term contains the e contraction, and it commutes with $\Omega_E$. Expanding its exponential proves (1), with no omission of higher normal terms.

Set

$$
Y=\eta+\delta P,
\qquad C=Y+eP.
\tag{2}
$$

The base space $E\oplus W$ has dimension $3q+2$. Since $\delta\eta=0$ and $\delta^2=0$, one has $\delta Y=0$. Thus $\delta$ anticommutes with $d_Y=Y\wedge-$.

## The cone retains its left term

The actual cone sequence at physical degree $q+1$ is

$$
\boxed{
0\longrightarrow
\operatorname{coker}(P:H_Y^1\to H_Y^q)
\longrightarrow H_C^{q+1}
\longrightarrow
\ker(P:H_Y^{q+1}\to H_Y^{2q})
\longrightarrow0.}
\tag{3}
$$

For example, writing an input as $a+eb$ gives

$$
C(a+eb)=Ya+e(Pa-Yb),
$$

which directly gives (3). The identity $Y-\eta=\delta P$ does not remove its cokernel.

There is a nonempty generic open of this actual family on which $H_Y^r=0$ for $r\le h+1$. To see this, set the cross coefficients $\gamma$ to zero. Then $Y=\eta$ on $E\oplus W$, and its cohomology is $\Lambda E\otimes H_\eta(W)$. The accepted full-generic $\eta$ window begins at degree $h+2$. Upper semicontinuity supplies the stated open in the actual family. In particular, $H_Y^1=0$ generically, so the left term in (3) is the entire group $H_Y^q$, whose vanishing has not been established for this restricted family.

At the chain level, the useful commutator is

$$
[\delta,P\wedge-]=(\delta P)\wedge-.
$$

On $H_Y$, this becomes

$$
[\delta_H,P_H]=-\eta_H.
\tag{4}
$$

This is a relation among actual induced operations, not an assertion that either the kernel or the cokernel in (3) vanishes.

## Why the bare gauge does not identify the cone

Introduce an even parameter t of physical degree $q-1$. On the base space, the identity

$$
\boxed{
t\delta+d_Y
=e^{-P/t}(t\delta+d_\eta)e^{P/t}}
\tag{5}
$$

holds over Laurent polynomials in t. The exponential is finite because P has positive exterior degree. Its proof is the derivation identity $\delta e^{P/t}=t^{-1}(\delta P)e^{P/t}$.

There are two distinct limitations. First, this gauge has poles at $t=0$, where the desired differential is $d_Y$. Second, P is no longer a chain map for the deformed base differential:

$$
[t\delta+d_Y,P\wedge-]=t(\delta P)\wedge-.
\tag{6}
$$

Equivalently, extending $\delta$ by $\delta e=0$ gives

$$
\boxed{(d_C+t\delta)^2=-t\,(e\delta P)\wedge-.}
\tag{7}
$$

Thus simply adjoining the old cone map P to (5) does not even give a differential. This is a chain-level obstruction before any cohomology comparison or physical grading is considered.

## A coefficient derivation corrects the full cone

Retain the scalar coefficients of the actual two-forms as polynomial variables. Let $E_\gamma$ count the cross-entry coefficients, let $E_\beta$ count the E-block two-form coefficients, and let $N_E$ count exterior E degree. Define the even derivation

$$
\mathcal A=E_\gamma+N_E+2E_\beta.
\tag{8}
$$

It acts trivially on e, on W vectors, and on the independent $\eta$ coefficients. Directly on the generators,

$$
[\mathcal A,\delta]=0,
\qquad\mathcal A P=(q-1)P.
\tag{9}
$$

The first equality reflects the compensating weights of a cross coefficient and an E contraction. The second follows termwise: a term of P with k E-block coefficients has E degree $q-1-2k$.

Now put

$$
\boxed{\mathcal Q=\delta+\frac{e}{q-1}\mathcal A.}
\tag{10}
$$

This is an odd derivation of physical degree one on polynomial parameter sections. Since $\delta e=0$, $\mathcal A e=0$, and (9) holds,

$$
\boxed{
\mathcal Q^2=0,
\qquad \mathcal QP=\delta P+eP=\Psi,
\qquad \mathcal Q\eta=0.}
\tag{11}
$$

Consequently $\mathcal Q C=0$ and

$$
\{\mathcal Q,d_C\}=0.
$$

This operation preserves cycles and incoming boundaries of the complete actual family. It is not an exterior operator at a single fixed parameter: the Euler derivatives in (8) are essential.

The corrected full-cone deformation is therefore a genuine differential,

$$
\mathcal D_t=d_C+t\mathcal Q,
$$

and its exact gauge is

$$
\boxed{
\mathcal D_t
=e^{-P/t}(d_\eta+t\mathcal Q)e^{P/t}.}
\tag{12}
$$

This follows immediately from $\mathcal QP=\Psi$. In block form, the corrected cone map is $P+t\mathcal A/(q-1)$; its Euler term cancels the defect (6). All higher Pfaffian normals remain present.

## Polynomial coefficient weight and deformation torsion

On polynomial coefficient sections, $\mathcal A$ has nonnegative integral weights. Its weight-zero subspace consists of forms on $W\oplus\mathbb Ce$ with coefficients depending only on the $\eta$ parameters. On positive weight, the identity

$$
\{\mathcal Q,\iota_{e^*}\}
=\frac{\mathcal A}{q-1}
\tag{13}
$$

gives a contraction. Since $d_\eta$ anticommutes with $\iota_{e^*}$ and preserves $\mathcal A$ weight, the same argument gives

$$
H(d_\eta+\mathcal Q)
\cong H_\eta(W)\otimes\Lambda\langle e\rangle
\tag{14}
$$

on this polynomial section complex. By (12), the same ungraded, or physical-degree-modulo-$(q-1)$, statement holds for $d_C+\mathcal Q$. The right side is generally nonzero. It is not the ordinary physical cohomology $H_C^p$.

There is a uniform torsion statement before inverting t. Let $\mathcal I$ be the kernel of the weight-zero augmentation that sets all E variables and all $\beta,\gamma$ coefficient variables to zero. It is preserved by $\mathcal D_t$. On positive $\mathcal A$ weight define

$$
H_{\mathcal A}=(q-1)\mathcal A^{-1}\iota_{e^*}.
$$

Then

$$
\{d_\eta+t\mathcal Q,H_{\mathcal A}\}=tI.
$$

Conjugate this homotopy by $e^{P/t}$. If

$$
R_q=\left\lfloor\frac{3q+2}{q-1}\right\rfloor,
$$

then $P^{R_q+1}=0$ because P lives on $E\oplus W$. The conjugated homotopy has a pole of order at most $R_q$, not twice that order. Indeed, on a weight-a input,

$$
\mathcal A^{-1}P^l
=P^l(\mathcal A+l(q-1))^{-1},
$$

so a term with l powers of P to its right and r to its left is a scalar function of $\mathcal A$ times $P^{r+l}$. Multiplying the conjugated homotopy by $t^{R_q}$ makes it polynomial. Hence

$$
\boxed{
t^{R_q+1}H(\mathcal I[t],\mathcal D_t)=0.}
\tag{15}
$$

In particular, $t^4$ annihilates this relative deformation homology for every odd $q\ge7$; for $q=5$, the displayed bound is $t^5$.

This statement retains arbitrary polynomial degree in the actual two-form coefficients. It does not imply that the special fiber at $t=0$ is acyclic: the relative homology is precisely supported there. Also, $\mathcal Q$ is not linear over the two-form parameter ring. After passing to its fraction field it extends by the quotient rule, but the nonnegative-weight augmentation and (14)--(15) cannot be transported by an ordinary flat-base-change argument.

## Physical degree and a first-wall pole reduction

Assigning $\deg t=q-1$ makes (12) homogeneous of total extended physical degree. It does not preserve one ordinary exterior degree after forgetting t. For $q\ge7$ and a weight-zero $\eta$-cycle a of ordinary degree $q+1$, the Laurent lift is

$$
e^{-P/t}a
=a-\frac{Pa}{t}+\frac{P^2a}{2t^2}.
\tag{16}
$$

The three numerators have physical degrees $q+1$, $2q$, and $3q-1$. Higher terms vanish by dimension. Thus an identification of (16) with a degree-$(q+1)$ class would discard two distinct physical degrees and use a map singular at the desired fiber.

The top pole does not provide a uniform obstruction. There is a nonempty generic open of the actual full Pfaffian family on which

$$
H_C^r=0\quad(r\le h+2).
\tag{17}
$$

For this statement, specialize all matrix entries to zero: $C_0=\omega_U+\eta$, whose cohomology is $H_{\omega_U}(U)\otimes H_\eta(W)$. The first factor begins in degree one and the second in degree $h+2$, so the total begins in degree $h+3$. Upper semicontinuity gives (17) inside the actual family. This is a valid family witness, not an import of the full coefficient-space rank stratum.

In particular $H_C^4=0$ for odd $q\ge5$, and top-wedge duality gives $H_C^{3q-1}=0$. The top numerator in (16) is a C-cycle. On this generic open choose b of degree $2q-1$ such that

$$
Cb=\tfrac12P^2a.
$$

Subtracting $\mathcal D_t(t^{-2}b)$ from (16) leaves the cohomologous Laurent cycle

$$
a-\frac{Pa+\mathcal Qb}{t}.
\tag{18}
$$

After multiplication by t, it is a polynomial $\mathcal D_t$-cycle of extended physical degree $2q$, inside the allowed first-wall window. Thus this leading-pole mechanism is compatible with RC; it does not force a surviving degree-$(q+1)$ class.

The b in this argument may depend rationally on the actual coefficients. The quotient-rule extension of $\mathcal Q$ is therefore retained in (18). No fixed-parameter exterior homotopy is inferred from its Euler derivatives.

## Relation to the Tor-two primitive

The [actual second-transfer formula](pfaffian-second-transfer.md) asks for a unique low exterior primitive of the actual $\eta$ relation $D_\eta y=-T_1x$. The Laurent gauge in (12) produces a different deformation, involving the coefficient derivation $\mathcal Q$, and its numerators in (16) lie in high physical degrees. They cannot be substituted for that low primitive without a filtered comparison identifying the two deformations.

The corrected gauge supplies a concrete square-zero operation on universal parameter sections, an exact full-cone deformation, and the uniform torsion bound (15). The left cokernel (3), the physical special fiber, and the coupled Tor-two/Tor-three corrections remain. Neither their vanishing nor a uniform nonzero class follows from these identities alone.
