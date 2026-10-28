# Actual spin restriction of every Pfaffian pure factor

Date: 2026-10-28. Status: the actual pure terms, corrected polynomial middle map, spin character, and obstruction to a compatible Sp4 extension below are proved. The complete body-Tor ranks of the higher factors remain open. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Put $q=2h+1$, $U=\operatorname{Sym}^{2h}H$, and $S=\operatorname{Sym}(\operatorname{Sym}^2H)$. The actual plane is $\Omega=\rho_h(X)$. Scalar variables have physical degree two. The factors are those of Sam–Weyman, [Proposition 2.1 and Theorem 2.2](https://arxiv.org/html/1203.3168#S2), with their actual exterior generators; they are not replaced by the scalar Pfaffian quotient.

## Pure term and spin character

Let $V_i=\Lambda^iU$. For $0\le i\le h-1$, the spin-specialized factor has minimal S-free terms

$$
\boxed{
0\longrightarrow S(-(q-i))\otimes V_i
\longrightarrow S(-(h+1))\otimes V_{i+1}
\longrightarrow S(-(h-i))\otimes V_{i+1}^*
\longrightarrow S\otimes V_i
\longrightarrow M_i\longrightarrow0.}
\tag{1}
$$

The SL2 determinant factors of U are trivial. The physical cochain shift is separately $q+i$, giving the four physical weights

$$
(q+i,\ 2q-1-i,\ 2q+1+i,\ 3q-i).
\tag{2}
$$

The first differential is contraction by $\Omega^{h-i}/(h-i)!$ on $\Lambda^{2h-i}U$, identified with $\det U\otimes V_{i+1}^*$. The last is its determinant-twisted transpose. The actual middle map is specified below.

The accepted scalar plane has codimension-three Pfaffian support. The universal factors are Cohen–Macaulay of that codimension. The linear equations cutting out the plane are a system of parameters on each factor, hence a regular sequence. Specialization therefore preserves (1), and every map remains minimal. A direct characteristic-zero rank/grade proof with the corrected middle map is given below as well.

The full generator character is

$$
\operatorname{ch}V_i=z^{i(q-i)}{q\brack i}_{z^{-2}}.
\tag{3}
$$

If $p_i(t)=[T^t]{q\brack i}_T$ and $p_i(-1)=0$, then

$$
V_i=\bigoplus_{0\le t\le i(q-i)/2}
\left(\operatorname{Sym}^{i(q-i)-2t}H\right)^{\oplus(p_i(t)-p_i(t-1))}.
\tag{4}
$$

In particular $\operatorname{Sym}^{i(q-i)}H$ occurs once. The exact graded character of the factor is

$$
\boxed{
\operatorname{ch}M_i(t,z)=
\frac{\operatorname{ch}V_i(z)-t^{h-i}\operatorname{ch}V_{i+1}(z)
+t^{h+1}\operatorname{ch}V_{i+1}(z)-t^{q-i}\operatorname{ch}V_i(z)}
{(1-tz^2)(1-t)(1-tz^{-2})}.}
\tag{5}
$$

Here t records relative S degree. The physical shift is (2), not an unchecked GL2 determinant twist.

## Uniform obstruction to an Sp4 extension

A compatible extension means a graded Sp4 action whose positive abelian nilradical is the actual S action and whose Levi SL2 is the given spin action.

**Theorem.** No such extension exists for any $1\le i\le h-1$.

A finite-dimensional Sp4 module is semisimple. Each irreducible constituent has an S-generator $\operatorname{Sym}^bH$ and pure relative shifts $(0,s+1,s+b+2,2s+b+3)$, by the accepted all-channel Kostant calculation. Minimality and purity of (1) force every constituent to have $s=h-i-1$ and $b=i$. The generator representation would therefore be a sum of copies of $\operatorname{Sym}^iH$. But (4) contains $\operatorname{Sym}^{i(q-i)}H$, and $i(q-i)>i$ throughout the stated range. This is a contradiction.

Only $M_0=A_h$ has the accepted scalar realization $V_{(h-1,h-1)}$. The higher factors' matching numerical shifts do not justify tensor-Kostant calculations for them.

## The corrected polynomial middle map

The literal union-Pfaffian middle formula in arXiv v1 cannot be used without correction. Its four-form pairing on a rank-$2h$ skew form has rank $\binom{2h}{2}$, while exactness of the adjacent pure terms requires $\binom{2h}{2}-1$. This is a uniform symplectic decomposition, not a finite exterior-matrix test.

Keep $M_i$ defined by the same first presentation, and put $k=i+1\le h$. Regard $\Omega$ as a two-form on U. Let $\Omega^\#:U\to U^*$ be its skew linear map, let $\iota_\Omega$ contract multivectors by that form, and let $L_\Omega$ denote wedge multiplication by $\Omega$ on forms. Define

$$
\boxed{
K_k(\Omega)=
\sum_{j=0}^{\lfloor k/2\rfloor}
\frac{(-1)^j}{j!(h-k+2)_j}
L_\Omega^j\circ
\Lambda^{k-2j}\Omega^\#\circ
\iota_\Omega^j:
\Lambda^kU\longrightarrow\Lambda^kU^*.}
\tag{6}
$$

Every term is polynomial of degree k in the same entries of $\Omega$. Through $\det U\otimes\Lambda^kU^*\cong\Lambda^{q-k}U$, this is the middle map of (1), up to a fixed nonzero normalization.

To prove this, work first on the dense rank-$2h$ locus. Its image $V^*=\operatorname{im}\Omega^\#$ is symplectic. Let $\Lambda_\Omega$ be contraction with its inverse symplectic form, normalized by $\Lambda_\Omega\Omega=h$. The primitive projector in degree k is

$$
\Pi_k=\sum_{j=0}^{\lfloor k/2\rfloor}
\frac{(-1)^jL_\Omega^j\Lambda_\Omega^j}
{j!(h-k+2)_j}.
$$

The identity
$\Lambda_\Omega^j\Lambda^k\Omega^\#
=\Lambda^{k-2j}\Omega^\#\iota_\Omega^j$
identifies (6) with $\Pi_k\Lambda^k\Omega^\#$.

After the volume identification, the kernel of the first differential is exactly the primitive part of $\Lambda^kV^*$. On the component containing the skew kernel line the relevant symplectic contraction is an isomorphism; on the other component its kernel is the symplectic primitive space. Thus (6) maps onto that kernel, of dimension

$$
\binom{2h}{k}-\binom{2h}{k-2}.
$$

Also $K_k^T=(-1)^kK_k$. The last differential is the transpose of the first and therefore lands in its kernel. The dimensions give exactness on the full-rank skew locus. Both compositions are polynomial identities, so they vanish everywhere. Each maximal-rank-drop locus is contained in the codimension-three Pfaffian locus. The Buchsbaum–Eisenbud grade criterion now gives the universal length-three resolution in characteristic zero and its grade-three spin specialization. This reconstructs the actual middle map without relying on the inconsistent literal expression.

In degree two,

$$
\boxed{K_2(\Omega)=\Lambda^2\Omega^\#-\frac1h\,\Omega\otimes\Omega.}
\tag{7}
$$

The second term removes the symplectic trace line. Neither $\Lambda^2\Omega$ alone nor the uncorrected $\Omega\wedge\Omega$ pairing is this map.

## Complete critical body complex for every factor

Let $\mathcal B_{a,b}^d$ be physical degree d in the actual body channel $M_{a,b}\oplus zM_{a,b}$ from the full body decomposition. It is zero outside the stated body degrees. Every map below uses the same substitution $X\mapsto B$ and (6).

The first-wall second Tor is exactly

$$
\boxed{
\operatorname{Tor}_2^S(M_i^{\rm phys},\Lambda W)_{3q+1}
=\bigoplus_{a+b\le r}V_{\operatorname{Sp}(E)}(2^a,1^b)
\otimes
\frac{
\ker\!\left[
K_{i+1}(\Omega(B)):
V_{i+1}\otimes\mathcal B_{a,b}^{q-i}
\longrightarrow V_{i+1}^*\otimes\mathcal B_{a,b}^{q+2+i}
\right]}
{\operatorname{im}\!\left[
d_3(B):
V_i\otimes\mathcal B_{a,b}^{i+1}
\longrightarrow V_{i+1}\otimes\mathcal B_{a,b}^{q-i}
\right]}.}
\tag{8}
$$

The corresponding third Tor is

$$
\boxed{
\operatorname{Tor}_3^S(M_i^{\rm phys},\Lambda W)_{4q+1}
=\bigoplus_{a+b\le r}V_{\operatorname{Sp}(E)}(2^a,1^b)
\otimes
\ker\!\left[
d_3(B):
V_i\otimes\mathcal B_{a,b}^{q+1+i}
\longrightarrow V_{i+1}\otimes\mathcal B_{a,b}^{2q-i}
\right].}
\tag{9}
$$

Here $M_i^{\rm phys}$ has shift $q+i$. Equations (8)–(9) retain every body primitive channel, the complete incoming quotient, and the higher-factor maps. They are exact representation-valued complexes, not evaluated rank formulas. The scalar $A_h$ Tor table cannot replace them when $i>0$.

## An actual first-wall class of the higher factor

For $i=1$, take the complete body channel $(a,b)=(h,0)$, whose symplectic factor is

$$
\mathcal V_h=V_{\operatorname{Sp}(2h+2)}(2^h).
$$

Its multiplicity module is the actual Sp4 module $(1,1)$, with physical degrees $2h,2h+2,2h+4$ and one-dimensional bottom and top. On this channel the critical differential in (8) is exactly $K_2(\Omega(B))$ from bottom to top.

The inherited [ordinary-compound Casimir calculation](spin-compound-cokernel.md) proves that $\Lambda^2\Omega(B)$ acts on the alternating spin decomposition

$$
\Lambda^2U=\bigoplus_{\substack{1\le\ell\le2h-1\\\ell\ {\rm odd}}}
\operatorname{Sym}^{2\ell}H
$$

by a common nonzero multiple of
$\ell(\ell+1)-2h(h+1)$. This statement uses the matched isotropic identification of the spin coefficient space with the body forms.

The correction $\Omega\otimes\Omega/h$ in (7), after the same bottom-to-top body pairing, factors through the adjoint SL2 summand: the linear map $\Omega$ identifies the coefficient three-space with the unique spin-one submodule of $\Lambda^2U^*$. Consequently the correction vanishes on every spin $\ell\ne1$. On all odd $\ell\ge3$, the corrected actual $M_1$ middle differential therefore has the same zero condition

$$
\ell(\ell+1)=2h(h+1).
\tag{10}
$$

Use the uniform infinite integer family

$$
x_t+y_t\sqrt2=(7+5\sqrt2)(17+12\sqrt2)^t,\qquad
h_t=(y_t-1)/2,\qquad \ell_t=(x_t-1)/2,\qquad t\ge0.
\tag{11}
$$

Its norm and congruences give (10), $h_t\ge2$, and odd $\ell_t\ge3$. The inequality
$(2h-1)(2h)-2h(h+1)=2h(h-2)\ge0$
ensures $\ell_t\le2h_t-1$, so the spin occurs in the displayed alternating decomposition.

At physical degree $3q+1$, the incoming third free column in (8) has body degree two. The body type $\mathcal V_h$ begins in degree $2h>2$. Hence no incoming boundary exists in that symplectic type. It follows that

$$
\boxed{
\operatorname{Tor}_2^S(M_1^{\rm phys},\Lambda Z)_{3q+1}
\ \supset\
V_{\operatorname{Sp}(2h_t+2)}(2^{h_t})
\otimes\operatorname{Sym}^{2\ell_t}H
\ne0,\qquad q=2h_t+1.}
\tag{12}
$$

The spectator does not remove this direct body summand. This is a class of the actual corrected higher pure factor, not a scalar $A_h$ replacement.

The Sam–Weyman factors form a filtration of the scalar homology module; they are not asserted to split. A factor Tor class such as (12) need not inject into the Tor of the whole scalar homology, nor survive the later transfer operations. Those extension and incidence questions remain separate. Equations (8)–(9) retain the unresolved body-Tor calculations for every other factor and channel.

No finite model instance, numerical exterior rank, positivity assumption, RESULT edit, or commit was used.
