# A complete jet model for the normalization defect complex

Date: 2026-10-28. Status: the higher-jet realization, exact multiplication rule, and resulting finite Koszul complex below are proved. They retain the actual normalization image in every degree relevant to the connecting map. Faithfulness on the full descended all-multiplier source is not proved.

The [derived conductor map](rectangle-derived-conductor.md) identifies the correct Tor target and the ordinary-homology and normalization-defect obstructions. The [image conductor theorem](rectangle-image-conductor.md) describes its top defect piece by a complete first-jet condition. This note extends that description to the whole defect module and its actual multiplication maps. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was used.

## The actual normalization module

Put

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j,
\qquad n\ge2.
$$

Let $I=\ker\alpha$, let $B=S/I$, and let

$$
M=R^{(2)}=\bigoplus_{j\ge0}R_{2j},\qquad
D=M/B.
$$

The grading on these $S$-modules gives each $B_r$ degree one. The established square-power theorem says

$$
\alpha_n:S_n\xrightarrow{\sim}R_{2n},\qquad
I_j=0\ (j\le n),\qquad D_j=0\ (j\ge n).
\tag{1}
$$

In particular

$$
D_j=R_{2j}/\alpha_j(S_j),\qquad 0\le j<n.
$$

The subspace $\alpha_j(S_j)$ is the span of actual products of $j$ square coefficients. It is not replaced by the full homogeneous coefficient space.

## Every defect piece is an exact boundary jet

For $1\le k\le n$, define

$$
\mathcal J_k=
\left\{[H]\in(S/(B_0^k))_n:
a_0^{2k}\text{ divides }\alpha_n(H)\right\}.
\tag{2}
$$

The condition is well defined: changing $H$ by $B_0^kK$ changes its substitution by $a_0^{2k}\alpha(K)$. Set $\mathcal J_0=0$, with $\rho_0:D_n\to\mathcal J_0$ the zero-space isomorphism.

**Theorem.** There are canonical vector-space isomorphisms

$$
\boxed{
\rho_k:D_{n-k}\xrightarrow{\sim}\mathcal J_k,
\qquad
[f]\longmapsto\left[\alpha_n^{-1}(b_0^k f)\right].}
\tag{3}
$$

In particular $\mathcal J_n=0$, since $D_0=0$.

**Proof.** The product $b_0^kf$ has ordinary coefficient degree $2n$, so the inverse in (3) is the actual isomorphism in (1). Replacing $f$ by $f+\alpha_{n-k}(K)$ changes its inverse by $B_0^kK$, proving well-definedness.

If the class on the right is zero, write $\alpha_n^{-1}(b_0^kf)=B_0^kK$. Substitution and cancellation of $a_0^{2k}$ in the domain $R$ give $f=\alpha_{n-k}(K)$, proving injectivity. Conversely, for an admissible representative $H$ in (2), the polynomial

$$
f=\frac{\alpha_n(H)}{a_0^{2k}}
$$

has degree $2n-2k$ and gives back the prescribed class. This proves surjectivity. $\square$

Thus the top piece $D_{n-1}$ is the first-jet space $\mathcal J_1$ of the image conductor theorem. The subsequent pieces require all jets through order $2k-1$, rather than independent copies of that first condition.

## Explicit coupled jet equation

Keep $a_1,\ldots,a_n$ fixed and define

$$
\widehat b_r=\sum_{\substack{i+j=r\\i,j\ge1}}a_i a_j,
\qquad
\mathscr D_a=\sum_{r=1}^{n}a_r\partial_{B_r}.
$$

Then

$$
b_0=a_0^2,\qquad
b_r=\widehat b_r+2a_0a_r\ (1\le r\le n),\qquad
b_r=\widehat b_r\ (r>n).
$$

Taylor expansion gives the literal coefficient formula

$$
\boxed{
[a_0^\ell]\alpha_n(H)
=\left.
\sum_{2u+v=\ell}\frac{2^v}{u!v!}
\partial_{B_0}^u\mathscr D_a^{,v}H
\right|_{B_0=0,\ B_r=\widehat b_r\;(r\ge1)}.}
\tag{4}
$$

The coefficients $a_r$ in $\mathscr D_a$ are held fixed during differentiation in $B$. Since $\widehat b_1=0$, the specialization in (4) lies on the smaller square locus with first coordinate $B_1=0$. Equation (2) is exactly the simultaneous vanishing of (4) for

$$
0\le\ell<2k.
\tag{5}
$$

Mixed terms with $2u+v=\ell$ are part of the condition. In particular, the higher-jet model does not replace square-coordinate differentiation by tangent differentiation or omit the $B_0=a_0^2$ contribution.

## Multiplication is division modulo the first equation space

The spaces $\mathcal J_k$ inherit the full $S$-module structure of $D$, with $\mathcal J_k$ assigned degree $n-k$. It has the following exact description using only the first equation space $I_{n+1}$.

Let $[H]\in\mathcal J_k$ and $0\le r\le2n$. There is a unique polynomial $H_r'\in S_n$ such that

$$
\boxed{B_rH-B_0H_r'\in I_{n+1}.}
\tag{6}
$$

Indeed, write $\alpha_n(H)=b_0^kf$ and take

$$
H_r'=\alpha_n^{-1}(b_0^{k-1}b_rf).
$$

This proves existence. If two choices satisfy (6), substitution gives $b_0\alpha_n(H_r'-H_r'')=0$. The domain property of $R$ and injectivity of $\alpha_n$ imply equality.

Define

$$
\boxed{
\mathsf m_r^{(k)}:\mathcal J_k\longrightarrow\mathcal J_{k-1},
\qquad [H]\longmapsto[H_r']\pmod{B_0^{k-1}}.}
\tag{7}
$$

This is independent of the representative: adding $B_0^kK$ to $H$ adds $B_0^{k-1}B_rK$ to $H_r'$. Its output satisfies the lower jet condition because $\alpha_n(H_r')$ is divisible by $b_0^{k-1}$. For $k=1$ the target is zero, as required by $D_n=0$.

Equations (3) and (6) give

$$
\boxed{\rho_{k-1}(B_r[f])=\mathsf m_r^{(k)}\rho_k([f]).}
\tag{8}
$$

Thus (7) is actual multiplication, not a choice of unrelated higher-jet extensions. These maps commute in the appropriate adjacent degrees. For $r=0$, equation (6) has $H_0'=H$, so multiplication by $B_0$ is simply the reduction from modulus $B_0^k$ to $B_0^{k-1}$.

The correction in (6) belongs to the specified minimal equation space of the square locus. Ordinary polynomial division by $B_0$ would be incorrect when $B_rH$ is not divisible by $B_0$ before that correction.

## The entire connecting Koszul complex

Let $E_0$ have basis $e_0,\ldots,e_n$ of $S$-degree one, and let $L=(B_0,\ldots,B_n)\subset S$. In total $S$-degree $n+1$, the Koszul complex for $D$ has terms

$$
\bigl(K_q(B_0,\ldots,B_n;D)\bigr)_{n+1}
=D_{n+1-q}\otimes\Lambda^qE_0.
$$

The terms for $q=0,1,n+1$ are zero. Under (3), every remaining term is exactly

$$
\boxed{\mathcal J_{q-1}\otimes\Lambda^qE_0,
\qquad 2\le q\le n.}
\tag{9}
$$

The differential is

$$
\boxed{
\partial\left([H]\otimes e_{i_1}\wedge\cdots\wedge e_{i_q}\right)
=\sum_{a=1}^{q}(-1)^{a-1}
\mathsf m_{i_a}^{(q-1)}([H])\otimes
e_{i_1}\wedge\cdots\widehat e_{i_a}\cdots\wedge e_{i_q}.}
\tag{10}
$$

All coefficient actions in (10) are determined by the exact jet equations (4)–(5) and the correlated minimal-equation division (6). In particular,

$$
\boxed{
\operatorname{Tor}_2^S(S/L,D)_{n+1}
\cong
\frac{\mathcal J_1\otimes\Lambda^2E_0}
{\partial(\mathcal J_2\otimes\Lambda^3E_0)}.}
\tag{11}
$$

When $n=2$, $\mathcal J_2=0$, as already implied by $D_0=0$; no separate finite-rank calculation is used.

For an ordinary primitive $p_h$ of $hz_Q$, each coefficient has ordinary degree $2n-2$. Applying $\rho_1$ to its coefficient classes places the complete primitive defect in the numerator of (11). Changes by higher Koszul boundaries are represented by (10). Changes by ordinary Koszul two-cycles still contribute the image of $\operatorname{Tor}_2^S(S/L,M)_{n+1}$ in the normalization long exact sequence, exactly as retained in the derived conductor note. That image is not dropped here.

## Remaining faithful pairing

This gives a finite exact model for the whole normalization-defect complex needed by the actual connecting map. It uses the complete binary-square image, all relevant boundary jets, and the first equation space with its actual correction terms. It does not use the Cauchy quotient that loses the critical source.

To finish conductor exclusion, one must show that every nonzero descended source has a multiplier whose ordinary class or its corrected primitive class survives the derived connecting map. The jet model does not establish that nondegeneracy. It also does not replace all multipliers by one boundary residue, or identify degree equality with membership in $\alpha_{n-1}(S_{n-1})$.

The full descended conductor, rectangle injection, and RC remain unresolved.
