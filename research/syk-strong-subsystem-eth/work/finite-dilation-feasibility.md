# A feasible dilation at the current moment boundary

Status: complete finite-dimensional feasibility calculation, awaiting independent review. The present norm cap and first four source moments admit a single positive dilation with persistent current-Gram anisotropy, no exact zero atom, and a large collapsing-frequency residual. Thus enforcing the full positive block-Hankel and Schur structure of those moments does not by itself yield vanishing anisotropy or the sphere rate needed for a cutoff-one all-eigenstate bound. This is a relaxation witness, not a Gaussian or Clifford Hamiltonian and not a counterexample to the iid research target.

The [entry](../ENTRY.md) was read in full. The inputs being tested are precisely the shared-dilation constraints from [current-dilation-defect.md](current-dilation-defect.md): $M=U^*AU$, $U^*U=I$, $A\succeq0$, $\|M\|\le25+o(1)$, and normalized source moments $4,64,2368$ with fourth moment at most $209920+o(1)$. No numerical optimization or repeated diagnostic is used.

## The exact block Schur constraint

For any positive operator $A$ and real isometry $U$, write

$$
B_j=U^*A^jU,\qquad B_0=I,\qquad B_1=M,
\qquad a_j=\operatorname{Tr}B_j.
$$

The Gram matrix of the three operator columns $U,AU,A^2U$ is positive:

$$
\begin{pmatrix}
I&M&B_2\\
M&B_2&B_3\\
B_2&B_3&B_4
\end{pmatrix}\succeq0.
$$

Its Schur complement at $I$ is the exact positive matrix

$$
\boxed{
\begin{pmatrix}
B_2-M^2&B_3-MB_2\\
B_3-B_2M&B_4-B_2^2
\end{pmatrix}\succeq0.
}
\tag{1}
$$

The order of the mixed products is retained. Equivalently, (1) is the Gram matrix of $(I-UU^*)AU$ and $(I-UU^*)A^2U$. In particular

$$
\boxed{
|\operatorname{Tr}(B_3-MB_2)|^2
\le(a_2-\operatorname{Tr}M^2)
(a_4-\operatorname{Tr}B_2^2).
}
\tag{2}
$$

In (2), the juxtaposition of the two parenthesized factors denotes their product. This is sharper than replacing the second factor by $a_4$, but it still retains mixed quantities that the scalar source moments do not determine.

## One positive dilation satisfying the full moment data

Use the infinite subsequence $N=26+104k$, so $N\equiv2\pmod8$ and $13$ divides $N$. Fix any sequence $\epsilon_N>0$ tending to zero; $\epsilon_N=N^{-2}$ is a concrete choice. Let the ambient real Hilbert space be the orthogonal sum of

* $9N/13$ one-dimensional blocks carrying $A=\epsilon_N$;
* $4N/13$ two-dimensional blocks carrying

$$
A_*=
\begin{pmatrix}
13&\sqrt{39}\\
\sqrt{39}&115
\end{pmatrix}.
\tag{3}
$$

Define $U:\mathbb R^N\to\mathbb R^{17N/13}$ by selecting the sole vector in each scalar block and the first coordinate in each two-dimensional block. Then $U^*U=I_N$ and

$$
M=U^*AU
=\epsilon_N I_{9N/13}\oplus13I_{4N/13}.
\tag{4}
$$

The matrix $A_*$ is positive: its determinant is $1456$ and its eigenvalues are $64\pm4\sqrt{165}$. Thus $A$ is strictly positive for every $N$, and $\|A\|$ is bounded independently of $N$.

Its relevant source moments are exact:

$$
(A_*)_{11}=13,\quad
(A_*^2)_{11}=208,\quad
(A_*^3)_{11}=7696,\quad
(A_*^4)_{11}=682240.
\tag{5}
$$

For example $A_*^2$ has first column $(208,128\sqrt{39})^{\mathsf T}$. This verifies the last value as $208^2+128^2\cdot39$, and the third as $13\cdot208+128\cdot39$.

It follows that

$$
\boxed{
\begin{aligned}
a_1/N&=4+(9/13)\epsilon_N,\\
a_2/N&=64+(9/13)\epsilon_N^2,\\
a_3/N&=2368+(9/13)\epsilon_N^3,\\
a_4/N&=209920+(9/13)\epsilon_N^4.
\end{aligned}
}
\tag{6}
$$

These satisfy the currently available asymptotic moment constraints, including their $O(N^{-1/2})$ tolerances when $\epsilon_N=N^{-2}$. Also $\|M\|=13<25$ for sufficiently large $N$.

All positive block-Hankel constraints, of every order for which the moments are formed, hold because (3)–(4) are a single actual positive dilation. They are not independently assigned scalar moment lists.

## The compression is still anisotropic

Directly from (4),

$$
\frac1N\operatorname{Tr}M^2
=52+(9/13)\epsilon_N^2,
$$

and

$$
\boxed{
\frac1N\operatorname{Tr}(M-4I)^2
=36-\frac{72}{13}\epsilon_N+\frac9{13}\epsilon_N^2
\longrightarrow36.
}
\tag{7}
$$

The positive compression defect is exactly

$$
\Delta=a_2-\operatorname{Tr}M^2=12N.
\tag{8}
$$

The Schur bound (2) is saturated. On each two-dimensional block its residual $2\times2$ Gram is

$$
\begin{pmatrix}
39&4992\\4992&638976
\end{pmatrix}
=39\begin{pmatrix}1\\128\end{pmatrix}
\begin{pmatrix}1&128\end{pmatrix}.
$$

It vanishes on each scalar block. Consequently

$$
\frac1N\operatorname{Tr}(B_3-MB_2)=1536,
\qquad
\frac1N(a_4-\operatorname{Tr}B_2^2)=196608,
$$

and $1536^2=12\cdot196608$. Thus this example is not removed by using the unweakened two-column Schur complement in place of the earlier Cauchy estimate.

## Its cutoff-one directional rate is insufficient

For a uniform real unit vector $v$, equation (4) gives

$$
v^{\mathsf T}Mv
=\epsilon_N+(13-\epsilon_N)X_N,
\qquad
X_N\sim\operatorname{Beta}(2N/13,9N/26).
$$

The beta density and Stirling's formula give the exact exponential rate

$$
\boxed{
-\frac1N\log\Pr_v[v^{\mathsf T}Mv\le1]
\longrightarrow
\frac12\mathsf D\left(\frac4{13}\middle\Vert\frac1{13}\right)
=\frac{9\log3-10\log2}{26}
<\frac{\log2}{2}.
}
\tag{9}
$$

The rate follows by integrating the density over an interval ending at $(1-\epsilon_N)/(13-\epsilon_N)$; the normalized log density has its maximum at that endpoint below the mean. The strict comparison is equivalent to $3^9<2^{23}$.

Thus no universal directional estimate based only on the tested single-state dilation constraints can improve this rate past the selected-spectrum entropy. A union over $2^{N/2-1}$ unconstrained state Grams would not establish breaking strength above one from those inputs. This does not prove that the actual iid eigenstate family behaves like that unconstrained family; its common Clifford Hamiltonian is additional information absent from the construction.

## Exact zero rank does not remove the example

The operator $A$ is strictly positive, so

$$
Z:=U^*\mathbf1_{\{0\}}(A)U=0.
$$

It therefore satisfies, in particular, the actual Majorana transfer restriction that the real exact-zero compression has rank at most two. For $s>0$, however, define the positive residual

$$
R_s=U^*\frac{s}{A+s}U.
$$

If $\epsilon_N\ll s_N\ll1$, then $R_{s_N}$ has $9N/13$ eigenvalues tending to one; its remaining eigenvalues tend to zero. The large residual comes from nonzero frequencies collapsing to zero, not from an exact partner atom.

If symmetric energy-transfer frequencies are desired, replace the ambient operator by $\Omega=\operatorname{diag}(2\sqrt A,-2\sqrt A)$ and the isometry by $\widetilde Uv=(Uv,Uv)/\sqrt2$. Then $\Omega^2/4$ yields exactly the same positive dilation and every odd source moment of $\Omega$ vanishes. Its source spectral measures have uniformly bounded support and hence uniformly bounded exponential moments. These statements still do not supply a Clifford realization or the full iid Jacobian structure.

There is an exact bridge identifying what finite-resolution information is missing in the actual model. For any positive dilation,

$$
R_s\succeq s(M+sI)^{-1}
\tag{10}
$$

by the inverse-compression inequality, equivalently the Schur complement of $A+sI$. If $Z$ has rank at most two and $M$ has $k$ eigenvalues at most $t$, then intersecting that low-eigenvalue space with $\ker Z$ leaves dimension at least $k-2$. On it $R_s-Z$ has quadratic form at least $s/(t+s)$. Thus

$$
\boxed{
\#\{\lambda(M)\le t\}
\le2+\#\left\{\lambda(R_s-Z)\ge\frac{s}{t+s}\right\}.
}
\tag{11}
$$

The example exhibits precisely the high-rank nonzero residual on the right. The rank of the exact partner atom alone controls neither side at shrinking resolution.

## Scope for further work

The construction satisfies the tested scalar current values, their common positive dilation, the norm cap, all moment-Hankel positivity, and a zero-rank exact atom. It does not satisfy or model the Gaussian coefficient law, the Clifford relations among all probe operators, or the requirement that the whole eigenstate family arise from one quartic Hamiltonian. It is therefore not a SYK counterexample.

Its implication is narrower and useful: further constant optimization of these finite dilation data cannot yield vanishing Gram anisotropy, and those data do not furnish the cutoff-one sphere rate. A successful next estimate must retain additional actual structure, such as the full-index mixed current blocks, a quantitative bound on the punctured finite-resolution residual in (11), or a restriction on the adaptive family of exact eigenstate compressions. These are distinct from imposing another positive Schur complement on the same scalar inputs.
