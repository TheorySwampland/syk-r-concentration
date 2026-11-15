# Volume transfer through the actual body cohomology

Date: 2026-11-15. Status: the finite cohomology transfer, exact rational factorization, and first-failure comparison below have complete derivations, pending independent review. They reduce the remaining volume correction through the actual body cohomology, with its full secondary operator retained. Their ranks are not proved uniformly, and RC remains unresolved.

The [entry](../ENTRY.md) governs the task. Inputs are the exact blocks in [the all-odd-degree volume reduction](odd-volume-reduction.md) and [the interior relation criterion](odd-volume-interior-relation.md). No independent-matrix assumption or finite parameter computation is used.

## A finite second transfer

Use the full coefficient $C=f\nu+\delta$ with $\dim L=q$ and the volume reduction's decomposition

$$
d_C=
\begin{pmatrix}
c&0&0\\
v&D_0&0\\
f&w&-c
\end{pmatrix}
\quad\text{on}\quad E\oplus\mathcal M\oplus\nu E,
\qquad E=\Lambda W.
\tag{1}
$$

The actual identities are

$$
c^2=D_0^2=wv=0,\qquad D_0v=-vc,\qquad wD_0=cw.
\tag{2}
$$

Put

$$
A=H_c(E),\qquad Z=H_{D_0}(\mathcal M).
$$

Choose graded vector-space contractions $(I_A,P_A,h_A)$ and $(I_Z,P_Z,h_Z)$ for the first and middle diagonal complexes. For the last complex $-c$, use $(I_A,P_A,-h_A)$. Their direct sum contracts the block diagonal differential in (1) to $A\oplus Z\oplus\nu A$ with zero differential.

The remaining perturbation is strictly lower triangular in these three blocks. The only path using two offdiagonal arrows is $E\xrightarrow{v}\mathcal M\xrightarrow{w}\nu E$, and no path uses three. The finite transfer therefore terminates exactly after its quadratic term. Define

$$
\alpha=P_ZvI_A,\qquad
\beta=P_AwI_Z,\qquad
S=P_Awh_ZvI_A.
\tag{3}
$$

Then the complete transferred differential is

$$
\boxed{
d^{\rm tr}_f=
\begin{pmatrix}
0&0&0\\
\alpha&0&0\\
fI_A-S&\beta&0
\end{pmatrix}
\quad\text{on }A\oplus Z\oplus\nu A.
}
\tag{4}
$$

Here $\alpha_p:A^p\to Z^{p+q}$, $\beta_p:Z^p\to A^p$, and $S_p:A^p\to A^p$. The last copy of $A$ has the physical degree shift $q$. The sign in $fI_A-S$ is the standard negative second transfer term $-PThTI$.

This is a homotopy equivalence for every $f$, including values where its scalar block is singular. All original incoming boundaries are retained. In particular $(d_f^{\rm tr})^2=0$ gives

$$
\beta_{p+q}\alpha_p=0.
\tag{5}
$$

It does not give $\alpha_p\beta_p=0$. The latter order is precisely the first nontrivial differential on $Z$ after cancelling the volume pair.

For a direct check of (5), substitute $I_ZP_Z=1-D_0h_Z-h_ZD_0$ between $w$ and $v$. Equations (2) turn $wI_ZP_Zv$ into $-cwh_Zv+wh_Zvc$. Projection by $P_A$ and restriction by $I_A$ kill both terms. Thus this relation also follows directly from the actual chain maps.

## Exact rational differential on the middle cohomology

Outside the finite union of the spectra of the degreewise operators $S_p$, every $fI_A-S$ is invertible. Cancel that contractible pair in (4). The remaining complex has underlying graded space $Z$ and exact differential

$$
\boxed{
\mathscr D_f^p=-\alpha_p(fI_{A^p}-S_p)^{-1}\beta_p:
Z^p\longrightarrow Z^{p+q}.
}
\tag{6}
$$

Equation (5) ensures $\mathscr D_f^{p+q}\mathscr D_f^p=0$. Consequently

$$
\boxed{
H_C^p\simeq
\ker\mathscr D_f^p/\operatorname{im}\mathscr D_f^{p-q}
}
\tag{7}
$$

for generic $f$ with the other coefficient components fixed. This is an exact factorization through the body cohomology $A^p$, rather than through all of $E^p$. The same $S_p$ occurs in every resolvent term; its entries are not independent parameters.

For example, writing $r_p=\operatorname{rank}\mathscr D_f^p$, one has

$$
r_p\le\min\{\operatorname{rank}\alpha_p,
\operatorname{rank}\beta_p,\dim A^p\},
\qquad
h_C^p=\dim Z^p-r_p-r_{p-q}.
\tag{8}
$$

These are necessary rank budgets, not sufficient injection criteria. Separate injectivity or rank information for $\alpha$ and $\beta$ does not determine the rank of their correlated resolvent product.

Different choices of the diagonal contractions change the presentation of $S$ and its coupled maps. Equations (4) and (7) concern homotopy-equivalent full complexes; neither singles out the secondary operator independently of that equivalence.

## First-failure consequence

Now use the first-failure setting

$$
q=2h+1,\quad N=2p+q+1,\quad\dim W=2p+1,
\qquad\operatorname{supp}A\subseteq[p-h,p+h+1].
\tag{9}
$$

In particular $A^{p-q}=0$, so the incoming differential in (7) vanishes. The exact bottom group is

$$
\boxed{
H_C^p\simeq
\ker\bigl[\alpha_p(fI-S_p)^{-1}\beta_p:
Z^p\to Z^{p+q}\bigr]
}
\tag{10}
$$

for generic $f$. Hence

$$
\boxed{
h_C^p\ge\dim\ker\beta_p,\qquad
h_C^p\ge\dim Z^p-\dim A^p.
}
\tag{11}
$$

The first kernel is permanent when only $f$ varies. Indeed a vector in $\ker\beta_p\subseteq Z^p$ is a cycle of (4) with both $A$ coordinates zero, for every $f$. An incoming boundary into its middle component would come from $\alpha_{p-q}A^{p-q}$, which is zero. Thus it gives an actual nonzero class for every $f$, including the finite exceptional values. Formula (11)'s second bound also holds for all $f$ by upper semicontinuity from the generic value on this fixed coefficient line.

This permanence is relative to the fixed lower components $c,C_1,\ldots,C_{q-1}$. It is not a generic counterexample unless that kernel persists for their full generic values.

## Identification with the interior relation

The middle complex $(\mathcal M,D_0)$ can instead be contracted first over the body $c$. All of its intermediate paths stay in $L$-degrees $1,\ldots,q-1$, because every perturbation increases that degree. Thus its transfer is precisely the restriction of the operators $D_i$ from [the interior relation note](odd-volume-interior-relation.md), with the full corrections retained.

At total degree $p$, that complex has source

$$
S_{\rm int}=\bigoplus_{r=1}^h\Lambda^rL\otimes A^{p-r},
$$

and at degree $p+q$ it has target

$$
T_{\rm int}=\bigoplus_{t=h}^{q-1}\Lambda^tL\otimes A^{p+q-t}.
$$

Its differential is exactly $M:S_{\rm int}\to T_{\rm int}$. There is no incoming degree-$p-q$ term, by (9). There is no outgoing degree-$p+2q$ term either: the largest possible total degree of this internal body complex is $p+h+1+(q-1)=p+3h+1<p+2q$. Therefore

$$
\boxed{Z^p\simeq\ker M,\qquad Z^{p+q}\simeq\operatorname{coker}M.}
\tag{12}
$$

These are full cohomology identifications, not selected subspaces.

There is also a direct elementary description of all maps in (10). In the interior note's notation, the complete degree-$p$ matrix is

$$
\begin{pmatrix}B&M\\fI_U+K&R\end{pmatrix},
\qquad U=A^p.
\tag{13}
$$

Choose complements to $\ker M$ and $\operatorname{im}M$, and let $h_M:T_{\rm int}\to S_{\rm int}$ be the inverse of $M$ on its image and zero on the chosen target complement. Set

$$
\bar B:U\xrightarrow{B}T_{\rm int}\twoheadrightarrow\operatorname{coker}M,
\qquad R_0=R|_{\ker M},\qquad
S_0=Rh_MB-K.
\tag{14}
$$

Cancelling the full-rank complementary block of $M$ in (13) gives the exact smaller matrix

$$
\begin{pmatrix}
\bar B&0\\
fI_U-S_0&R_0
\end{pmatrix}:
U\oplus\ker M\longrightarrow\operatorname{coker}M\oplus U.
\tag{15}
$$

For instance the image-$M$ equation fixes the complementary source as $-h_MB u$, which changes the lower-left block to $fI_U+K-Rh_MB$. Thus, for generic $f$,

$$
\boxed{
H_C^p\simeq
\ker\left[\bar B(fI_U-S_0)^{-1}R_0:
\ker M\to\operatorname{coker}M\right].
}
\tag{16}
$$

This gives a compatible realization of $\alpha_p,\beta_p,S_p$ as $\bar B,R_0,S_0$. The source correction $Rh_MB$ is essential: deleting it replaces the actual secondary operator by a different one.

In particular $\ker M\cap\ker R$ consists of permanent classes for all $f$. Necessary conditions for a scalar-volume repair at fixed lower components are

$$
\boxed{
R_0\text{ injective},\qquad
\dim\ker M\le\operatorname{rank}\bar B,
\qquad\dim\ker M\le\dim U.
}
\tag{17}
$$

The remaining condition is transversality of the actual moving subspace $(fI_U-S_0)^{-1}R_0(\ker M)$ to $\ker\bar B$. The separate conditions (17) do not imply it. In particular, one scalar parameter does not turn that resolvent orbit into an arbitrary family of subspaces.

## Remaining target

The two uniform routes now meet at one complete kernel and cokernel: $\ker M$ and $\operatorname{coker}M$. The simplest sufficient theorem would kill the former. If it is nonzero, (16) retains its full repair problem inside the actual body group $H_c^p$. Establishing generic injection of that correlated resolvent product, or proving a permanent kernel for full generic lower coefficients, remains necessary. Neither outcome follows from the factorization alone.
