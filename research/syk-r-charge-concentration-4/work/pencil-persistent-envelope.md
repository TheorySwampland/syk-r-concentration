# A persistent envelope for the constant pencil kernel

Date: 2026-11-01. Status: the pair-envelope theorem, two-hyperplane formula, and sufficient secondary repair criterion below are proved by the displayed arguments; independent review is pending. They do not establish the required odd-multiplier corank bound on the resulting envelope and do not prove RC.

The accepted input is [the actual tangent-image theorem](all-dimension-next.md). The earlier [single-multiplier envelope theorem](../../syk-r-charge-concentration-3/work/persistent-radical-compression.md) is used for comparison only. The theorem here concerns the entire constant kernel of a generic pair, without assuming that the entire radical of either single multiplier has a persistent compressed type. No finite parameter rank calculation is used.

## Fixed cohomology and the common radical quotient

Use the first-failure setup

$$
N=2p+q+1,\qquad \dim W=N-2=2p+q-1,
\qquad U=H_{C_0}^p,
\qquad J=H_{C_0}^{p+1},
$$

where the actual $C_0$ cohomology is concentrated and generated in degrees $p,p+1$. Write $F_B:U\to U^*$ for the actual even action of $B\in\mathcal B=\Lambda^{q-1}W$. Let

$$
P_0=\bigcap_{B\in\mathcal B}\ker F_B.
$$

By the perfect ambient top pairing, $P_0$ is exactly the literal annihilator of $U$ under the product of bottom cycle classes. Thus the literal product descends to

$$
\overline U=U/P_0,
$$

and its common radical is zero. The maps $F_B$ descend to $\overline U\to\overline U^*$, with the same $(-1)^p$ symmetry. A bar on a kernel below denotes this quotient; the odd action on $J^*$ is not silently descended through $P_0$.

On a nonempty open of actual pairs $(B_0,B_1)$, let

$$
K=\ker F_{B_0}\cap\ker F_{B_1},\qquad
\overline K=K/P_0,\qquad \overline k=\dim\overline K,
$$

and let

$$
I=F_{B_0}(\ker F_{B_1})\cap F_{B_1}(\ker F_{B_0})
\subseteq\overline U^*.
\tag{1}
$$

The accepted tangent-image theorem gives

$$
\mathcal B\overline K\subseteq I,
\qquad \dim I=\ell,
\tag{2}
$$

where $\ell$ is the number of minimal indices equal to one in the full actual pencil kernel bundle. In particular $\ell$ includes the actual linear polynomial kernels, not a selected submatrix's kernels. Put $H_{01}=I^\perp\subseteq\overline U$.

## Persistent exact annihilator hypothesis

For the general theorem, assume throughout a nonempty pair open that

$$
\boxed{
\operatorname{Ann}_{\overline U}(a)=H_{01}
\quad\text{for every }0\ne a\in\overline K,
\qquad \overline k>2\ell\ge2.}
\tag{3}
$$

The annihilator is literal exterior-product annihilation. Equivalently, every nonzero $a\in\overline K$ has an injective product map

$$
\overline U/H_{01}\longrightarrow\Lambda^{2p}W,
\qquad b\longmapsto ab.
$$

For $\ell=1$, the exact-annihilator condition in (3) is automatic. Indeed, (2) makes the full even response of $a$ at most one-dimensional; its response is nonzero because the common radical on $\overline U$ is zero. Hence it spans $I$, and the perfect ambient pairing identifies its literal annihilator with $I^\perp$. Thus this case requires only

$$
\boxed{\ell=1,\qquad \overline k>2.}
\tag{4}
$$

No analogous automatic exactness assertion is made when $\ell>1$.

## The normal space has exactly twice the response dimension

At one generic pair put

$$
T=(F_{B_0},F_{B_1}):\overline U\longrightarrow
\overline U^*\oplus\overline U^*.
$$

Then

$$
\boxed{I\oplus I\subseteq\operatorname{im}T,\qquad
\dim T^{-1}(I\oplus I)=\overline k+2\ell.}
\tag{5}
$$

For $(i,0)$ with $i\in I$, choose a preimage in $\ker F_{B_1}$ using the first presentation in (1). For $(0,i)$ use the other presentation. This proves the inclusion, and the dimension follows from $\ker T=\overline K$.

For a coefficient direction $(D_0,D_1)$ and a local kernel section $a(s)$, differentiation gives

$$
T\dot a=-(F_{D_0}a,F_{D_1}a)\in I\oplus I.
\tag{6}
$$

Consequently the normal derivative of the kernel subspace has the form

$$
\overline K\longrightarrow T^{-1}(I\oplus I)/\overline K,
$$

with target dimension $2\ell$. The local sections exist on the constant stacked-rank open; the differentiation takes place in the fixed cohomology $U$ of $C_0$.

## Constancy and the fixed envelope

**Pair-envelope theorem.** Under (3), $H_{01}$ is constant as the generic actual pair varies. Write it as $H$, and set

$$
\overline M=\operatorname{Ann}_{\overline U}(H).
$$

Then for every pair on a suitable nonempty open,

$$
\boxed{
\overline M=T^{-1}(I\oplus I),\quad
\dim\overline M=\overline k+2\ell,\quad
\overline K=\ker(T|_{\overline M}),\quad
\overline M\subseteq H,\quad\overline M^2=0.}
\tag{7}
$$

In particular

$$
\boxed{\overline k+3\ell\le\dim\overline U.}
\tag{8}
$$

**Proof of constancy.** For any one coefficient direction, (6) and $\overline k>2\ell$ give a nonzero $a\in\overline K$ whose normal derivative vanishes. Choose its local kernel section with $\dot a\in\overline K$. If $b(s)$ is any local section of $H_{01}(s)$, then $a(s)b(s)=0$ literally. Differentiation yields

$$
\dot a\,b+a\,\dot b=0.
$$

The first term is zero because $\dot a\in\overline K$ and $b\in H_{01}$. The exact-annihilator assumption forces $\dot b\in H_{01}$. Every normal derivative of the Grassmannian-valued map $(B_0,B_1)\mapsto H_{01}$ is therefore zero. In characteristic zero its rational coordinate functions are constant on the irreducible pair open. Hence $H$, and equivalently $I=H^\perp$, is fixed.

**Proof of the envelope formula.** Since $H$ is fixed, every differentiated kernel section satisfies $\dot a\,H=0$, so $\dot a\in\overline M$. Fix a nonzero $a\in\overline K$. The actual coefficient map

$$
\mathcal B\longrightarrow I,\qquad D\longmapsto F_Da
$$

is onto: it is the top-pairing dual of the injective product map $\overline U/H\to\Lambda^{2p}W$ in (3). The two coefficient directions vary independently. Equation (6) thus gives $T(\overline M)=I\oplus I$. Its kernel is $\overline K$, proving the dimension in (7). Conversely every $m\in\overline M$ is sent into $I\oplus I$ because $mH=0$. Equation (5) then proves equality with the full preimage.

It remains to prove the zero-product statement. The space $I$ annihilates $\overline K$: for $i=F_{B_0}u$ and $a\in\overline K$, the symmetry of $F_{B_0}$ gives $i(a)=(-1)^pF_{B_0}a(u)=0$. Thus $\overline K\subseteq H$. Given $m\in\overline M$ and nonzero $a\in\overline K$, one has $ma=0$ because $a\in H$. Graded commutativity gives $am=0$, and the exact annihilator of $a$ makes $m\in H$. Hence $\overline M\subseteq H$ and $\overline M^2=0$. Comparing dimensions with $\dim H=\dim\overline U-\ell$ gives (8). $\square$

Let $M\subset U$ be the inverse image of $\overline M$. It is a fixed actual subspace satisfying

$$
\boxed{P_0\subseteq K\subseteq M,\qquad
\dim M=\dim K+2\ell,\qquad M^2=0.}
\tag{9}
$$

This lift is essential when applying the odd coefficient action: $P_0$ need not be annihilated by degree-$(q-2)$ multiplication.

## Two independent hyperplanes when the response is a line

Now assume (4), and choose $0\ne\lambda\in I$. For $m\in\overline M$, its product with any $b\in\overline U$ has the form

$$
mb=\lambda(b)\omega_m.
\tag{10}
$$

The map $m\mapsto\omega_m$ is injective. If $\omega_m=0$, then $m\overline U=0$; the common radical of the quotient is zero, so $m=0$. Dualizing this injection by the actual ambient top pairing proves that the coefficient map

$$
\boxed{
\mathcal B\longrightarrow\overline M^*,\qquad
B\longmapsto\beta_B,\quad
\beta_B(m)=\operatorname{top}(B\omega_m)
\text{ is onto}.}
\tag{11}
$$

Moreover

$$
F_B|_{\overline M}=\lambda\otimes\beta_B,
\qquad
\boxed{\overline K=\ker\beta_{B_0}\cap\ker\beta_{B_1}.}
\tag{12}
$$

The two original exterior coefficients therefore supply two independent generic hyperplanes of the fixed space $\overline M$. This is actual coefficient freedom, not an independently assigned two-row matrix. The persistent pair open intersects the inverse image of every nonempty generic hyperplane condition, because (11) is surjective and both sets are nonempty opens in the irreducible pair space.

## Odd action and the full secondary correction

Let $E\in\mathcal E=\Lambda^{q-2}W$ vary independently. On its generic rank open define

$$
L_E=\ker(\overline E:M\to J^*),\quad
\kappa=\dim L_E,\quad
d_0=\dim(L_E\cap P_0).
\tag{13}
$$

These are actual ranks on the fixed lifted envelope. In particular, $d_0$ measures the part of the $E$ kernel which neither primary coefficient can remove.

**Two-hyperplane formula.** Under (4), for an independent generic triple $(B_0,B_1,E)$,

$$
\boxed{\dim\ker(\overline E|_K)=\max\{\kappa-2,d_0\}.}
\tag{14}
$$

Indeed, the image of $L_E$ in $\overline M$ has dimension $\kappa-d_0$. The two generic actual functionals in (11) impose rank $\min\{2,\kappa-d_0\}$ there. Their common kernel inside $L_E$ thus has dimension $\kappa-\min\{2,\kappa-d_0\}$, which is exactly (14). All rank conditions can be intersected on the product of the actual pair and $E$ spaces.

For the full extension

$$
C=C_0+xB_0+yB_1+xyE,
$$

the actual bottom group is

$$
H_C^p\cong\ker(\delta_{B_0,B_1}+\overline E:K\to J^*),
$$

where $\delta$ retains both primitive terms from [the secondary formula](all-dimension-secondary.md). Formula (14) implies the generic upper bound

$$
\boxed{\dim H_C^p\le\max\{\kappa-2,d_0\}.}
\tag{15}
$$

To justify it without deleting $\delta$, fix a pair and an $E_0$ attaining the rank in (14). A minor of $\delta+t\overline E_0$ of that rank has a nonzero leading coefficient, supplied by $\overline E_0$. It is nonzero for generic $t$. The corresponding nonempty rank open then spreads to the full actual coefficient family. The affine correction can increase the rank further, so equality is not asserted in (15).

**Secondary repair criterion.** Under (4), the full two-variable extension is generically concentrated if

$$
\boxed{\kappa\le2,\qquad d_0=0.}
\tag{16}
$$

The bottom vanishes by (15), its upper partner vanishes by top duality, and the finite two-variable filtration confines all cohomology to the two-endpoint enlargement of the preceding window. Thus the remaining degrees are exactly within the required even-dimensional window.

If $P_0=0$, condition $d_0=0$ is automatic. If $\dim P_0\le1$, the accepted collective faithfulness of degree-$(q-2)$ action makes a generic $E$ injective on $P_0$, again giving $d_0=0$. No bound $\kappa\le2$ is obtained from collective faithfulness alone.

## Higher-codimension repair needs an extra evaluation condition

For $\ell>1$, theorem (7) still fixes the envelope, but it does not make $\mathcal B\to\operatorname{Hom}(\overline M,I)$ surjective onto arbitrary matrices. An explicit sufficient replacement is the following condition on the generic $E$ kernel:

$$
\boxed{
\operatorname{rank}\left[
\overline U/H\longrightarrow\Lambda^{2p}W,
\quad b\longmapsto mb
\right]=\ell
\quad\text{for every nonzero }
\overline m\in(L_E+P_0)/P_0.}
\tag{17}
$$

Under (17), the actual pair family restricted to this projected kernel has maximum rank $\min\{\kappa-d_0,2\ell\}$. Indeed evaluation at every nonzero $\overline m$ is onto $I\oplus I$, because the two coefficient directions vary independently and each is dual to the injective product map in (17). If the maximum matrix rank were smaller than both the source dimension and $2\ell$, take a nonzero vector in its generic kernel. Differentiation of that maximal-rank family would force every coefficient evaluation at this vector into the proper generic image, contradicting that surjectivity.

Thus (14) and (15) become, respectively,

$$
\dim\ker(\overline E|_K)=\max\{\kappa-2\ell,d_0\},
\qquad
\boxed{\dim H_C^p\le\max\{\kappa-2\ell,d_0\}.}
\tag{18}
$$

Condition (17) is additional: hypothesis (3) controls nonzero vectors in $\overline K$, not every vector of the larger envelope or its $E$ kernel. For $\ell=1$ it is automatic by the zero common radical on $\overline U$, recovering (14)–(16).

## Scope

The new persistence threshold is $\overline k>2\ell$, reflecting two independently varying primary coefficients and the exact normal space in (5). The result fixes only the envelope of the constant common kernel. The radicals of individual multipliers may have other moving components, and no persistent type is assumed for those full radicals.

In the response-line case, $\ell=1$ and $\overline k>2$ already imply the fixed envelope and actual two-hyperplane freedom. This gives a uniform reduction of every such larger constant-kernel branch to the actual odd-action corank on one fixed space, retaining the primitive correction through (15). It does not yet prove that this corank is at most two. The cases $\overline k\le2\ell$ do not satisfy the normal-kernel argument, and no constancy is asserted there.

A further nonzero secondary observation can improve (15). For example, if the leading map $E|_K$ has a one-dimensional kernel and the projection of $\delta$ on that line to $J^*/E(K)$ is nonzero, then $\delta+tE$ is injective for generic $t$. Vanishing of this first projected observation would not rule out higher-order repair. Neither observation is evaluated here.

The remaining all-dimension question is to control the actual $E$ kernel of the fixed zero-product envelope, or use the remaining secondary action to repair it. The present theorem does not replace that question with an arbitrary-matrix corank assertion.
