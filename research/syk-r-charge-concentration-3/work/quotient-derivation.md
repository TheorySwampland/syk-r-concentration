# Exact obstruction to lifting an upper quotient derivation

Date: 2026-10-28. Status: complete algebraic reduction, awaiting independent review. The [entry](../ENTRY.md) was read in full. No finite parameter enumeration or numerical rank calculation is used.

At the first uniform wall $N=3q+3$, the upper quotient-lifting problem has a forced $N$-dimensional obstruction. After removing it, the remaining obstruction is the dual of an explicit contraction kernel on $H_C^{q+1}$. That kernel always contains a canonical copy of $H_C^{q+1}$ itself. The actual coefficient derivatives of a nonzero upper class pair nontrivially with this copy. Thus a quotient lift cannot be inferred from the proved unquotiented extension theorem: the lifting obstruction already retains the missing cohomology exactly.

The lower-gap statement is reused from the [inherited result](../../syk-r-charge-concentration-2/output/RESULT.md#inherited-boundary). The [unquotiented extension theorem](veronese-derivation-extension.md) and the [upper relation-socle reduction](relation-string-consequence.md) are used with their stated scope. The present note develops the quotient obstruction, without rechecking those arguments.

## General relation presentation

Let $q\ge3$ be odd, let $E=\Lambda V$, and write

$$
A=\Lambda^qV,\qquad F=\bigoplus_{k\ge0}\Lambda^{kq}V,
\qquad Q=E/(C),\qquad J=(C).
$$

The quadratic presentation proved in the extension note is

$$
F=\Lambda(A)/(\mathcal R),\qquad
\mathcal R=\ker\bigl(\Lambda^2A\longrightarrow\Lambda^{2q}V\bigr).
\tag{1}
$$

For a desired generator-image degree $p$, put

$$
\Delta_p:\operatorname{Hom}(A,E^p)\longrightarrow
\operatorname{Hom}(\mathcal R,E^{p+q}),
$$

$$
(\Delta_pu)(D\wedge_A E)=D u(E)-E u(D).
\tag{2}
$$

For a general relation, (2) means the corresponding linear sum. A map on $A$ defines a physical-degree $p-q$ superderivation of $F$ precisely when (2) vanishes. The super-Leibniz rule changes (2) only by the common sign $(-1)^{p-1}$.

Consequently the exact obstruction space for quotient derivations of that degree is

$$
\boxed{
\mathcal O_C^p
=\frac{\operatorname{im}\Delta_p\cap
\operatorname{Hom}(\mathcal R,J^{p+q})}
{\Delta_p\operatorname{Hom}(A,J^p)}.}
\tag{3}
$$

In particular there is an exact sequence

$$
\operatorname{Der}^{p-q}(F,E)
\longrightarrow\operatorname{Der}^{p-q}(F,Q)
\longrightarrow\mathcal O_C^p\longrightarrow0.
\tag{4}
$$

To prove this, lift the values of a quotient derivation arbitrarily from $Q^p$ to $E^p$. Its relation defect lies in the numerator of (3). Changing the lift changes that defect by the denominator. The defect is zero in (3) exactly when one can correct the lift by an $A\to J^p$ map to obtain a derivation into $E$. Conversely every element of the numerator comes from such a generator lift. This proves (3)--(4) without a regularity assumption on $C$.

Because $J^p=CE^{p-q}$ and $D C=-C D$ for $D\in A$, the denominator can also be written

$$
\Delta_p\operatorname{Hom}(A,J^p)
=C\,\Delta_{p-q}\operatorname{Hom}(A,E^{p-q}),
\tag{5}
$$

where the irrelevant overall minus sign is suppressed. This formula concerns the image subspace and does not assert that multiplication by $C$ is injective.

Equivalently, the short exact sequence $0\to J\to E\to Q\to0$ gives the connecting obstruction

$$
\operatorname{Der}(F,Q)
\longrightarrow\operatorname{Ext}^1_F(\Omega_F,J).
\tag{6}
$$

Here $\Omega_F$ is the graded module of super Kähler differentials for the even universal differential, and the physical-degree component is retained. Its connecting image is (3); no vanishing of the whole Ext group is claimed.

## Upper first-wall specialization

For the rest of the note, work over the fraction field of the full coefficient space, set

$$
N=3q+3,\qquad p=2q+2=N-q-1,
$$

and assume the inherited lower gap $H_C^j=0$ for $j\le q$. In particular

$$
C:V\hookrightarrow E^{q+1},\qquad
\ker(C:E^q\to E^{2q})=\mathbb C C.
\tag{7}
$$

All vector spaces below are over that fraction field; notation $\mathbb C C$ in (7) means its one-dimensional span after scalar extension. Top-wedge duality in (7) gives $Q^{N-1}=0$. Hence every linear map $A\to Q^p$ is automatically a derivation of $F$: its quadratic relation values are in the zero space $Q^{p+q}=Q^{N-1}$.

The unquotiented extension theorem applies at its exact boundary

$$
N=2q+(q+2)+1.
$$

Thus (4) becomes the concrete restriction problem

$$
\rho_C:\operatorname{Hom}(V,E^{q+3})
\longrightarrow\operatorname{Hom}(A,Q^{2q+2}),
\qquad\Theta\longmapsto\Theta|_A\pmod C,
\tag{8}
$$

and $\mathcal O_C^{2q+2}=\operatorname{coker}\rho_C$.

Put

$$
Z_C=\operatorname{Ann}(C)^{q+1},\qquad
W_C=Z_C/CV=H_C^{q+1}.
$$

The perfect top-wedge pairing identifies $(Q^{2q+2})^*$ with $Z_C$. If $e_1,\ldots,e_N$ is a basis and $\iota_i$ is the associated exterior contraction, the transpose of (8) is exactly

$$
\boxed{
\mathcal L_C:A\otimes Z_C\longrightarrow V\otimes E^{2q},
\qquad
D\otimes h\longmapsto\sum_i e_i\otimes h\,\iota_iD.}
\tag{9}
$$

Indeed an odd derivation has the form $\Theta=\sum_i\eta_i\iota_i$, with $\eta_i\in E^{q+3}$ even, and the top pairing with $h\Theta(D)$ gives (9). The image of (9) actually lies in $V\otimes\operatorname{Ann}(C)^{2q}$.

Therefore

$$
(\mathcal O_C^{2q+2})^*\cong\ker\mathcal L_C.
\tag{10}
$$

## Forced kernel and its exact quotient

Define

$$
m:V\otimes E^q\longrightarrow E^{q+1},\qquad m(v\otimes D)=vD,
$$

$$
\mathrm d:E^{q+1}\longrightarrow V\otimes E^q,
\qquad\mathrm d h=\sum_i e_i\otimes\iota_i h.
$$

Since $m\mathrm d=(q+1)\mathrm{id}$, the contraction switch

$$
\mathcal S(v\otimes D)=\sum_i e_i\otimes v\,\iota_iD
=v\otimes D-\mathrm d(vD)
$$

has inverse

$$
\boxed{\mathcal S^{-1}=\mathrm{id}-\frac1q\mathrm d m.}
\tag{11}
$$

On $A\otimes CV$, equation (9) is $\mathrm{id}_V\otimes C$ after this switch and the exchange of the two tensor factors. Hence its image is exactly

$$
V\otimes CE^q,
\tag{12}
$$

and, by (7), its kernel has dimension $N$. Explicit forced kernel vectors are

$$
R_C(v)=C\otimes Cv-\frac1q\sum_i\iota_i(vC)\otimes Ce_i.
\tag{13}
$$

The map $v\mapsto R_C(v)$ is injective because (11) is invertible and $v\mapsto Cv$ is injective.

Passing to the source quotient $W_C$ and to the target quotient by (12) gives the well-defined cohomological contraction map

$$
\boxed{
\mathcal B_C:A\otimes H_C^{q+1}\longrightarrow
V\otimes H_C^{2q},
\qquad
D\otimes[h]\longmapsto\sum_i e_i\otimes[(\iota_iD)h].}
\tag{14}
$$

Each displayed product is a cycle because $h$ is a cycle and $\iota_iD$ is even. Replacing $h$ by $h+Cv$ changes it by a boundary. Equation (12) then proves the exact sequence

$$
\boxed{
0\longrightarrow V\xrightarrow{R_C}\ker\mathcal L_C
\longrightarrow\ker\mathcal B_C\longrightarrow0.}
\tag{15}
$$

For the last surjection, lift an element of $\ker\mathcal B_C$ to $A\otimes Z_C$. Its image under (9) belongs to (12), so subtract a forced-source preimage to obtain an element of $\ker\mathcal L_C$.

## Canonical copy of the missing cohomology

The residual kernel in (15) cannot be treated as a map between unrelated generic spaces. It always contains

$$
C\otimes H_C^{q+1}\subseteq\ker\mathcal B_C.
\tag{16}
$$

Indeed, contracting $Ch=0$ gives

$$
(\iota_iC)h=C\iota_i h,
$$

so every component of $\mathcal B_C(C\otimes[h])$ is a boundary.

There is an explicit compatible lift of (16):

$$
\boxed{
J_C(h)=C\otimes h+\frac1q\sum_i\iota_i h\otimes Ce_i
\in\ker\mathcal L_C,
\qquad h\in Z_C.}
\tag{17}
$$

The first term under (9) is $(\mathrm{id}\otimes C)\mathrm d h$. The second term is $(\mathrm{id}\otimes C)\mathcal S(\mathrm d h/q)=-(\mathrm{id}\otimes C)\mathrm d h$, which proves (17). Moreover

$$
J_C(Cv)=R_C(v).
\tag{18}
$$

Its projection to $A\otimes W_C$ is $C\otimes[h]$. Equations (13), (16), and (18) show that $J_C$ is injective on all of $Z_C$.

Writing $h_C=\dim H_C^{q+1}$ and $a=\dim A$, we obtain

$$
\boxed{
N+h_C\le\dim\operatorname{coker}\rho_C
=N+\dim\ker\mathcal B_C\le N+a h_C.}
\tag{19}
$$

In particular the precise minimal-cokernel criterion is

$$
\boxed{
H_C^{q+1}=0
\quad\Longleftrightarrow\quad
\dim\operatorname{coker}\rho_C=N.}
\tag{20}
$$

This is an exact reformulation of the first-wall vanishing under the inherited lower gap. It is not an independently established rank theorem.

## Actual derivative obstruction

Let $\alpha(C)$ be a homogeneous polynomial upper cycle of exterior degree $p=2q+2$ and coefficient degree $d\ge0$. Set

$$
\phi_\alpha(D)=[\partial_D\alpha]\in Q^{2q+2}.
\tag{21}
$$

It is a quotient derivation by the zero target degree above. Coefficient differentiation gives the retained identity

$$
C\partial_D\alpha=-D\alpha.
\tag{22}
$$

Pair (21) with the kernel vectors in (17), using the transpose pairing for (8)--(9). Euler's identity gives $\phi_\alpha(C)=d[\alpha]$. Also $p$ is even, and (22) implies

$$
\operatorname{top}(Ce_i\partial_D\alpha)
=\operatorname{top}(\alpha e_iD).
$$

Summing with $D=\iota_i h$ and using $\sum_i e_i\iota_i h=(q+1)h$ proves

$$
\boxed{
\bigl\langle[\phi_\alpha],J_C(h)\bigr\rangle
=\left(d+\frac{q+1}{q}\right)\operatorname{top}(\alpha h).}
\tag{23}
$$

Here $[\phi_\alpha]$ is its class in $\operatorname{coker}\rho_C$. Since $\alpha$ is a cycle, the right side vanishes for $h\in CV$. Thus actual derivative-origin classes annihilate the whole forced kernel (13), as required.

On the quotient $Z_C/CV=H_C^{q+1}$, top-wedge duality pairs perfectly with $H_C^{2q+2}$. The scalar in (23) is nonzero. Therefore every nonzero homogeneous upper cohomology class has a nonzero quotient-lifting obstruction, detected already on the canonical copy (16).

This statement depends only on the cohomology class of $\alpha$. If $\alpha=C\beta$, then modulo $C$ its derivative is $D\mapsto D\beta$. The odd derivation defined on generators by $\Theta(e_i)=-\beta e_i/q$ restricts to $\Theta(D)=D\beta$, so the boundary contributes zero to the obstruction space.

The operation $\alpha\mapsto[\phi_\alpha]$ is additive but is not asserted to be linear over the coefficient fraction field: multiplying $\alpha$ by a coefficient function also differentiates that function. Formula (23) is stated for homogeneous sections and retains their degree. For homogeneous rational sections of integral degree the same proof applies, and $d+(q+1)/q$ still cannot vanish.

## Additional Jacobian compatibility

The [vector-field rigidity route](vector-field-rigidity.md) gives, in its stated generic range, representatives of upper cohomology lying in the annihilator of the Jacobian ideal generated by $\iota_iC$. For such a representative,

$$
(\iota_iC)\alpha=0
\quad\Longrightarrow\quad
(\iota_iC)\partial_D\alpha=-(\iota_iD)\alpha.
\tag{24}
$$

These are additional actual constraints on (21), beyond (22). Choosing such a representative does not remove the canonical pairing (23). Any use of (24) to establish the required lift must therefore exclude the corresponding nonzero $H_C^{q+1}$ itself. No such exclusion follows from the quotient calculation alone.

## Continuation boundary

The completed results are the exact relation/Ext obstruction (3), the upper contraction transpose (9), the forced quotient (15), the canonical missing-cohomology kernel (17), and its perfect derivative pairing (23). The first-wall problem is precisely the minimal-cokernel theorem (20), or an argument proving that the additional actual constraints force its excess cohomology to vanish.

The unquotiented extension theorem reaches the needed degree exactly, but arbitrary upper quotient derivations never all lift, even if RC holds: the forced $N$-dimensional cokernel remains. Actual derivatives avoid that forced cokernel and encounter the canonical excess copy. This is the distinction that must be retained in any further lifting argument. The full RC proposition remains unresolved.
