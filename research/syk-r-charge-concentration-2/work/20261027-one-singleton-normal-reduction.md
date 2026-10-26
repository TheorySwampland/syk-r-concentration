# One-singleton reduction of the forced normal map

Date: 2026-10-27. Author: Lacia research team. Status: exact reduction to linked Boolean maps; injection is not proved. The [unit entry](../ENTRY.md) was reread in full, and the Markdown style skill was applied. No finite physical instance, enumeration, or numerical rank calculation is used.

The actual forced normal map admits a highest-vector reduction for coefficients with one singleton in each term. Its Boolean output retains the sum of all adjacent source components and the restrictions of the same global coefficient. This is the normal-map counterpart of the [power row reduction](20261027-one-singleton-row-reduction.md), for a different operator and source.

## Coefficient and invariant source

Retain the notation of the [full primitive radical theorem](20261027-full-power-primitive-radical.md):

\[
q=2s+3,\quad s\ge1,\quad n=3s+3,\quad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\quad z_i=e_if_i,\quad L=\sum_i z_i,\quad A=\sum_i\lambda_i z_i,
\]

with positive pairwise distinct weights. Put $\alpha=A^{s+1}$, $P=P_L^{2s+4}W$, $S_\alpha=C_\alpha(\Lambda^{2s}W/\mathbb CL^s)$, and let $\Pi$ be the primitive-pairing projection onto $S_\alpha^\perp$. The operator is

\[
Q_\beta=A^s\Pi C_\beta:\Lambda^{2s-1}W\longrightarrow\Lambda^{4s+4}W,
\qquad \beta w\equiv L^{s-1}C_\beta(w)\pmod{L^s}.
\tag{1}
\]

For $I\subset[n]$, write $T_I=\mathbb C[z_i:i\in I]/(z_i^2)$. Consider the actual coefficient family

\[
\boxed{\quad
\beta=\sum_{i=1}^n f_iB_i,
\qquad B_i\in(T_{[n]\setminus\{i\}})_{s+1}.
\quad}
\tag{2}
\]

Let $\mathscr U$ be the product of the unipotent groups $e_i\mapsto e_i+t_if_i$, $f_i\mapsto f_i$. These groups fix $L,A,\beta$, and hence preserve $\ker Q_\beta$. Every nonzero finite-dimensional space preserved by commuting nilpotent operators contains a nonzero common kernel vector: successively take the kernel of each operator, which remains preserved by the others. Therefore

\[
Q_\beta\text{ is injective}
\quad\Longleftrightarrow\quad
Q_\beta|_{(\Lambda^{2s-1}W)^{\mathscr U}}\text{ is injective}.
\tag{3}
\]

The invariant subspace on a single pair is $\langle1,f_i,z_i\rangle$, so

\[
(\Lambda^{2s-1}W)^{\mathscr U}
=\bigoplus_{a=0}^{s-1}\ \bigoplus_{|S|=2a+1}
f_S(T_{[n]\setminus S})_{s-a-1},
\tag{4}
\]

where $f_S$ is ordered increasingly. Multiplication by (2) can only add one singleton to an invariant source. All subsequent operators in (1) preserve its singleton pattern and orientation. Thus the different values of $a$ in (4) do not interact.

## Actual Boolean operator

Fix $a$, set $j=s-a-1$, and take an output singleton set $J$ of size $2a+2$. Put

\[
U=[n]\setminus J,\qquad m=|U|=s+2j+3.
\]

Let $P_{U,j+2}$ be the Boolean primitive space in $(T_U)_{j+2}$. The central map

\[
L_U^{s-1}:(T_U)_{j+2}\xrightarrow{\sim}(T_U)_{s+j+1}
\]

is an isomorphism, since the two degrees sum to $m$. Define

\[
C_U=\operatorname{pr}_{P_{U,j+2}}\circ(L_U^{s-1})^{-1},
\qquad
S_U=C_U\bigl(A_U^{s+1}(T_U)_j\bigr),
\tag{5}
\]

where the primitive projection is along $L_U(T_U)_{j+1}$. Equivalently, $b\equiv L_U^{s-1}C_U(b)\pmod{L_U^s}$.

The Boolean pairing is $J_U(p,p')=\operatorname{top}_U(L_U^{s-1}pp')$. It is the multiplicity-space pairing induced by the full primitive pairing between opposite singleton orientations. Positivity makes its restriction to $S_U$ nondegenerate, as in the full radical theorem. Let $\Pi_U$ project onto $S_U^{\perp_{J_U}}$ and put

\[
\boxed{\quad q_U=A_U^s\Pi_U C_U:
(T_U)_{s+j+1}\longrightarrow(T_U)_{s+j+2}.\quad}
\tag{6}
\]

These are the restrictions of the actual operators in (1), with no replacement of their coefficient dependence.

Write an invariant source in the $a$ summand as $\sum_S f_Sw_S$, where $w_S\in(T_{[n]\setminus S})_j$, and define $\epsilon(i,J)$ by $f_if_{J\setminus\{i\}}=\epsilon(i,J)f_J$. Its complete $J$ output is

\[
\boxed{\quad
(F_aw)_J
=q_U\left(
\sum_{i\in J}\epsilon(i,J)
\bigl(B_i|_U\bigr)
\bigl(w_{J\setminus\{i\}}|_{z_i=0}\bigr)
\right),\qquad U=J^c.
\quad}
\tag{7}
\]

Indeed, multiplying by $f_{J\setminus\{i\}}$ removes every variable of $B_i$ indexed by $J\setminus\{i\}$. The additional $f_i$ removes every term of $w_{J\setminus\{i\}}$ containing $z_i$. The remaining coefficient lies in $(T_U)_{s+j+1}$, and applying (5)--(6) gives (7). In particular, all adjacent source contributions are summed before the normal projection.

Combining (3)--(7) proves the exact criterion

\[
\boxed{\quad
Q_\beta\text{ is injective}
\quad\Longleftrightarrow\quad
F_a\text{ is injective for every }0\le a\le s-1.
\quad}
\tag{8}
\]

## Target and remaining rank question

For $s\ge2$, the [normal target dimension formula](20261027-forced-normal-target-dimension.md#boolean-rank) gives the rank of (6):

\[
e_j=\binom m{j+1}-2\binom mj+\binom m{j-1}
-\mathbf1_{j=s-1},\qquad 0\le j\le s-1,
\tag{9}
\]

with a negative lower binomial index interpreted as zero. Thus the $a$ block has source dimension $\binom n{2a+1}\binom{m+1}j$ and available target dimension $\binom n{2a+2}e_j$.

These dimensions do not prove the rank in (8). The polynomials $B_i$ can be chosen independently for different $i$, but their restrictions to different complements $U$ come from the same global polynomial. Source restrictions are linked in the same way. Formula (7) also retains cancellation between different $i$ within one output $J$. It supplies neither independent local matrices nor an assignment of a private output $J$ to each source component.

No collection of actual coefficients $B_i$ making every map (7) injective has been established. The result is an exact reduction of the one-coefficient problem, and does not assert a new generic-rank, forced-socle, or RC conclusion.
