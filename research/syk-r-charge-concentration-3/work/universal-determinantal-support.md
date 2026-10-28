# Exact incoming support and its dual depth

Date: 2026-10-28. Status: the rank-stratum, local normal-form, and depth statements below are proved by the displayed arguments; independent review is pending. They concern an actual matrix in the universal coefficient complex. They do not prove the outgoing rank needed for RC.

The unit [entry](../ENTRY.md) and [specified proposition](../input/39-syk-r-charge-concentration.md) were read in full. No finite parameter enumeration, numerical rank certificate, or independent audit of the inherited reductions is used.

For every odd $q\ge3$ and $N\ge2q$, the rank strata of the incoming universal matrix $V\to\Lambda^{q+1}V$ have exact common-factor descriptions and codimensions. At the generic linear-factor point, its cokernel has depth one less than the ambient dimension, while its dual has depth exactly two. The latter is an explicit second Koszul syzygy plus a free summand. Thus even the unusually strong depth of the incoming quotient does not pass to its dual or supply the missing outgoing exactness.

## Universal incoming matrix

Let

$$
V=\mathbb C^N,\qquad A=\Lambda^qV,\qquad
S=\operatorname{Sym}(A^*),\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I,
$$

and write

$$
m=\binom Nq,\qquad b=\binom N{q+1}.
$$

The actual incoming map at physical degree $q+1$ is

$$
\mathsf A:S(-1)\otimes V\longrightarrow
S\otimes\Lambda^{q+1}V,
\qquad v\longmapsto\mathcal C v.
\tag{1}
$$

For a coefficient $C$, put

$$
K_C=\{v\in V:vC=0\},\qquad t_C=\dim K_C.
$$

There is a coefficient with $K_C=0$: take the sum of volume forms on two disjoint q-planes. Multiplication by a vector from either plane gives a distinct mixed multidegree, and spectator vectors give another distinct component. Hence all vector components must vanish. This uses $q\ge2$ and $N\ge2q$.

Consequently (1) has generic rank N and is injective over the polynomial domain S. Define

$$
G=\operatorname{coker}\mathsf A.
\tag{2}
$$

It has a length-one free presentation, generic rank $b-N$, and its nonfree locus is the maximal-minor locus of (1).

## Every corank stratum

For $t\ge1$, let

$$
Z_t=\{C\in A:t_C\ge t\}.
$$

The elementary factor identity is

$$
U\subseteq K_C
\quad\Longleftrightarrow\quad
C\in\Lambda^tU\wedge\Lambda^{q-t}(V/U)
\qquad(\dim U=t).
\tag{3}
$$

Choose a basis of U. The equation $u_iC=0$ says that every nonzero exterior monomial of C contains $u_i$; imposing this for all basis vectors proves (3). The right side is interpreted through a complement, and its image in $\Lambda^qV$ is independent of that complement.

**Theorem.** For $1\le t\le q-2$, $Z_t$ is irreducible and

$$
\boxed{
\operatorname{codim}_A Z_t
=m-t(N-t)-\binom{N-t}{q-t}.}
\tag{4}
$$

Moreover,

$$
\boxed{
Z_{q-1}=Z_q=\{\text{decomposable q-forms, including zero}\},
\qquad
\operatorname{codim}Z_q=m-q(N-q)-1,}
\tag{5}
$$

and $Z_t=\{0\}$ for $q<t\le N$.

**Proof.** The incidence over $\operatorname{Gr}(t,V)$ with fiber $\Lambda^tU\otimes\Lambda^{q-t}(V/U)$ is an irreducible vector bundle of dimension

$$
t(N-t)+\binom{N-t}{q-t}.
$$

Its projectivization maps properly onto $\mathbb P(Z_t)$. When $t\le q-2$, choose the residual $(q-t)$-form to be the sum of volumes on two disjoint $(q-t)$-planes in $V/U$. The dimension inequality

$$
N-t\ge2(q-t)
$$

follows from $N\ge2q$. As in the proof of generic injectivity of (1), this residual form has no vector annihilator. Thus $K_C=U$ for this coefficient, and the same property holds on a nonempty open of the incidence. The generic fiber consists of the unique plane $U=K_C$. This proves (4).

When $t=q-1$, the residual factor is a one-form, so every nonzero C in (3) is already decomposable. The same locus occurs for $t=q$. Its nonzero projectivization is the Plücker Grassmannian $\operatorname{Gr}(q,V)$, giving (5). Finally a nonzero q-form cannot be divisible by more than q independent vectors, proving the last assertion. $\square$

The possible nonzero coranks are therefore

$$
1,2,\ldots,q-2,q,
$$

with a genuine gap at $q-1$. In determinantal notation,

$$
\sqrt{I_{N-t+1}(\mathsf A)}=I(Z_t).
\tag{6}
$$

Equation (6) determines the support and height of every nontrivial minor ideal. It does not assert global reducedness of those ideals.

## The maximal-minor height gap

At $t=1$, (4) simplifies to

$$
\boxed{c:=\operatorname{ht}I_N(\mathsf A)
=\binom{N-1}{q}-N+1.}
\tag{7}
$$

For an independent $b\times N$ matrix, the corank-one variety has codimension $b-N+1$. The actual deficit is exactly

$$
\boxed{(b-N+1)-c=\binom{N-1}{q+1}.}
\tag{8}
$$

This follows directly from Pascal's identity. Thus replacing the actual maximal-minor height by the independent-matrix value loses an explicitly positive, exponentially large quantity in the first-wall regime. Any generic-perfection argument requiring that expected height is inapplicable to (1). This is a statement about the actual incoming matrix, not merely a warning that the full coefficient space is smaller than the space of arbitrary matrices.

At the first uniform wall $N=3q+3$,

$$
c=\binom{3q+2}{q}-3q-2,
\qquad
(b-N+1)-c=\binom{3q+2}{q+1}.
\tag{9}
$$

## Generic reducedness of the linear-factor stratum

Let $C=uD$ be a coefficient with $K_C=\mathbb C u$. Choose $V=\mathbb C u\oplus W$, with D having no vector annihilator in W. On the corresponding incidence chart, a first-order variation has the form

$$
\dot C=u\dot D+\dot uD,
\qquad\dot u\in W.
\tag{10}
$$

This parametrization has injective derivative. The summand without u is $\dot uD$, so it vanishes only when $\dot u=0$, and then $\dot D=0$. Conversely, the tangent condition for the maximal-minor scheme of (1) is

$$
\dot C\,u\in CV.
\tag{11}
$$

Indeed, after an invertible rank-$(N-1)$ block is canceled, the first derivative of the remaining column is the map from $K_C$ to the cokernel of $\mathsf A_C$. If (11) holds, choose $w\in V$ with $\dot C\,u=Cw$. Since q is odd,

$$
u(\dot C+Dw)=0.
$$

The one-vector case of (3) gives $\dot C=-Dw+u\dot D$, which is exactly (10). Thus the determinantal tangent space is the tangent space of the smooth common-factor incidence chart and has codimension c.

The plane $K_C$ depends regularly on C in this constant-corank locus: it is recovered as the kernel of a matrix with a fixed nonzero rank-$(N-1)$ minor. Hence the incidence chart and $Z_1\setminus Z_2$ are isomorphic locally. The preceding tangent calculation shows that the maximal-minor scheme is reduced and smooth there. In particular it is reduced at the generic point of $Z_1$.

## The exact local Koszul model

Let $\mathfrak p=I(Z_1)$ be the prime of the irreducible linear-factor locus, put

$$
R=S_{\mathfrak p},\qquad \mathfrak m=\mathfrak pR,\qquad k=R/\mathfrak m.
$$

This is a regular local ring of dimension c. Over k, the matrix (1) has corank one. Unit row and column operations therefore cancel an identity block of size $N-1$, leaving one column

$$
R\xrightarrow{(f_1,\ldots,f_{b-N+1})^{\mathsf T}}R^{b-N+1}.
\tag{12}
$$

Its entries generate $I_N(\mathsf A)R=\mathfrak m$, by generic reducedness. Choose c of them whose images form a basis of $\mathfrak m/\mathfrak m^2$. They are a regular system of parameters $x_1,\ldots,x_c$. Every remaining entry is an R-linear combination of these parameters, and elementary row operations remove those combinations. Thus

$$
\boxed{
G_{\mathfrak p}\cong
\operatorname{coker}\left[R\xrightarrow{(x_1,\ldots,x_c)^{\mathsf T}}R^c\right]
\oplus R^{\binom{N-1}{q+1}}.}
\tag{13}
$$

Dualizing (13) gives the exact companion form

$$
\boxed{
(G^*)_{\mathfrak p}\cong
\Omega_R^2k\oplus R^{\binom{N-1}{q+1}},}
\tag{14}
$$

where $\Omega_R^2k=\ker[R^c\xrightarrow{(x_1,\ldots,x_c)}R]$. Also

$$
\boxed{\operatorname{Ext}^1_S(G,S)_{\mathfrak p}\cong k.}
\tag{15}
$$

All statements are over the actual coefficient localization, not over a generic-matrix parameter ring. The free-summand rank in (13)--(14) is exactly the height deficit (8).

## Depth consequence

For any prime $\mathfrak q$ of S, the presentation (1) localizes to a free module precisely off $Z_1$. At a point of $Z_1$, canceling all unit blocks leaves a nonzero minimal length-one free presentation. Hence

$$
\boxed{
\operatorname{depth}G_{\mathfrak q}
=\begin{cases}
\operatorname{ht}\mathfrak q,&\mathfrak q\notin Z_1,\\
\operatorname{ht}\mathfrak q-1,&\mathfrak q\in Z_1.
\end{cases}}
\tag{16}
$$

One can read the second value directly from the Koszul resolution of the residue field at $\mathfrak q$. Ext into the two free modules vanishes below the local dimension. In top degree their connecting map is zero because the presentation entries lie in the maximal ideal. The first nonzero Ext into G is therefore one degree lower.

It follows that G satisfies Serre's $S_{c-1}$ condition and fails $S_c$ at $\mathfrak p$. In this range $c\ge5$, so G is in particular reflexive. In contrast, (14) gives

$$
\boxed{
\operatorname{depth}(G^*)_{\mathfrak p}=2,
\qquad
\operatorname{pd}_R(G^*)_{\mathfrak p}=c-2.}
\tag{17}
$$

For the depth statement, use $0\to\mathfrak m\to R\to k\to0$ and $0\to\Omega_R^2k\to R^c\to\mathfrak m\to0$. The first nonzero residue-field Ext of $\mathfrak m$ occurs in degree one and that of $\Omega_R^2k$ in degree two. The projective-dimension statement follows directly from the truncated length-c Koszul resolution of k; minimality prevents a shorter free resolution.

Thus the dual of this very-high-depth actual quotient is only a second syzygy at its generic nonfree point. High codimension of the nonfree locus and a short original presentation do not imply high depth or short projective dimension after dualization.

## Consequence for the universal RC complex

At physical degree $q+1$, the next universal differential induces

$$
\overline d:G\longrightarrow S(1)\otimes\Lambda^{2q+1}V,
\qquad
\mathcal H^{q+1}=\ker\overline d.
\tag{18}
$$

The quotient G is torsion-free, so its submodule $\mathcal H^{q+1}$ is torsion-free. Consequently

$$
\boxed{
\mathcal H^{q+1}\otimes_S\operatorname{Frac}S=0
\quad\Longleftrightarrow\quad
\mathcal H^{q+1}=0.}
\tag{19}
$$

This is consistent with the inherited reflexive-module statements and is not claimed as a new vanishing theorem. The new exact geometry (4)--(17) isolates what the incoming map does supply. It does not bound the rank of $\overline d$ in (18). In particular, an acyclicity argument cannot replace that still-unknown rank by the expected height of a matrix of independent entries, nor transfer G's $S_{c-1}$ condition to its dual.

The full generic vanishing at $N=3q+3$ requires $\overline d$ to be injective. More generally, the desired strict-window theorem requires the corresponding later universal homology modules to be torsion. Neither conclusion follows from the support geometry of the first incoming matrix alone. The useful remaining input would have to constrain the actual outgoing map together with this local model, or distinguish its homology from the explicit dual Koszul defect (14).
