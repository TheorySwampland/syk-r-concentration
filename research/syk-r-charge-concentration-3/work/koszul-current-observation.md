# Derivation closure and the conormal kernel

Date: 2026-10-28. Status: the exact identification below is proved. It describes the information supplied by all current-derivation iterates; it does not prove that their common kernel is zero.

Use the ordinary square-jet complex and the proved notation of [koszul-critical-relation.md](koszul-critical-relation.md). Let $H_1=H_1(K)$, $A=R/I$, $x=a_0$, and identify $M=xH_1$ with its secondary presentation, with the understood one-unit internal-degree shift. Its generators are denoted $\gamma_j$, corresponding to $x\mu_j$, for $2\le j\le n$.

The coefficient module $xA$ identifies with $x\mathcal Q$, where

$$
\mathcal Q=
\frac{\mathbb C[a_2,\ldots,a_n]}
{\left(\sum_{i,j\ge2,\ i+j=r}a_i a_j:4\le r\le n+1\right)}.
\tag{1}
$$

In particular $a_0=a_1=0$ on $\mathcal Q$, while $a_n$ is regular.

## The conormal row

Reducing the coefficients of a Koszul cycle modulo I gives the well-defined ordinary conormal map

$$
\rho:H_1\longrightarrow A^{n+1}.
\tag{2}
$$

Boundaries have all their coefficients in I, which proves well-definedness. On M its image lies in $(xA)^{n+1}$. Divide out the displayed common x using the identification $xA\simeq x\mathcal Q$; this does not invert x in A. The resulting map is

$$
G:M\longrightarrow\mathcal Q^{n+1},\qquad
G(\gamma_j)=-2j a_j e_0+
\sum_{r=1}^{j-2}(3r-2j)a_{j-r}e_r.
\tag{3}
$$

Define its nonzero row maps by

$$
T_r(\gamma_j)=(3r-2j)a_{j-r},\qquad
0\le r\le n-2,
\tag{4}
$$

where an index below two gives zero. Then $G=(T_0,\ldots,T_{n-2})$ after omitting zero rows, and $T_0=-d_2$ for the explicit secondary map $d_2\gamma_j=2j a_j$. Thus

$$
\boxed{\ker G=M\cap\ker\rho.}
\tag{5}
$$

The right side is the ordinary syzygetic defect restricted to the first-coefficient image. It is not asserted to have source-origin support.

## Unit-current derivation

For $1\le k\le n-1$, the actual unit-current infinitesimal action is

$$
D_k a_i=a_{i-k},\qquad D_k e_i=2e_{i-k},
\tag{6}
$$

with negative indices zero. It preserves the Koszul differential because $D_kb_i=2b_{i-k}$. On the current generators,

$$
D_k\mu_j=3\mu_{j-k},\qquad
D_k\gamma_j=3\gamma_{j-k},
\tag{7}
$$

where $\gamma_1=0$ and smaller indices also vanish. These identities follow either by coefficient collection or by the transformation of the current under $A(z)\mapsto u(z)A(z)$ and $E(z)\mapsto u(z)^2E(z)$.

Since $D_kx=0$, the action descends to both $xA$ and $\mathcal Q$. The commutator of the semilinear source and target actions with the $\mathcal Q$-linear map $d_2$ is again $\mathcal Q$-linear, and

$$
\boxed{[D_k,d_2](\gamma_j)
=2(3k-2j)a_{j-k}=2T_k(\gamma_j).}
\tag{8}
$$

The derivatives of coefficients cancel in this commutator. Thus the first unit-current commutators already recover every row of the conormal map.

## One translation generates the same family

The binary-form translation used in the rectangle branch acts by

$$
D a_i=(n-i+1)a_{i-1},\qquad
D e_r=(2n-r+1)e_{r-1},\qquad
D\gamma_j=(3n-j)\gamma_{j-1}.
\tag{9}
$$

It preserves the actual square-jet ideal and differential. Direct substitution into (4) gives

$$
\begin{aligned}
[D,T_r](\gamma_j)
&=\bigl[(3r-2j)(n-j+r+1)
-(3n-j)(3r-2j+2)\bigr]a_{j-r-1}\\
&=(r-2n)(3r+3-2j)a_{j-r-1}.
\end{aligned}
$$

Consequently

$$
\boxed{[D,T_r]=(r-2n)T_{r+1}.}
\tag{10}
$$

Every scalar needed to reach the rows $0,\ldots,n-2$ is nonzero. Starting from $T_0=-d_2$, the iterated commutators therefore generate exactly the same conormal rows as (8).

## Exact scope of the closure test

The kernel of the conormal map is stable under the actual derivations: coefficient reduction modulo the invariant ideal I is natural, including the induced action on the exterior-generator basis. Thus $\ker G$ is stable under D and under every $D_k$.

Conversely, if a submodule $W\subseteq M$ is stable under D and is contained in $\ker d_2$, equation (10) successively gives $T_rW=0$ for every r. Hence

$$
\boxed{\ker G\text{ is the largest D-stable submodule of }\ker d_2.}
\tag{11}
$$

The source-origin torsion is stable under these derivations and maps to zero under $d_2$, because its target $\mathcal Q$ has the regular variable $a_n$. It therefore lies in (5), as also follows directly from (2) and the regularity of $a_n$ on A.

Equations (8)--(11) show that repeated current derivatives do not by themselves impose a constraint beyond the actual conormal kernel. Proving this kernel zero on a specified source, or controlling its source-origin torsion in internal degree $n+2$ before the secondary shift, remains a separate obligation. In particular, replacing that obligation by collective separation on the free generators would discard the actual relations in M.
