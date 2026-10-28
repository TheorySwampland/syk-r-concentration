# Residue contraction and an actual feedback denominator

Date: 2026-10-28. Status: complete general derivation, with independent review pending. The result extends the [odd Veronese deformation](veronese-deformation.md) to every residue module, makes its anchor contraction explicit with actual coefficient labels, and proves that the full perturbation operator is generically nonnilpotent. It does not decide RC.

## Module filtration for every residue

Keep the odd integer $q\ge3$, the ordered sites $[N]$, and the weights $w(I)$ and $g(S)$ of the preceding note. For $0\le a<q$, write

$$
M^{(a)}=\bigoplus_{k\ge0}\Lambda^{a+kq}V.
$$

For a subset $S$ of size $a+kq$, let $R(S)$ be its first $a$ elements. Set

$$
L_N=1+Nq(N-1)^2,\qquad
g_a(S)=L_N\sum_{i\in R(S)}i+g(S\setminus R(S)).
\tag{1}
$$

For $a=0$, this is the old $g(S)$. For arbitrary $a$, it is the minimum of

$$
L_N\sum_{i\in R}i+\sum_{\nu=1}^k w(I_\nu)
\tag{2}
$$

over partitions $S=R\sqcup I_1\sqcup\cdots\sqcup I_k$, with $|R|=a$ and $|I_\nu|=q$. Indeed, a nonminimal residual set increases its sum by at least one, while the entire block-weight sum lies between zero and

$$
\frac{N(q-1)(N-1)^2}{2}<L_N.
$$

Once $R$ is fixed, the previous uncrossing argument makes the consecutive $q$-blocks uniquely minimal.

Consequently

$$
g_a(S\sqcup T)\le g_a(S)+g(T)
\qquad(S\cap T=\varnothing,\ |T|\equiv0\pmod q).
$$

Define a free module over the old flat algebra by

$$
x_Tm_S=
\epsilon(T,S)t^{g(T)+g_a(S)-g_a(S\sqcup T)}m_{S\sqcup T}
\tag{3}
$$

for disjoint supports, and zero otherwise. The exponent is nonnegative, and the cocycle identity proves the module law. At $t\ne0$,

$$
m_S\longmapsto t^{g_a(S)}e_S
$$

identifies (3) with the actual residue module. The differential from $\ell=\sum c_Ix_I$ therefore corresponds to the same actual coefficient

$$
C_t=\sum_{|I|=q}c_It^{w(I)}e_I
$$

in every residue. No independent coefficient family has been introduced.

At $t=0$, a product survives only if the residual set $R$ stays fixed and all additional $q$-blocks remain separated. Thus

$$
\boxed{
M_0^{(a)}=
\bigoplus_{\substack{R\subset[N]\\|R|=a}}
e_R\,A_{0,[\,\max R+1,N\,]}.}
\tag{4}
$$

For $a=0$, use the empty residual set with $\max R=0$. The differential on a summand is $(-1)^a$ times the tail differential; this sign does not change its cohomology.

Let $B_{N,q}(z)$ be the residue-zero special-fiber cohomology polynomial from the preceding note. If $a\ge1$, (4) yields

$$
B^{(a)}_{N,q}(z)
=\sum_{m=a}^{N}\binom{m-1}{a-1}B_{N-m,q}(z).
$$

Hence, including $a=0$,

$$
\boxed{
\sum_{N\ge0}B^{(a)}_{N,q}(z)x^N
=
\frac{x^a}{(1-x)^a}
\frac{(1-x^q)/(1-x)}
{1-zx^q((1-x^q)/(1-x)^q-1)}.}
\tag{5}
$$

This gives the complete first page for every RC residue, with normalized cohomological degree $k$ corresponding to physical degree $a+kq$. For example, its exact degree-zero defect for $a\ge1$ is

$$
\dim H^0(M_0^{(a)},\ell)
=\binom Na-\binom{N-q}{a},
\tag{6}
$$

with the usual zero convention when the upper argument is smaller than $a$. This special-fiber defect can disappear under deformation.

## Critical word and coefficient contraction

A critical basis word consists of a residual $R$ followed by separated $q$-subsets $I_1,\ldots,I_k$. Put $r_0=\max R$ and $r_j=\max I_j$. The conditions are

$$
r_{j-1}<\min I_j\le r_{j-1}+q<r_j,
\qquad N-r_k<q.
\tag{7}
$$

The empty word is allowed exactly when the tail after $R$ has fewer than $q$ sites. Each word is a literal maximal face in its tail complex, so its inclusion in the special-fiber complex is a monomial cycle.

Here is a coefficient-level contraction for one anchor step. On any tail, let $v$ be its first $q$ sites. Let $R_v$ be the compatible vertices after $v$, and let $u$ run over the other vertices with minimum in the first $q$ sites. Write $\pi_u$ for restriction of the tail face algebra to the vertices compatible with $u$. The local vector-space decomposition is

$$
B_{R_v}\oplus x_vB_{R_v}\oplus\bigoplus_u x_uB_{R_u}.
$$

For nonzero anchor coefficient $c_v$, the first-step projection $p_0$ and homotopy $h_0$ are

$$
\begin{array}{lll}
p_0(a)=0,&
p_0(x_vb)=-\displaystyle\sum_u\frac{c_u}{c_v}x_u\pi_u(b),&
p_0(x_uc)=x_uc,\\[5pt]
h_0(a)=0,&h_0(x_vb)=b/c_v,&h_0(x_uc)=0.
\end{array}
\tag{8}
$$

The inclusion of the retained summands is literal. Directly,

$$
d_0h_0+h_0d_0=1-j_0p_0,\qquad
h_0^2=p_0h_0=h_0j_0=0.
$$

For a prefix of odd parity, the corresponding homotopy has an extra minus sign. Recursing through the retained summands gives the full contraction. In particular, without a residual prefix,

$$
\begin{aligned}
h(x_ua)&=-x_u h_{\mathrm{tail}}(a)\qquad(u\ne v),\\
h(x_vb)&=\frac{b}{c_v}
+\sum_u\frac{c_u}{c_v}x_u h_{\mathrm{tail}}\bigl(\pi_u(b)\bigr).
\end{aligned}
\tag{9}
$$

Only coefficients of consecutive $q$-site anchors occur in denominators. Every other coefficient in (8)--(9) is an actual coefficient $c_u$ of the original $q$-form.

## Path-label conservation

Give $c_I$ physical multidegree $\mathbf1_I$ and weight $w(I)$. A coefficient in a projection or contraction term taking basis support $S$ to $T$ is a Laurent monomial with

$$
\deg_{\mathrm{coeff}}=0\ \text{or}\ -1,\qquad
\deg_{\mathrm{phys}}=\mathbf1_T-\mathbf1_S,\qquad
\mathrm{wt}=g_a(T)-g_a(S),
\tag{10}
$$

respectively for projection or contraction. This follows for the local terms in (8), and is preserved by composition.

A perturbation edge from $S$ to $U=S\sqcup I$ has label

$$
c_I t^{w(I)+g_a(S)-g_a(U)}.
$$

Therefore every term of the transferred differential from critical support $S$ to critical support $T$ has a Laurent coefficient monomial $c^\nu$ satisfying

$$
\boxed{
\sum_I\nu_I=1,\qquad
\sum_I\nu_I\mathbf1_I=\mathbf1_T-\mathbf1_S,\qquad
\deg_t=\sum_I\nu_Iw(I)+g_a(S)-g_a(T).}
\tag{11}
$$

Different paths with the same Laurent coefficient monomial necessarily have the same $t$-power. The filtration cannot separate those paths, and their exterior signs must be summed. Thus a path-count argument cannot replace the shared labels by independent edge parameters.

## A uniform actual two-anchor pivot

The perturbation series is not generally a finite sum. The following construction proves this for the full canonical homotopy, uniformly in $q$.

Assume $N\ge3q-1$, and set

$$
A=[1,q],\quad L=[q+1,2q-1],\quad
B=[2q,3q-1],\quad b=3q-1,
$$

$$
S=L\cup\{b\},\qquad T=\{1\}\cup L,
$$

$$
J_1=\{1\}\cup(B\setminus\{b\}),\qquad
J_2=(A\setminus\{1\})\cup\{b\}.
\tag{12}
$$

All four $A,B,J_1,J_2$ are $q$-subsets; $A,B$ are anchors and $J_1,J_2$ are not. Define

$$
\rho_q=2(3q-2)(q-1)^2.
\tag{13}
$$

The actual differential submatrix with columns $x_S,x_T$ and rows $x_{T\sqcup B},x_{A\sqcup S}$ is exactly

$$
\boxed{
\begin{pmatrix}
c_{J_1}t^{\rho_q}&-c_B\\
c_A&-c_{J_2}t^{\rho_q}
\end{pmatrix}.}
\tag{14}
$$

Each entry is one actual multiplication coefficient, since its support difference determines the coefficient uniquely. The nonstandard exponents follow from the uncrossing formula: their two factors are $3q-2$ and $(q-1)^2$. Both standard anchor exponents are zero. The signs in (14) use odd $q$: $J_1S$ has positive exterior sign, $J_2T$ has negative sign, and $BT=-TB$.

Consequently the chosen pivot has determinant

$$
\boxed{
c_Ac_B-c_{J_1}c_{J_2}t^{2\rho_q}.}
\tag{15}
$$

Its inverse has a genuine denominator (15); its numerator entries do not all share that factor. This is a statement about an exact pivot of the actual complex. The vanishing of this pivot does not imply that the full differential loses rank.

The canonical homotopy on the two selected target monomials is

$$
h(x_{T\sqcup B})=-x_T/c_B,\qquad
h(x_{A\sqcup S})=x_S/c_A.
\tag{16}
$$

The second equality has no recursive correction, because no neighbor of the first anchor other than $A$ lies entirely before $\min S=q+1$.

## Nonnilpotence after all path contributions

Let $\delta=d_t-d_0$, and let $Q=h\delta$ on normalized degree one. A raw two-cycle alone would not prove that $Q$ is nonnilpotent: other path contributions might cancel it. Here the complete coefficient extraction can be performed.

On a degree-two standard monomial $x_Ix_J$, with $I<J$, formula (9) has only the following types of terms.

* If $I=A$, it contains $x_J/c_A$.
* If $I\ne A$, $\min I\le q$, and $J$ is the consecutive anchor immediately after $\max I$, it contains exactly $-x_I/c_J$.
* If $I=A$ and $J$ is a consecutive anchor, it may additionally contain $c_u x_u/(c_Ac_J)$, where $u\ne A$, $\min u\le q$, and $\max u=\min J-1$.

Call the first two types direct and the last type recursive. The coefficient of

$$
\mu=\frac{c_{J_1}c_{J_2}}{c_Ac_B}
$$

in $\operatorname{tr}(Q^2)$ is

$$
\boxed{4t^{2\rho_q}\ne0.}
\tag{17}
$$

Here is the full path classification.

For two direct homotopies, the two deleted anchors must be $A$ and $B$, and the two added coefficients must be $J_1$ and $J_2$. There are exactly two unoriented cycles. One is the pair $S,T$ in (12). The other is

$$
S'=(A\setminus\{1\})\cup\{2q-1\},
\qquad
T'=(B\setminus\{b\})\cup\{2q-1\}.
\tag{18}
$$

To see completeness, start just before deleting $A$. The resulting support lies entirely after $q$. To return by deleting $B$, the other support must have maximum $2q-1$ and minimum at most $q$. If the first added label is $J_1$, disjointness forces $S'$; if it is $J_2$, it forces $T$. These determine the two cycles uniquely. Each cycle has positive product $\mu t^{2\rho_q}$: the two signs in the $S,T$ cycle are both negative, and the two signs in the $S',T'$ cycle are both positive. Each cycle contributes twice to the trace.

A recursive homotopy cannot contribute this Laurent monomial. Its denominator is $c_Ac_D$, where $D$ is the consecutive anchor after its output $u\ne A$, and its numerator contains $c_u$.

* If $u$ is a nonanchor, it must equal $J_1$ or $J_2$ to avoid an extra coefficient variable. Its following anchor $D$ is not $B$. The factor $c_D$ would have to cancel against an added anchor coefficient. Adding $D$ either before or after that recursive step is then a standard separated multiplication, whose contribution to $\delta$ is zero.
* If $u$ is an anchor, it must cancel the denominator of the other direct homotopy. The remaining denominator forces $D=B$, so $u=[q,2q-1]$. The other direct homotopy would have to delete this anchor and return to $J_1$ or $J_2$, whose maximum is too large to be the prefix before that anchor. This is impossible.
* Two recursive homotopies have denominator divisible by $c_A^2$. Neither output equals $A$, and adding the first anchor $A$ is always a standard multiplication, so $\delta$ has no $c_A$ term. Thus no numerator can reduce this to the single factor $c_A$ in $\mu$.

This exhausts the possible label cancellations and proves (17). In characteristic zero a nilpotent operator has zero trace of every positive power. Hence

$$
\boxed{h\delta\text{ is generically nonnilpotent for every odd }q\ge3,\ N\ge3q-1.}
\tag{19}
$$

The formal inverse $(1+h\delta)^{-1}$ therefore cannot be replaced by a finite geometric series in this canonical contraction. The two-anchor pivot (15) gives an explicit rational resummation of one feedback component.

This does not assert that every entry of the sandwiched effective differential retains that pole: projection or additional algebraic cancellation can remove a pole in a particular entry. It does prove that the full homotopy operator does not truncate, and that raw path acyclicity is unavailable as a justification for truncation.

## Continuation boundary

The all-residue first page (5), explicit coefficient contraction (8)--(9), and label conservation (11) make the transferred problem concrete. The feedback theorem (19) shows that solving it requires actual rational inverses or a different contraction; a finite enumeration of nonrepeating paths would omit terms.

No generic survivor follows from the bad special fiber or the local pivot divisor. To establish concentration, one must control the full transferred maps after resumming the feedback and retaining shared coefficient identities. A potentially useful next step is to identify pivot denominators or contracted blocks whose poles cancel uniformly in the effective differential, and then seek a smaller closed recursive complex. That cancellation has not been proved here.
