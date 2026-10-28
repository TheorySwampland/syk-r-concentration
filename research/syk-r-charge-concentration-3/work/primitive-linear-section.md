# Actual restrictions on a primitive linear section

Date: 2026-10-28. Status: the fixed-vector annihilator, vertical-image restriction, Jacobian identity, and parity consequences below are proved. They refine the actual product-compression target. They do not exclude all linear sections or prove primitive repair. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The faithful alternating-compression mechanism is reused from [response-compression.md](response-compression.md#faithful-alternating-compression); its abstract argument is not repeated. Its application here retains the actual coefficient family and the full-C derivative identities from [primitive-integrability.md](primitive-integrability.md). Frozen notes are unchanged.

## Actual compressed image

Let $q\ge5$ be odd, let $N=2p+q-1$, and let C be a generic even RC coefficient on the accepted constant-rank open. Write

$$
A=H_C^p,\quad J=H_C^{p+1},\quad t=p+q-1,
\quad P_0=\{a\in A:aA=0\text{ literally}\},
\quad \overline A=A/P_0,\quad S=G_1^*.
$$

Fix $a\in P_0$ and $0\ne v\in V$, and consider its actual linear section

$$
T(B)=u_{v,B}(a)\in\overline A,
\qquad B\in\mathcal B=\Lambda^{q-1}V.
$$

Suppose T is nonzero. Put $U=\operatorname{im}T$ and $r=\dim U$. The coefficient action on $\overline A$ has no common kernel by definition of $P_0$. The saved compression result therefore gives a faithful alternating map

$$
\beta:\Lambda^2U\longrightarrow A^*,\qquad
\beta(TB,TB')=B\,T(B'),
\tag{1}
$$

and gives the exact equality

$$
\boxed{
\ker T=\operatorname{Ann}_{\mathcal B}(U),\qquad
\dim\operatorname{span}(UA)=\dim U=r\ge2.}
\tag{2}
$$

Products in (2) are literal forms of degree $2p$, well defined for U modulo $P_0$. Let

$$
\mathcal M=\operatorname{span}(UA)\subseteq E_{2p},\qquad
W=\star\mathcal M\subseteq\Lambda^{q-1}V^*.
\tag{3}
$$

The dual $T^*:U^*\to\mathcal B^*$ identifies its image with W, using the ambient top pairing. In particular $\dim W=r$.

The actual Jacobian space

$$
\mathcal J_C=\{\iota_\xi C:\xi\in V^*\}\subseteq\mathcal B
$$

acts trivially on cohomology, so it lies in $\ker T$. This is the actual null-homotopy identity for the principal complex, not an extra genericity assumption.

## The fixed-vector restriction

The primitive origin of T supplies the stronger equation

$$
B T(B')=-v\Omega_a(B,B')\quad\text{in }A^*.
\tag{4}
$$

Define the actual vector kernel

$$
K_v=\ker(v:A\to J).
$$

**Proposition.** Every class in U annihilates $K_v$ literally:

$$
\boxed{UK_v=0.}
\tag{5}
$$

**Proof.** Pair (4) with $k\in K_v$. Since $vk=0$ in cohomology, the pairing of $v\Omega_a(B,B')$ with k is zero. Therefore $\operatorname{top}(B T(B')k)=0$ for every actual $B\in E_{q-1}$. The perfect ambient top pairing forces $T(B')k=0$ literally. The statement is unaffected by changing a lift of $T(B')$ by $P_0$. $\square$

Thus the alternating tensor in (1) takes values in $K_v^\perp\subseteq A^*$, and the entire product map $U\otimes A\to\mathcal M$ factors through $A/K_v$ in its second argument. This restriction uses the same v which produced T; it does not hold for an arbitrary linear kernel section merely from the compression theorem.

There is also an actual quotient interpretation. Split $V=\mathbb Cv\oplus V_0$ and write $C=C_0+vC_1$. The saved lowest-degree factor theorem identifies

$$
K_v\simeq v\otimes H_{C_0}^{p-1},
\qquad H_{C_0}^{<p-1}=0.
$$

If $\widetilde U\subseteq A$ is the full inverse image of U and $\pi:A\to H_{C_0}^p$ is restriction modulo v, then (5) is exactly

$$
\boxed{\pi(\widetilde U)\,H_{C_0}^{p-1}=0
\quad\text{literally on }V_0.}
\tag{6}
$$

Indeed a representative of $K_v$ has the form $v\eta$, so its product with a cycle u is zero exactly when $(u\bmod v)\eta=0$ on $V_0$. No generic RC assertion about $C_0$ is used.

## The vertical image and a contraction rank

Restrict the coefficient input to $vE_{q-2}$ and put

$$
U_v=T(vE_{q-2})\subseteq U,\qquad d_v=\dim U_v.
$$

The saved primitive formula gives

$$
T(vD)=\kappa(Da)(v)\bmod P_0.
\tag{7}
$$

Its representative $\kappa(Da)(v)$ is killed by v. Thus $U_v$ has representatives in $K_v$. Since $Da\in S$,

$$
\boxed{d_v\le\dim(E_{q-2}a)\le\dim G_1.}
\tag{8}
$$

This is also a precise contraction bound on the compressed product space:

$$
\boxed{\dim\iota_vW=d_v\le\dim G_1.}
\tag{9}
$$

Indeed the dual of restriction of T to $vE_{q-2}$ is restriction of its dual product forms to those coefficient inputs, namely contraction by v. Equality of ranks gives (9). It is a bound for this fixed contraction, not for the full support of W.

Combining (5) with the representatives just described gives

$$
\boxed{UU_v=0\text{ literally},\qquad
\beta(U_v,U_v)=0.}
\tag{10}
$$

For the second assertion, write the first coefficient as $vD$ and represent the second image by an element of $K_v$. Its $vD$ multiple is zero in cohomology, so (1) vanishes.

## Parity of the literal image product

The Frobenius symmetry supplies an additional literal consequence of the saved compression. For $u_i\in U$, put

$$
F(u_1,u_2,u_3)=\beta(u_1,u_2)(u_3).
$$

This is alternating in the first two slots, while interchange of its last two slots gives the sign $(-1)^p$ from the literal product of two p-classes. Therefore

$$
\boxed{
p\text{ even}\Longrightarrow U^2=0\text{ literally};
\qquad
p\text{ odd}\Longrightarrow F\in\Lambda^3U^*.}
\tag{11}
$$

For even p, the two adjacent-slot symmetry rules force F to be zero. Evaluating its first slot on every $TB$ then says that every B pairs to zero with every product in $U^2$, proving the literal assertion. For odd p the two rules are both alternating and give the displayed three-form.

By (10), this three-form in the odd case factors through $U/U_v$. Consequently

$$
\boxed{
p\text{ odd and }r-d_v\le2
\quad\Longrightarrow\quad U^2=0\text{ literally}.}
\tag{12}
$$

Thus a nonzero image product in odd parity requires $r-d_v\ge3$; in particular every rank-two section has zero image product in either parity.

The factor theorem makes $K_v^2=0$ literally, since all its classes have representatives divisible by v. Whenever (11) or (12) gives $U^2=0$, (5) enlarges the zero-product space to

$$
\boxed{(\widetilde U+K_v)^2=0\text{ literally},}
\tag{13}
$$

where $\widetilde U$ is the inverse image of U in A. Products involving its added $P_0$ part already vanish with all of A.

## The Jacobian part of the secondary class is prescribed

The fact that T kills $\mathcal J_C$ leaves an important part of $\Omega_a$ invisible in (4). That part is determined exactly by the principal coefficient.

**Proposition.** For every covector $\xi$ and every $B\in E_{q-1}$,

$$
\boxed{\Omega_a(B,\iota_\xi C)=-(\iota_\xi B)a
\quad\text{in }H_C^{t-1}=J^*.}
\tag{14}
$$

**Proof.** The contraction identity applied to $Ca=0$ gives $C\iota_\xi a=(\iota_\xi C)a$, so $\rho_a(\iota_\xi C)$ may be chosen as $\iota_\xi a$. Contracting $C\rho_a(B)=Ba$ gives

$$
(\iota_\xi C)\rho_a(B)-C\iota_\xi\rho_a(B)
=(\iota_\xi B)a+B\iota_\xi a.
$$

Rearrangement is exactly (14), modulo the displayed C-boundary. $\square$

In particular,

$$
\Omega_a(\iota_\eta C,\iota_\xi C)
=-(\iota_\xi\iota_\eta C)a.
\tag{15}
$$

All values in (14) lie in the primitive socle S because $a\in P_0$. Moreover contractions of all $(q-1)$-forms span $E_{q-2}$, so

$$
\boxed{\operatorname{span}\Omega_a(\mathcal B,\mathcal J_C)
=E_{q-2}a\subseteq S.}
\tag{16}
$$

Collective D faithfulness on $P_0$ implies that (16) is nonzero whenever $a\ne0$. Thus the full secondary form cannot descend to $\Lambda^2(\mathcal B/\mathcal J_C)$ for a nonzero a, although its quotient modulo S does descend. The primitive D action is precisely a prescribed socle extension on the actual Jacobian span; it must not be discarded when retaining only the alternating compression tensor.

## Conditional consequence in a persistent envelope

Assume the persistent common-functional type established conditionally in [persistent-primitive-kernel.md](persistent-primitive-kernel.md#passing-through-the-common-radical). Its fixed quotient envelope $\overline M\subseteq\overline A$ has a nonzero fixed functional $\lambda\in A^*$, with $\lambda|_{P_0}=0$, such that

$$
m b=\lambda(b)\omega_m,
\qquad \omega:\overline M\hookrightarrow E_{2p},
$$

and the generic quotient radical is the hyperplane

$$
R_B/P_0=\ker(\gamma_B:\overline M\to\mathbb C).
$$

The actual coefficient map $B\mapsto\gamma_B\in\overline M^*$ is surjective. Because $T(B)\in R_B/P_0$ for every B, its image lies in this fixed envelope: it does so on a dense coefficient open and hence everywhere by linearity.

The section then has the exact form

$$
\boxed{T(B)=\iota_{\gamma_B}\tau,
\qquad\tau\in\Lambda^2\overline M.}
\tag{16a}
$$

Indeed polarization says $\gamma_B(TB')+\gamma_{B'}(TB)=0$. If $\gamma_{B_0}=0$, surjectivity of the coefficient map makes $T(B_0)=0$. Thus T factors through $\overline M^*$, and the resulting map to $\overline M$ is alternating. In particular every nonzero such section has even rank. For the primitive family, the tensors $\tau_{a,v}$ depend linearly on a and v.

The fixed-vector restriction now constrains the persistent functional itself. If $T_{a,v}\ne0$, choose a nonzero element $u\in\operatorname{im}T_{a,v}$. By (5),

$$
0=uk=\lambda(k)\omega_u\qquad(k\in K_v).
$$

Since $\omega_u\ne0$, this gives

$$
\boxed{T_{a,v}\ne0\quad\Longrightarrow\quad
\lambda(K_v)=0.}
\tag{16b}
$$

Suppose the family $v\mapsto T_{a,v}$ is nonzero for one fixed a. Its linear dependence on v makes it nonzero on a nonempty vector open. Any polynomial family $f(v)\in A$ satisfying $vf(v)=0$ then obeys $\lambda(f(v))=0$ on that open, and therefore identically. Thus

$$
\boxed{
\lambda\text{ annihilates the coefficient span of every polynomial bottom family }
f(v)\text{ with }vf(v)=0.}
\tag{16c}
$$

In particular it annihilates all coefficients of $Z_2(A)$, including a possible resonant extra line, and hence all coefficients of $\kappa(S)$. Equivalently the partial transpose $s\mapsto\lambda(\kappa(s))$ is zero. Over the rational function field of the vector parameters, (16c) says that the constant functional $\lambda$ belongs to the image of the transpose of the actual map $v:A\to J$.

A theorem that these polynomial bottom-kernel families span A would therefore exclude a nonzero primitive-induced section in this persistent type. That coefficient-span theorem is not proved here. The persistent-envelope hypothesis is essential, and a coefficient-linear exclusion for a different response map or dimension is not being imported without an exact reduction.

## The remaining actual colon condition

The necessary product-expansion equality in (2) can be stated inside the original exterior algebra, with the new fixed-vector restriction included. Put

$$
I=\operatorname{Ann}_E(C),\qquad
\mathcal Z_0=\{x\in I_p:x I_p=0\},\qquad
\mathcal Z_v=\{x\in I_p:vx\in(C)\}.
$$

The first is the full cycle preimage of $P_0$ and the second is the full cycle preimage of $K_v$. For a subspace $\mathcal M\subseteq E_{2p}$, let $\langle\mathcal M\rangle$ denote its generated exterior ideal, and define

$$
\mathcal C_v(\mathcal M)=
\frac{\left[
I\cap(\langle\mathcal M\rangle:\langle I_p\rangle)
\cap\operatorname{Ann}_E(\langle\mathcal Z_v\rangle)
\right]_p}{\mathcal Z_0}.
\tag{17}
$$

The denominator is contained in the numerator. This is exactly the subspace of $\overline A$ consisting of classes u with $uA\subseteq\mathcal M$ and $uK_v=0$ literally. Hence every primitive-induced section considered here supplies

$$
\boxed{U\hookrightarrow\mathcal C_v(\mathcal M),
\qquad\dim U=\dim\mathcal M.}
\tag{18}
$$

A sufficient exclusion would bound the dimension in (17) strictly below $\dim\mathcal M$ for every relevant nonzero product space satisfying (9), together with the actual coefficient conditions. Such a colon bound is not proved. A dimension equality alone is also insufficient to construct a linear section.

For clarity, the additional alternating reconstruction is explicit. The coefficient restriction map $\mathcal B\to\mathcal M^*$ is surjective. A section T with product space $\mathcal M$ is equivalent to an injective map

$$
\phi:\mathcal M^*\longrightarrow\overline A
$$

whose image products span $\mathcal M$ and which satisfies, for every $\lambda,\mu\in\mathcal M^*$ and $b\in A$,

$$
\boxed{
\lambda(\phi(\mu)b)+\mu(\phi(\lambda)b)=0.}
\tag{19}
$$

The section is $T(B)=\phi(B|_{\mathcal M})$. For the primitive-induced family its image must additionally lie in (17), its restriction to $vE_{q-2}$ must equal the actual $\kappa(Da)(v)$ in (7), and its secondary lift must satisfy (14). These conditions retain the moving class a and its full C-primitives.

The fixed-vector annihilator, the zero-product enlargement, and the prescribed Jacobian socle extension are genuinely additional restrictions on the primitive-induced compression. None currently forces the colon bound or excludes every alternating reconstruction. Primitive repair and the sign of the primitive dimension defect remain open.
