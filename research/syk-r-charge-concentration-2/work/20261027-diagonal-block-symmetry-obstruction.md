# Block symmetry obstruction for critical diagonal coefficients

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform obstruction to critical paired injection for diagonal coefficients invariant under a bounded number of coordinate blocks. It also gives an exact reduction of every representation sector to a polynomial ring with one variable per block. The proof is complete below and awaits independent review. It does not obstruct unrestricted generic diagonal coefficients.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank computation is used. This continues the [critical paired kernel bound](20261027-diagonal-paired-stabilization.md#critical-kernel-bound).

## Statement

Fix $s\ge1$ and put

$$
n=3s+3,\qquad
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad
L=\sum_i z_i.
\tag{1}
$$

Partition the pair indices into $h$ nonempty blocks $I_1,\ldots,I_h$ with sizes $m_i$, and let

$$
G=\prod_{i=1}^h S_{I_i},\qquad
x_i=\sum_{j\in I_i}z_j,
\qquad \sum_i m_i=3s+3.
\tag{2}
$$

Suppose the diagonal coefficient $\alpha\in(T_n)_{s+1}$ is $G$-invariant. Define

$$
B=\mathbb C[x_1,\ldots,x_h]/(x_i^{m_i+1}),
\qquad H_d=\dim B_d.
\tag{3}
$$

Then the actual critical paired map satisfies

$$
\boxed{
\dim\ker\left[
\alpha:(T_n)_s/\mathbb CL^s
\longrightarrow (T_n)_{2s+1}/L^s(T_n)_{s+1}
\right]
\ge\max\{0,H_s-1-H_{s+2}+H_{s+1}\}.
}
\tag{4}
$$

For $h\ge2$, every such coefficient fails injection whenever

$$
\boxed{h(s+h)<(s+1)(s+2).}
\tag{5}
$$

Equivalently, the obstruction applies when

$$
2\le h<\frac{\sqrt{5s^2+12s+8}-s}{2}.
\tag{6}
$$

The case $h=1$ also fails: then $\alpha$ is a scalar multiple of $L^{s+1}$, so the entire reduced paired map is zero. Thus every construction with a fixed number of permutation blocks fails for all sufficiently large $s$. More generally, (6) excludes every asymptotic block fraction $h/s<(\sqrt5-1)/2$.

There is a stronger statement for the natural three equal blocks. If $h=3$ and $m_1=m_2=m_3=s+1$, then every polynomial

$$
\alpha=f(x_1,x_2,x_3),\qquad \deg f=s+1,
$$

has the uniform defect

$$
\boxed{\dim\ker C_\alpha\ge\frac{s(s+1)}2.}
\tag{7}
$$

This holds for every $s\ge1$, not only the range covered by (5).

## Invariant sector

Within one block, the invariant squarefree forms in degree $d$ are the scalar multiples of $x_i^d$, for $0\le d\le m_i$. Hence multiplication identifies the invariant algebra exactly with (3):

$$
(T_n)^G\cong B,
\qquad L=x_1+\cdots+x_h.
\tag{8}
$$

The use of powers rather than elementary symmetric functions introduces only the nonzero factors $d!$ in characteristic zero.

The algebra $B$ has socle degree $N=\sum_i m_i=3s+3$ and symmetric Hilbert function $H_d=H_{N-d}$. Multiplication by $L$ is a Lefschetz operator: each one-variable factor is an irreducible $\mathfrak{sl}_2$ string, and their tensor product decomposes into such strings for the sum of the raising operators. In particular,

$$
L^s:B_{s+1}\longrightarrow B_{2s+1}
\quad\text{is injective},
\tag{9}
$$

since the sum of its source and target degrees is $3s+2=N-1$.

Taking invariants is exact for the finite group $G$ in characteristic zero. The invariant source of the paired map therefore has dimension $H_s-1$, while its invariant target has dimension

$$
H_{2s+1}-H_{s+1}=H_{s+2}-H_{s+1}.
\tag{10}
$$

Multiplication by the invariant coefficient preserves these subspaces. Their dimension difference proves (4). No genericity of $f$ can overcome this invariant-sector deficit.

## Block-count bound

For any monomial quotient of a polynomial ring in $h$ variables, its Hilbert function satisfies

$$
(d+1)H_{d+1}\le(d+h)H_d.
\tag{11}
$$

To see this directly, give an edge from a standard degree-$d$ monomial $v$ to the standard monomial $x_i v$ weight $\deg_{x_i}(v)+1$. The sum of incoming weights at a degree-$(d+1)$ monomial is $d+1$. The sum of outgoing weights at $v$, including products that might lie in the ideal, is $d+h$. Summing the actual edges gives (11).

Applying (11) twice yields

$$
H_{s+2}-H_{s+1}
\le\frac{h-1}{s+2}H_{s+1}
\le\eta H_s,
\qquad
\eta=\frac{(h-1)(s+h)}{(s+1)(s+2)}.
\tag{12}
$$

The Lefschetz property of $B$ implies $H_s\ge H_1=h$, since $s$ is below its middle degree and every block is nonempty. Under (5), one has $\eta<(h-1)/h$. Thus

$$
H_s-1-H_{s+2}+H_{s+1}
\ge H_s(1-\eta)-1
\ge h(1-\eta)-1>0.
\tag{13}
$$

This proves (5) and (6) uniformly over all block sizes. The separate $h=1$ argument in the statement avoids treating the scalar invariant source as a nonzero obstruction.

For three equal blocks, direct coefficient extraction from

$$
\operatorname{Hilb}(B;t)=\frac{(1-t^{s+2})^3}{(1-t)^3}
$$

gives, uniformly in $s$,

$$
H_s=\binom{s+2}{2},\qquad
H_{s+1}=\binom{s+3}{2},\qquad
H_{s+2}=\binom{s+4}{2}-3.
\tag{14}
$$

Equation (10) is then $H_{s+2}-H_{s+1}=s$. The difference in (4) is $s(s+1)/2$, proving (7).

## Full sector reduction

The same symmetry gives an exact description beyond the invariant sector. Let $\mathcal P_{i,j_i}$ be the Boolean primitive representation of degree $j_i$ in block $I_i$, with

$$
0\le j_i\le\lfloor m_i/2\rfloor,
\qquad
t=\sum_i j_i,
\qquad d=s-t\ge0.
$$

The corresponding multiplicity space is the polynomial complete intersection

$$
B_{\mathbf j}
=\mathbb C[x_1,\ldots,x_h]/(x_i^{m_i-2j_i+1}).
\tag{15}
$$

Indeed, Boolean Lefschetz decomposition writes the whole block algebra as the direct sum of $\mathcal P_{i,j_i}$ tensored with the string $1,x_i,\ldots,x_i^{m_i-2j_i}$. Since $\alpha=f(x_1,\ldots,x_h)$ and $D=L^s$, their multiplication acts only on these strings.

Consequently the actual map on this representation sector is the identity on $\bigotimes_i\mathcal P_{i,j_i}$ tensored with

$$
\boxed{
f:(B_{\mathbf j})_d/
\bigl(\mathbf1_{t=0}\,\mathbb CL^s\bigr)
\longrightarrow
(B_{\mathbf j})_{d+s+1}/L^s(B_{\mathbf j})_{d+1}.
}
\tag{16}
$$

There is no scalar source quotient when $t>0$. The socle degree of $B_{\mathbf j}$ is $3s+3-2t=s+2d+3$, so the target dimension in (16) is exactly

$$
\dim(B_{\mathbf j})_{d+2}-\dim(B_{\mathbf j})_{d+1}.
\tag{17}
$$

The same Lefschetz injection argument as in (9) proves (17). Each sector therefore gives an additional dimension-forced kernel, with multiplicity $\prod_i\dim\mathcal P_{i,j_i}$. All occurrences of $f$ in (16) are restrictions of the same actual coefficient. The invariant obstruction (4) is its $\mathbf j=0$ sector, so it needs no generic-position assumption between those restrictions.

## Scope

The unrestricted critical diagonal coefficient space has no prescribed block-permutation symmetry. The [generic critical cap](20261027-diagonal-paired-stabilization.md#critical-kernel-bound) is therefore consistent with these exceptional-family lower bounds.

The result rules out reducing a critical injection witness to a fixed number of symmetric coordinate sums, including an arbitrary degree-$(s+1)$ polynomial in three equal-block sums. It does not rule out sums of powers of independent diagonal linear forms with distinct weights, or an unrestricted diagonal coefficient. Exact generic paired injection, the full polynomial kernel of the fixed-column pencil, and RC remain unresolved.
