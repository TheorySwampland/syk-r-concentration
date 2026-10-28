# Full collision kernel reduction

Date: 2026-10-28. Continuation from commit `68090d7`. Status: the structural reduction below is proved from the saved actual normal maps; the ranks of all remaining band blocks are not yet determined. Independent review is pending.

The next task is the full remaining kernel, rather than another selected rank minor. The actual second-normal kernel admits an exact reduction to a coupled operator on middle and one-step highest sources, together with an explicitly retained bare sector. Because that operator involves only the two primary weighted lowerings, it splits into graded Jordan-string pairs. This removes the exponential primitive multiplicities from the unresolved scalar problem without replacing the actual coefficients by generic matrix entries.

The full projected-power determinant and RC remain unresolved. The root [entry](../ENTRY.md) was reread in full for this continuation. No finite model instance or numerical exterior rank is used.

## Base source and first normal

Use the augmented actual family and notation of [mixed collision](mixed-collision.md), with $q\ge4$, $|C|=q$, $|D|=2q$, and centered direction operators

$$
F_C=f_v,\qquad F_D=f_w.
$$

Write $s=\lfloor q/2\rfloor$ and

$$
U_i=P_i(T_C)\otimes P_{q-i}(T_D).
$$

The complete old kernel is the direct sum of:

* one middle copy of $U_i$ for $0\le i\le s$;
* one one-step highest copy of $U_i$ for $1\le i\le\lfloor(q-1)/2\rfloor$;
* the bare space

$$
\mathcal Z_q=\bigoplus_{i=1}^{s}
P_i(T_C)\otimes P_{q+1-i}(T_D).
\tag{1}
$$

These are the inherited complete kernel types, not selected subspaces. Their total dimension is the previously recorded $\mathcal K_q$.

Let $\mathcal M_q$ be the kernel of the first normal inside the middle/highest part. All nonboundary pairs are unrestricted. At the boundary:

$$
q=2s:\qquad (\mathcal M_q)_s
=P_s(T_C)\otimes\ker(F_D:P_s(T_D)\to P_{s-1}(T_D));
\tag{2}
$$

$$
q=2s+1:\qquad (\mathcal M_q)_s
=\{(u,v): (1\otimes F_D)(\mu(q)u+\nu(q)v)=0\}.
\tag{3}
$$

The two scalars in (3) retain exactly the source normalization in [the two-copy normal](highest-mixed-second.md); $\nu(q)\ne0$. The first normal is zero on every bare source. Thus its full kernel is

$$
\mathcal M_q\oplus\mathcal Z_q.
\tag{4}
$$

All source and target splittings used below are equivariant for the fixed C/D permutation groups at the base. In particular, an inverse on an old image preserves both primitive indices.

## Complete second target support

A middle or highest source has total primitive index q. A second coefficient, including its first-source correction, changes that index by at most two. At total index q the old target is already filled. At total index $q-1$, the only old cokernel is the inherited parity-boundary pair. Consequently every remaining second-normal component from a middle/highest source is either that boundary component or a pair

$$
(r,q-2-r),\qquad 0\le r\le s.
\tag{5}
$$

Its capacities are

$$
a_r=q-2r,\qquad b_r=4+2r,\qquad a_r+b_r=q+4.
$$

Let $Q_r$ denote the complete scalar old cokernel in this pair, before tensoring its primitive factors. Its dimension is

$$
\boxed{
\dim Q_r=
\begin{cases}
4,&a_r\ge3,\\
5,&a_r=2,\\
6,&a_r=1,\\
4,&a_r=0.
\end{cases}}
\tag{6}
$$

For completeness, the four target rows have relative degrees $q+4,q+3,q+2,q+3$. Their total number of string positions is

$$
1+2\min(a_r+1,2)+\min(a_r+1,3).
$$

The old source columns exist respectively when $a_r\ge3,2,1,2$, corresponding to the highest, middle, lowest and odd source. They are independent whenever present, by the complete inherited base-kernel classification: none of its kernel types has total index $q-2$. Subtracting their counts gives (6).

In particular, the full second target is not exhausted by the interior four-dimensional fibres. The dimensions five, six and four at $a_r=2,1,0$ must be retained.

Define

$$
\mathcal C_q=
\bigoplus_{r=0}^{s}
P_r(T_C)\otimes P_{q-2-r}(T_D)\otimes Q_r.
\tag{7}
$$

The actual second normal into (7) is a banded operator

$$
\boxed{
(\Phi_q u)_r=
C_r(F_C^2\otimes1)u_{r+2}
+M_r(F_C\otimes F_D)u_{r+1}
+D_r(1\otimes F_D^2)u_r.}
\tag{8}
$$

The matrices $C_r,M_r,D_r$ are the actual source-corrected scalar blocks, with the appropriate one- or two-copy source spaces. Missing source copies and out-of-range indices mean zero. The [interior symbol](interior-mixed-symbol.md) supplies their complete formula where all copies exist; the saved parity and boundary calculations retain the smaller source counts at the edges.

Formula (8) follows from support, not a genericity assumption. Reaching total index $q-2$ in two variations requires two primitive lowerings. The possible distributions are exactly C², CD and D². Degree-preserving first-lift components and repeated-site quadratic moments cannot reach this total-index target. Their other outputs are retained in the boundary component discussed next.

At a first-normal boundary, one may define the scalar blocks using an equivariant partial inverse on the old image and then restrict to (2) or (3). Any choice on the old-cokernel complement changes the expression only by a first-normal value, which is zero on the restricted source. Thus (8) is the actual intrinsic second normal on $\mathcal M_q$.

## Exact bare-sector elimination

A bare source starts at total index $q+1$, so it cannot contribute to (7) at second order. Its only possible old-cokernel target is at total index $q-1$.

If q is odd, that boundary cokernel is already filled by the first normal. Every bare source therefore remains in the second-normal kernel after the first-normal quotient.

If $q=2s$, the one remaining boundary line is filled by the actual bare D² map

$$
P_s(T_C)\otimes P_{s+1}(T_D)
\xrightarrow{\;1\otimes F_D^2\;}
P_s(T_C)\otimes P_{s-1}(T_D),
\tag{9}
$$

with the nonzero scalar proved in [the second collision normal](collision-family.md). The map is onto on the established common direction open. Every other bare type has zero second normal. The remaining middle contribution to this boundary line can be canceled by a leading bare source, together with a first-normal and old-image correction. The explicit top repair in [the mixed third proof](mixed-third-residual.md) is one instance; surjectivity of (9) gives the same linear graph elimination on the whole boundary source.

Put

$$
\mathcal Z_q^{\rm free}=
\begin{cases}
\mathcal Z_q,&q\text{ odd},\\[2pt]
\displaystyle
\bigoplus_{i=1}^{s-1}P_i(T_C)\otimes P_{q+1-i}(T_D)
\ \oplus\ P_s(T_C)\otimes\ker(F_D^2|_{P_{s+1}(T_D)}),
&q=2s.
\end{cases}
\tag{10}
$$

Choosing a right inverse of (9) therefore gives the exact, generally noncanonical decomposition

$$
\boxed{\ker N_2\simeq\mathcal Z_q^{\rm free}\oplus\ker\Phi_q.}
\tag{11}
$$

Here $N_2$ is the complete second normal on the first-normal kernel, with its full first-normal target quotient. The bare graph changes no row in (7), because every bare second coefficient is zero there. Thus no additional middle constraint is hidden in the elimination.

In dimension form, if $R_q$ is the inherited first-normal rank and $Z_q=\dim\mathcal Z_q$, then

$$
\dim\ker N_2=\dim\ker\Phi_q+
\begin{cases}
Z_q,&q\text{ odd},\\
Z_q-R_q,&q\text{ even}.
\end{cases}
\tag{12}
$$

Consequently the exact rank supplied by the old matrix and first two normals is

$$
\boxed{
\rho_{\le2}=
d_q-\mathcal K_q+\operatorname{rank}\Phi_q+
\begin{cases}
R_q,&q\text{ odd},\\
2R_q,&q\text{ even},
\end{cases}
\qquad d_q=\binom{3q+2}{q}.}
\tag{13}
$$

The remaining unknown in this formula is the complete rank of (8), not a bare-source dimension or an omitted parity graph.

## Graded Jordan-string reduction

The primary lowering on one Boolean block is a finite graded chain

$$
P_m(T_N)\xrightarrow F P_{m-1}(T_N)\xrightarrow F\cdots\xrightarrow F P_0(T_N),
\qquad m=\lfloor N/2\rfloor.
$$

Choose a graded Jordan decomposition. Its interval $[a,b]$ has one basis vector in every degree from a through b, with F mapping each vector to the next one below and killing the degree-a vector. Define

$$
R_N(x,y)=\operatorname{rank}(F^{y-x}:P_y\to P_x),\qquad x\le y,
$$

and put an out-of-range rank equal to zero. The multiplicity of the interval $[a,b]$ is exactly

$$
\boxed{m_N(a,b)=R_N(a,b)-R_N(a-1,b)-R_N(a,b+1)+R_N(a-1,b+1).}
\tag{14}
$$

Indeed $R_N(x,y)$ counts intervals containing $[x,y]$; the two endpoint differences select those with exact endpoints. Every rank on the right is given by the inherited confined-walk formula. One common actual direction open supplies all these ranks at once.

Take a C interval $I=[a,b]$ and a D interval $J=[c,d]$. Formula (8) preserves this interval pair, because all its field operators are powers of $F_C,F_D$. Its source indices satisfy

$$
a\le i\le b,\qquad c\le q-i\le d;
$$

its target indices satisfy

$$
a\le r\le b,\qquad c\le q-2-r\le d.
$$

In the chosen bases each permitted primary contraction is one and each forbidden one is zero. Thus this interval pair contributes a scalar band matrix $\Phi_q^{I,J}$ with only linearly many rows and columns in q, with the same actual coefficients $C_r,M_r,D_r$.

The first-normal parity condition also respects each interval pair. At an even boundary, the middle column is allowed only when its D degree is the bottom of J. At an odd boundary, both source copies remain when that D degree is the bottom; otherwise the one-dimensional graph in (3) remains. No generic independent replacement of these endpoint columns is made.

Therefore

$$
\boxed{
\ker\Phi_q\simeq
\bigoplus_{I,J}\mathbb C^{m_q(I)m_{2q}(J)}\otimes\ker\Phi_q^{I,J},}
\tag{15}
$$

and

$$
\operatorname{rank}\Phi_q
=\sum_{I,J}m_q(I)m_{2q}(J)\operatorname{rank}\Phi_q^{I,J}.
\tag{16}
$$

This is a complete structural reduction of the actual coupled second kernel. It leaves a uniform family of rational band matrices to classify, rather than exponentially large coefficient-dependent primitive matrices. It is not a claim that all those band matrices already have maximal rank.

## Relation to the jointly killed submodule

The [quadratic contraction module](quadratic-collision-kernel.md) remains a proved submodule of (11). In a pair of primary Jordan strings, being jointly killed by $F_C^2,F_CF_D,F_D^2$ means that the sum of the two distances above the string bottoms is at most one. Formula (15) also retains interval pairs and copy combinations with larger distance that might solve the coupled band equations by cancellation.

The distinction is now explicit: the tensor submodule contains the height-zero and height-one bands, while coupled cancellations can survive at higher height. The next theorem proves that this difference is unavoidable. Thus the saved tensor submodule does **not** exhaust the actual second-normal kernel.

## An exponential additional coupled kernel

For every $q\ge5$, the actual middle/highest second kernel contains at least

$$
\boxed{2^{q-1}-1}
\tag{17}
$$

independent classes modulo the jointly killed tensor submodule. For every $q\ge7$, a disjoint family improves this lower bound to

$$
\boxed{
(2^{q-1}-1)+2(q-2)\bigl(3^{q-1}-\mathrm F_{2q}\bigr),}
\tag{18}
$$

where $\mathrm F_n$ is the Fibonacci sequence. These are actual source combinations canceled by the complete second normal. They do not assert a nonzero kernel of the full coefficient family after all higher normals.

### C bottom degree zero

The C lowering has a unique string with bottom degree zero and top degree $s=\lfloor q/2\rfloor$. Indeed $P_0$ is one-dimensional and $F_C^s:P_s\to P_0$ is nonzero. The latter follows directly from a product of s disjoint primitive differences: its sth weighted deletion is a nonzero multiple of the product of the corresponding weight differences. Normalize this string by

$$
F_Cc_2=c_1,\qquad F_Cc_1=c_0=1.
$$

On D, the multiplicity of the exact interval $[q-2,q]$ is

$$
\operatorname{rank}(F_D^2|_{P_q})-
\operatorname{rank}(F_D^3|_{P_q})
=2^{q-1}-1.
\tag{19}
$$

To obtain the last equality from the confined walks, the second-power kernel at the top degree has the unique height-one walk. The third-power kernel has ceiling two; each of the first $q-1$ even times independently has height zero or two, so it has dimension $2^{q-1}$.

For each such D string write

$$
F_Dd_2=d_1,\qquad F_Dd_1=d_0,\qquad F_Dd_0=0,
\quad\deg d_h=q-2+h.
$$

The source degree q has precisely the three positions

$$
c_0d_2,\qquad c_1d_1,\qquad c_2d_0.
$$

The first position has only a middle copy, while the other two have middle and highest copies. All five columns satisfy the first-normal restriction. This is automatic away from the boundary; at $q=5$ the last pair is the odd boundary and $F_Dd_0=0$, so both copies are allowed.

There is only one second target in this string pair: $c_0d_0$, at capacities $(q,4)$. The four C² and CD columns are invertible by the proved asymmetric four-column theorem. Consequently the five-column map has rank four and an exact one-dimensional kernel. Its free coefficient may be taken to be the middle $c_0d_2$ coefficient; the other four are uniquely fixed by the actual C²/CD inverse applied to its D² column.

There are no collateral target rows: $F_Cc_0=0$, $F_C^2c_1=0$, $F_D^2d_1=0$, and $F_Dd_0=0$. A nonzero graph vector is not jointly killed, because its free middle component has $F_D^2(c_0d_2)=c_0d_0\ne0$. Distinct D strings give independent kernel classes. This proves (17).

Equivalently this is an embedding of

$$
\ker(F_D^3|_{P_q})/\ker(F_D^2|_{P_q})
$$

into the actual second kernel modulo the known tensor submodule. Changing a D representative by $\ker F_D^2$ changes the graph only by jointly killed terms. No unrelated weight choice or generic matrix is used.

### C bottom degree one

For $q\ge7$, there are exactly $q-2$ C strings with bottom degree one and length at least three. Their bottom multiplicity is $\dim\ker(F_C:P_1\to P_0)=q-2$, and the inherited surjectivity $F_C^2:P_3\to P_1$ makes all of them extend through degree three.

The number of D strings with bottom degree $q-3$ and length at least three is

$$
\operatorname{rank}(F_D^2|_{P_{q-1}})
-\operatorname{rank}(F_D^3|_{P_{q-1}})
=3^{q-1}-\mathrm F_{2q}.
\tag{20}
$$

The second-power kernel has ceiling three and endpoint two, giving $\mathrm F_{2q}$. The third-power kernel has ceiling four and endpoint two. Its two-step transition matrix on heights zero, two and four is

$$
\begin{pmatrix}1&1&0\\1&2&1\\0&1&1\end{pmatrix},
$$

whose zero-to-two entry after q steps is $3^{q-1}$. These are symbolic walk recurrences valid throughout the range. The difference in (20) is positive; the even-index Fibonacci recurrence gives $\mathrm F_{2q}<3^{q-1}$ for $q\ge3$.

Every pair of these strings has total source height two. Its source positions are $i=1,2,3$, with two copies at each position; its single target has capacities $(q-2,6)$. The actual six-column symbol has rank four, leaving an exact two-dimensional coupled kernel. At the smallest endpoint $q=7$, the $i=3$ source is the odd first-normal boundary but its D field is at its string bottom, so both source copies again remain admissible.

No nonzero vector in this height-two block belongs to the joint contraction kernel. These C strings also have a different bottom degree from the first construction, so the two families are independent. Equations (19)–(20) prove (18). The [second-kernel continuation](second-normal-kernel.md) develops the remaining band transfer problem.

## Active closure obligation

There is a concrete limit to propagating only moments of the new bottom field. On the top primitive space $P_q(T_{2q})$, the primitive weighted Euler operator from [the quadratic-kernel note](quadratic-collision-kernel.md) vanishes identically:

$$
\widehat H_q=H_w+L_DF_D=0.
\tag{21}
$$

Indeed multiplication by $Z_w$ has only its lowest string component there,
$Z_wz=-L_D^2F_Dz/2$; applying ordinary lowering gives $H_wz=-L_DF_Dz$. The saved commutator formula consequently gives

$$
\boxed{M_DF_D^{k-1}z=0
\quad\text{for every }z\in\ker(F_D^k|_{P_q}),\quad1\le k\le q.}
\tag{22}
$$

In particular the bottom field $F_D^2z$ of the extra family (17) is already killed by $M_D$. Later commuting moments preserve that vanishing. Thus intrinsic moment faithfulness on the ambient primitive space does not by itself detect this coupled class in its current repair quotient. A true closure argument must identify a different surviving normal component or an intertwining that changes the quotient compatibly.

Three complementary routes continue from this reduction:

* [Complete second kernel](second-normal-kernel.md): classify the coupled interval bands, including every boundary fibre and the parity restrictions.
* [Shared-moment repair chain](shared-moment-repair-chain.md): identify primitive image filtrations and compatible repairs for every short-string length.
* [Normal recursion termination](normal-recursion-termination.md): connect indefinitely extendable actual source jets to rational kernel fields and a finite uniform termination or obstruction mechanism.

Each route must retain the source graph and every lower-normal image. In particular, any closure argument must control the exponential coupled families (17)–(18), rather than propagating only the earlier tensor submodule. The completed rank-four interior symbol, the explicit moment kernels, and determinant degree bounds are inputs; none by itself proves that the full remaining kernel disappears.
