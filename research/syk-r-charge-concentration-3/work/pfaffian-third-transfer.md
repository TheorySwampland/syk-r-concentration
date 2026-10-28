# Pfaffian third transfer

Date: 2026-10-28. Status: the anchored free comparison, forced constant extension blocks, and actual third-obstruction formula below are proved. They do not yet prove injectivity of the outgoing $d_3$ on the Tor quotient.

The unit [entry](../ENTRY.md) was reread in full on continuation from commit 28623f0. The accepted [scalar Pfaffian theorem](pfaffian-normal-family.md) and [exterior transfer](pfaffian-exterior-transfer.md) are inputs. This note keeps the actual $\eta$ complex and actual two-form coefficients, with all incoming cokernels. No finite parameter rank calculation, independent audit, RESULT edit, or commit is used.

## Ordinary resolution and its fold

Write $q=2h+1$, $R=\mathbb C[b_{ij}]$ with $\deg b_{ij}=2$, and let

$$
\mathcal D=(R\otimes\Lambda U,\Psi(b)\wedge-),
\qquad H=H(\mathcal D).
$$

The Sam–Weyman filtrations of the scalar homology give the pure factors $M_i\otimes\det U$, for $0\le i\le h-1$, with multiplicity

$$
m_i=h-i.
\tag{1}
$$

Indeed, $M_i$ occurs at Koszul degrees $i,i+2,\ldots,2h-2-i$, giving $h-i$ occurrences after passing through both halves of the Koszul duality filtration.

A graded horseshoe resolution of $H$ has the generator weights

$$
\begin{array}{c|cccc}
& P_0&P_1&P_2&P_3\\
\hline
M_i\text{ factor}&q+i&2q-1-i&2q+1+i&3q-i.
\end{array}
\tag{2}
$$

It is minimal. Between each pair of consecutive resolution columns, the smallest source weight exceeds the largest target weight by at least two. Thus every anchor entry has positive $R$ degree, including the off-diagonal entries recording extensions of the pure factors.

Fold this ordinary resolution so the differential has physical degree $q$. The folded free pieces $F_s=P_s(sq)$ have generator weights

$$
\boxed{
F_{0,i}:q+i,\quad
F_{1,i}:q-1-i,\quad
F_{2,i}:1+i,\quad
F_{3,i}:-i.}
\tag{3}
$$

The displayed weight is the actual degree of a free generator; the shift notation follows the usual graded-module convention.

## An actual free-flag comparison

[Brown–Erman, *Minimal free resolutions of differential modules*, Theorem 3.2](https://arxiv.org/pdf/2103.08471) gives a free-flag resolution of the actual differential module $\mathcal D$ on $\bigoplus_{s=0}^3F_s$, whose differential is

$$
T=T_1+T_2+T_3.
\tag{4}
$$

Here $T_j$ decreases the flag index by $j$, $T_1$ is the ordinary resolution differential, and every term has physical degree $q$. The higher maps are the actual extension data of $\mathcal D$, not arbitrarily chosen operations.

This comparison is a homotopy equivalence. The original $\mathcal D$ is itself a finite free flag: multiplication by every component of $\Psi$ strictly raises $U$ degree. Applying the free-flag lifting and uniqueness statement in Brown–Erman, Lemma 2.11, to both resolutions of $\mathcal D$ gives inverse maps up to $R$-linear homotopy.

Consequently this particular comparison survives arbitrary base change, including $b_{ij}\mapsto\beta_{ij}\in\Lambda^2W$. Tensoring with the actual $\eta$ complex also preserves it under the graded tensor convention. Thus a legitimate replacement of the physical complex is

$$
\boxed{
\left(\bigoplus_{s=0}^3F_s\otimes_R\Lambda W,\,
D_\eta+T_1(\beta)+T_2(\beta)+T_3(\beta)\right).}
\tag{5}
$$

This does not replace $\mathcal D$ by its homology or by the fold of its ordinary resolution alone.

## Allowed higher maps

The weights (3) determine the coefficient weights in every higher block:

$$
\begin{aligned}
T_2:F_{2,i}\to F_{0,j}
&\quad\text{has coefficient weight }1+i-j,\\
T_2:F_{3,i}\to F_{1,j}
&\quad\text{has coefficient weight }1+j-i,\\
T_3:F_{3,i}\to F_{0,j}
&\quad\text{has coefficient weight }-i-j.
\end{aligned}
\tag{6}
$$

A nonzero scalar coefficient has even, nonnegative weight. In particular,

$$
\boxed{
T_3\text{ has only the constant block }
F_{3,0}\longrightarrow F_{0,0}.}
\tag{7}
$$

The only possible constant $T_2$ blocks are

$$
F_{2,i}\longrightarrow F_{0,i+1},
\qquad
F_{3,i+1}\longrightarrow F_{1,i}
\qquad(0\le i\le h-2).
\tag{8}
$$

These are permitted by the equivariant determinant characters as well. Equivariant choices of the free comparisons can be made in characteristic zero, so each is an identity on its exterior representation tensor a map of multiplicity spaces.

## The unit volume forces actual nonzero blocks

The constants in (7)–(8) are not merely allowed. Their ranks are forced by the actual derived fiber.

Tensor the homotopy equivalence with $k=R/(b_{ij})$. The original fiber is exactly

$$
(\Lambda U,\omega_U\wedge-),
\qquad
H=\bigoplus_{r=1}^{q-1}\Lambda^rU.
\tag{9}
$$

In the anchored model, every entry of $T_1$ vanishes at this fiber, as do all positive-degree entries of $T_2$. Only (7)–(8) remain. In particular there is no fiber homology in weight zero, negative weights, or weights at least $q$.

The weight-zero source and weight-$q$ target are both $h$-dimensional multiplicity spaces. No other constant differential meets either. Therefore

$$
\boxed{
T_3:F_{3,0}\xrightarrow{\;\sim\;}F_{0,0}.}
\tag{10}
$$

After independent constant changes of basis, this block is the identity matrix on $\mathbb C^h$.

Similarly, absence of homology in weight $-(i+1)$ and weight $q+i+1$ forces

$$
\boxed{
\begin{aligned}
T_2:F_{3,i+1}\to F_{1,i}&\text{ is injective},\\
T_2:F_{2,i}\to F_{0,i+1}&\text{ is surjective}.
\end{aligned}}
\tag{11}
$$

On multiplicity spaces these have dimensions $m_i-1\to m_i$ and $m_i\to m_i-1$. The remaining fiber copies are exactly one copy of $\Lambda^{i+1}U$ in $F_{2,i}$ and one copy of $\Lambda^{q-1-i}U$ in $F_{1,i}$, giving (9).

Thus the unit volume determines a nontrivial, invertible third extension block uniformly in $q$. This uses an exact homotopy comparison and its derived fiber, not a dimension guess about an abstract module with the same ordinary homology.

## Actual Tor-three obstruction

In (5), retain $D_\eta$ as an actual differential. Write a first-wall Tor-three representative as $a_3\in F_3\otimes\Lambda W$ with $D_\eta a_3=0$. Being a cycle for the first Tor differential means that a correction $a_2$ exists with

$$
D_\eta a_2=-T_1a_3.
\tag{12}
$$

All signs here are those of the graded tensor differential in (5). The outgoing $d_2$ is represented by

$$
\boxed{b_1=T_2a_3+T_1a_2.}
\tag{13}
$$

It is $D_\eta$-closed. If its Tor class vanishes, modify $a_2$ by an actual $\eta$-cycle to remove the relevant $T_1$ boundary and choose $a_1$ satisfying

$$
D_\eta a_1=-(T_2a_3+T_1a_2).
\tag{14}
$$

The outgoing third obstruction is

$$
\boxed{
d_3[a_3]
=
\left[T_3a_3+T_2a_2+T_1a_1\right].}
\tag{15}
$$

Its target is the actual Tor-zero quotient after the $d_2$ image has been removed. Applying $D_\eta$ to the bracket, using (12), (14), $T_1^2=0$, and $T_1T_2+T_2T_1=0$, gives zero.

Changes of the lifts produce precisely the ordinary incoming image and the preceding $d_2$ indeterminacy. Thus (15) retains both the $\eta$-primitive corrections and the incoming cokernel. It does not identify $d_3$ with its first summand alone.

At physical degree $q+1$, a component $a_1$ in $F_{1,j}$ has $W$ degree $j+2\le h+1$. Full generic $\eta$ has no cohomology there, and there is no incoming boundary in that degree. Hence the primitive in (14), when it exists, is unique. The $a_2$ components have $W$ degrees $q-i$ and can have genuine $\eta$-cohomology; their ambiguity is retained in (15).

The first term of (15) is explicit: it is the invertible constant block (10), acting only on the $M_0$ multiplicity components and leaving the $W$ factor unchanged. The other terms can still cancel that contribution in the actual target quotient. No theorem excluding such cancellation has been established here.

## Exact cancellation and its limit

All constant blocks (10)–(11) can be canceled over $R$ by polynomial unit-pivot operations. Cancellation remains a homotopy equivalence after the actual two-form substitution. It leaves one copy in each exterior degree $1,\ldots,q-1$.

A concrete representative of that residual differential comes directly from the original volume pivot. Put

$$
\psi=\Psi-\omega_U,\qquad
K=\bigoplus_{r=1}^{q-1}\Lambda^rU,
$$

and let $h_\omega$ extract the $U$-volume coefficient and send it to $1$. If $\pi_K$ projects onto the interior degrees, the exact physical residual is

$$
\boxed{
D_{\mathrm{red}}
=
D_\eta+\pi_K\varepsilon_\psi|_K
-\pi_K\varepsilon_\psi h_\omega\varepsilon_\psi|_K.}
\tag{16}
$$

There are no later returns: $h_\omega(D_\eta+\varepsilon_\psi)h_\omega=0$. The two coefficient lines in the quadratic term are the same actual Pfaffian forms as in the linear term.

The canceled model need not retain the original flag. Cancellation of all $F_3$ free generators therefore does not prove that every Tor-three class is killed on its original page. Formula (15), or the actual residual (16), is still required. The completed gain is the forced unit extension and an exact expression for its corrected action, not first-wall vanishing.
