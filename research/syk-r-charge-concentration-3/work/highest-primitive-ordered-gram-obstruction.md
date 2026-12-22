# An ordered Gram obstruction after highest-primitive reduction

Date: 2026-10-28. Status: a uniform obstruction to the standard ordered Gram criterion is proved below. It persists after restricting the critical source to its highest primitive summand and is stronger than the earlier scalar obstruction. It does not produce an actual pencil kernel or rule out a more refined rank-stratum argument.

The unit [entry](../ENTRY.md) was reread in full. The accepted highest-primitive injection is used, without rechecking it. Its inherited source is [pencil-top-primitive.md, Section 6](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/pencil-top-primitive.md); the present unit's [global-section-top-primitive.md](global-section-top-primitive.md) records the same remaining independent highest-primitive pair. No finite physical parameter enumeration or numerical rank certificate is used.

## The actual three-row tensor

Put

$$
p=2s\ge4,\qquad N=6s+2,\qquad D=L_W^s,
\qquad T=(\Lambda W/(D))_{4s}.
$$

The full degree-one line map before division by the base is

$$
\begin{aligned}
\mathscr M_{\gamma,a,b}:
P^2\oplus Z^3&\longrightarrow T^3,\\
(u_0,u_1;z_0,z_1,z_2)&\longmapsto
\bigl(F_a u_0+C_\gamma z_0,
F_a u_1+F_bu_0+C_\gamma z_1,
F_bu_1+C_\gamma z_2\bigr).
\end{aligned}
\tag{1}
$$

The same base coefficient $\gamma$ occurs in all three rows. The two first-layer coefficients $a,b$ are independent actual layers. All four exterior slots in $P$ and $Z$ remain present in (1).

The accepted pointwise injection on the lower critical and noncritical source implies that a nonzero line kernel has independent projections into

$$
X=P_L^{2s}W.
$$

For the obstruction below, even discard the lower critical source and retain only the highest critical pair $X^2$. This makes the critical coefficient/source dimension ratio smaller than the ratio in the old scalar obstruction. The shared first base channel still prevents the standard ordered criterion from becoming strict.

## Two actual channels

Use the dimensions

$$
K=\binom{6s+2}{2s},\qquad k=K-1,\qquad
u=\binom{6s+2}{2s-1},\qquad
v=\binom{6s+2}{2s-2},
$$

$$
d=\dim X=K-v,\qquad
b_T=\dim T=\frac{3s}{s+1}K,
$$

$$
a_0=\binom{6s+2}{2s+1}-(6s+2).
\tag{2}
$$

Consider the following two channels of the actual tensor (1).

* The highest critical source pair has dimension $2d$ and uses only the two critical coefficient slots, of total effective dimension $2k$.
* The first odd base-source triple has dimension $3u$ and uses the single shared base coefficient $\gamma_a\in\Lambda^{2s+1}W/(DW)$, of dimension $a_0$.

Their coefficient slots are independent actual coordinates. In the usual ordered decomposition by actual channels, the entire highest critical pair is kept together, as is the entire first base triple sharing $\gamma_a$. The result below allows arbitrary order, mergers of these channels with other channels, and arbitrary admissible Hermitian metrics. It does not assert an obstruction to every possible finer algebraic stratification or every hypothetical decomposition using additional structure.

## Metric-independent lower bounds

For a bilinear channel with source Gram equal to the identity, a source subspace of dimension $d_B$ supported on only $d_A$ effective coefficient directions forces

$$
\|G_{\mathrm{coefficient}}\|_{\mathrm{op}}\ge\frac{d_B}{d_A}.
\tag{3}
$$

Indeed, the tensor norm on that source subspace is $d_B$, while the supported coefficient projection has dimension $d_A$ and trace at most $d_A\|G_{\mathrm{coefficient}}\|_{\mathrm{op}}$. This is the dimension-channel argument from the inherited [scalar obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/line-pencil-gram-obstruction.md); no assumption of invariant metrics is needed.

Thus a block containing the highest critical channel has

$$
\boxed{\alpha_{\mathrm{crit}}\ge\frac d k>\frac34.}
\tag{4}
$$

The strict inequality follows from

$$
\frac vK=\frac{2s(2s-1)}{(4s+3)(4s+4)}<\frac14.
$$

A block containing the shared first base channel has

$$
\boxed{\alpha_{\mathrm{base}}\ge\frac{3u}{a_0}
>\frac{3s}{4s+3}.}
\tag{5}
$$

For the last inequality, drop the positive quotient subtraction in $a_0$ and use

$$
\frac{3\binom{6s+2}{2s-1}}
{\binom{6s+2}{2s+1}}
=\frac{3s}{4s+3}.
$$

After both channels have appeared in an ordered decomposition, the cumulative target Gram has trace at least $2d+3u$ on the actual target $T^3$. Its operator norm, or any scalar bound for it used by the ordered criterion, is therefore at least

$$
\boxed{
\beta_*:=\frac{2d+3u}{3b_T}
=\frac{4s^2+7s+2}{3s(4s+3)}
>\frac13.
}
\tag{6}
$$

This also applies to the sharper version of the ordered estimate which bounds the cumulative target Gram directly, rather than adding the norms of its separate positive summands. The trace of the cumulative operator is unchanged. Any additional source channels present before this point only increase its trace.

## Every order fails the strict threshold

The standard ordered rank-stratum criterion requires, for every block, a bound of the form

$$
\alpha_i+\beta_{\le i}<1,
\tag{7}
$$

where $\beta_{\le i}$ bounds the cumulative target Gram through that block. Consider whichever of the two channels above appears last.

If the critical channel appears last, (4) and (6) give

$$
\alpha_i+\beta_{\le i}>
\frac34+\frac13=\frac{13}{12}.
\tag{8}
$$

If the base channel appears last, (5)--(6) give the exact lower bound

$$
\begin{aligned}
\alpha_i+\beta_{\le i}
&>\frac{3s}{4s+3}
+\frac{4s^2+7s+2}{3s(4s+3)}\\
&=1+\frac{s^2-2s+2}{3s(4s+3)}
\ge1+\frac1{33}.
\end{aligned}
\tag{9}
$$

The final inequality is uniform, since

$$
33(s^2-2s+2)-3s(4s+3)
=3(s-2)(7s-11)\ge0
\quad(s\ge2).
$$

If the two channels are merged into one block, its coefficient bound is at least the critical bound in (4), and its target trace includes both. Equation (8) applies again.

**Theorem.** For every $s\ge2$, every ordering or merger of the two stated actual channels forces the standard ordered Gram threshold to satisfy

$$
\boxed{\Theta>\frac{34}{33}>1.}
\tag{10}
$$

The bound is unaffected by metric optimization within this ordered-channel method. Retaining the omitted lower critical and other actual source channels cannot remove the obstruction.

## Scope of the failure

The older scalar obstruction used the full critical source/coefficient ratio equal to one. Restricting the critical source to $X$ lowers that ratio; it does not repair the ordered test because the first odd base coefficient is still shared by all three target rows. The factor three in (5) is essential. Replacing that single actual coefficient by three independent copies would change the model and erase precisely this obstruction.

Independence of the two highest-primitive source values is an open condition. It does not reduce the ambient source dimension or the coefficient support used in (3)--(6), so merely excluding dependent pairs does not change these norm bounds. A refined argument could still exploit the geometry of the actual evaluation-rank strata inside that open, their product relations, or their overlap with the shared base images. Such information is not encoded by the scalar ordered thresholds.

No generic kernel is constructed. The actual three-row injectivity problem remains open, with the independent highest-primitive source pair retained. The theorem identifies a specific proposed extension of the successful two-row ordered argument that cannot settle it.
