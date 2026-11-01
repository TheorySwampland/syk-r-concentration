# A complete depth zero body model and its Casimir operator

Date: 2026-11-01. Status: the homogeneous realization, normalized quadratic multiplier, and matched-compound formula below have uniform derivations and await independent review. They retain the full module $M_{0,2c}$ for every $c\ge1$. These formulas provide the actual finite body operator; they do not assert all-$c$ compound injection.

The [entry](../ENTRY.md) was reread in full. The [first positive-depth model](first-depth-body-operator.md) was read for comparison. The present module is a different complete representation, not a truncation of that nine-dimensional body model. No finite physical-parameter enumeration or numerical rank certificate is used.

## Exact homogeneous realization

Let $e,f$ and $u,v$ be two standard body doublets. On

$$
\mathscr P_{2c}=\operatorname{Sym}^{2c}
\bigl(\langle e,f\rangle\oplus\langle u,v\rangle\bigr)
$$

define the commuting operators

$$
\boxed{
x=u\partial_f,\qquad
y=\frac{v\partial_f-u\partial_e}{2},\qquad
z=-v\partial_e.}
\tag{1}
$$

The diagonal body raising operator is $E=e\partial_f+u\partial_v$, so $[E,x]=0$, $[E,y]=x$, and $[E,z]=2y$, exactly as in the actual body convention. Relative $S=\mathbb C[x,y,z]$ degree is the degree in $u,v$. Its degree-$j$ level is therefore

$$
\mathscr P_{2c}^{(j)}
=\operatorname{Sym}^{2c-j}\langle e,f\rangle
\otimes\operatorname{Sym}^{j}\langle u,v\rangle,
\qquad0\le j\le2c.
\tag{2}
$$

The complete Cartan relation vanishes literally: the operator

$$
x+2ty+t^2z=(u+tv)(\partial_f-t\partial_e)
$$

annihilates $(e+tf)^{2c}$. Thus all coefficients of the relation orbit $(x+2ty+t^2z)(e+tf)^{2c}$ are retained and annihilated. The resulting map from the full presented module $M_{0,2c}$ onto $\mathscr P_{2c}$ is surjective: every monomial $e^a f^b u^jv^\ell$ is a nonzero scalar multiple of $x^jz^\ell(e^{a+\ell}f^{b+j})$.

The accepted full body presentation gives

$$
\dim(M_{0,2c})_j=(j+1)(2c-j+1)
\qquad(0\le j\le2c),
$$

which equals the dimension of (2). Hence

$$
\boxed{M_{0,2c}\cong\mathscr P_{2c}
\quad\text{with the actual action (1).}}
\tag{3}
$$

In particular the complete critical source and quadratic target are

$$
B_c=(M_{0,2c})_{c-1}
=\operatorname{Sym}^{c+1}\langle e,f\rangle
\otimes\operatorname{Sym}^{c-1}\langle u,v\rangle,
\tag{4}
$$

$$
B_c^{[2]}=(M_{0,2c})_{c+1}
=\operatorname{Sym}^{c-1}\langle e,f\rangle
\otimes\operatorname{Sym}^{c+1}\langle u,v\rangle.
\tag{5}
$$

Both have dimension $c(c+2)$. These identifications include the source relations already present for $c\ge2$.

## Transfer and the invariant quadratic

Define the transfer pair

$$
\mathsf D=u\partial_e+v\partial_f,
\qquad
\mathsf F=e\partial_u+f\partial_v.
\tag{6}
$$

Both commute with the diagonal body $\operatorname{SL}_2$. Direct expansion gives

$$
\boxed{\Delta=xz-y^2=-\tfrac14\mathsf D^2.}
\tag{7}
$$

Write $I=ev-fu$. The critical body decomposition is

$$
B_c=\bigoplus_{L=1}^{c}V_{2L}.
\tag{8}
$$

Explicit highest source and target vectors in spin $L$ are

$$
f_L=I^{c-L}e^{L+1}u^{L-1},
\qquad
g_L=I^{c-L}e^{L-1}u^{L+1}.
\tag{9}
$$

Since $\mathsf D I=\mathsf F I=0$,

$$
\mathsf D^2f_L=L(L+1)g_L,
\qquad
\mathsf F^2g_L=L(L+1)f_L.
\tag{10}
$$

Let $\mathbf J_s,\mathbf J_r$ denote the standard row spin operators. On (4), their spins are

$$
j_s=\frac{c+1}{2},\qquad j_r=\frac{c-1}{2}.
$$

Put

$$
\mathbf T=\mathbf J_s+\mathbf J_r,\qquad
\mathbf W=\mathbf J_s-\mathbf J_r,\qquad
\mathcal C=\mathbf T^2.
\tag{11}
$$

The body Casimir $\mathcal C$ has eigenvalues $L(L+1)$ on (8), all nonzero. Equations (10) therefore give the complete inverse between the two actual levels:

$$
\boxed{
(\mathsf D^2)^{-1}=\mathcal C^{-2}\mathsf F^2,
\qquad
\Delta^{-1}=-4\mathcal C^{-2}\mathsf F^2.}
\tag{12}
$$

This is a graded vector-space inverse, not localization of the body algebra.

## Closed quadratic multiplier

Use Cartesian components of the cross-row vector $\mathbf S$ defined by

$$
S_+=x,\qquad S_-=-z,\qquad S_z=-y.
\tag{13}
$$

Thus $S_1=(x-z)/2$, $S_2=(x+z)/(2i)$, and

$$
\widehat Q:=\mathbf S^2=y^2-xz
=\tfrac14\mathsf D^2=-\Delta.
\tag{14}
$$

Normalization by $\widehat Q$ makes its scalar quadratic multiplier the identity. Normalization by the original $\Delta$ changes the final sign.

Define, entirely on the critical source,

$$
\boxed{
\mathbf A=j_s\mathbf T+\tfrac14[\mathcal C,\mathbf W].}
\tag{15}
$$

The commutator is componentwise. Define the symmetric operator tensor

$$
\boxed{
\begin{aligned}
\mathcal B_{ij}={}&
\tfrac12\{A_i,A_j\}
+\tfrac12(W_iA_j+W_jA_i)\\
&-(J_{s,i}J_{r,j}+J_{s,j}J_{r,i})
-\delta_{ij}\bigl(j_s^2-\mathbf J_s\cdot\mathbf J_r\bigr).
\end{aligned}}
\tag{16}
$$

Every product has its displayed order. In particular $\mathcal C^{-2}$ must not be commuted through (16).

**Quadratic multiplier theorem.** For every symmetric matrix $G$, put $q_G=\sum_{i,j}G_{ij}S_iS_j$. Then the complete normalized multiplication on $B_c$ is

$$
\boxed{
\mathcal D_G:=\widehat Q^{-1}\circ q_G
=4\mathcal C^{-2}\sum_{i,j}G_{ij}\mathcal B_{ij}.}
\tag{17}
$$

Equivalently $\Delta^{-1}q_G=-\mathcal D_G$. Formula (17) is a closed operator on the ordinary tensor product of row spins in (4); no quotient or inverse between body levels remains implicit.

### Derivation of the operator tensor

The cross-row operators satisfy

$$
[\mathsf F,S_i]=W_i,\qquad
[\mathsf F,W_i]=-2R_i,
\tag{18}
$$

where the opposite cross-row vector has $R_+=e\partial_v$, $R_-=f\partial_u$, and $R_z=(e\partial_u-f\partial_v)/2$. Normal ordering at row degrees $(c+1,c-1)$ gives

$$
\mathsf F S_i=A_i.
\tag{19}
$$

For example,

$$
\mathsf F x
=J_{s,+}(N_u+1)+J_{r,+}N_f
=j_sT_++\tfrac14[\mathcal C,W_+],
$$

and body covariance supplies the other two components. Equation (18) gives

$$
\mathsf F^2S_iS_j=A_iA_j+W_iA_j-2R_iS_j.
\tag{20}
$$

The exact symmetric two-row identity is

$$
R_iS_j+R_jS_i
=J_{s,i}J_{r,j}+J_{s,j}J_{r,i}
+\delta_{ij}\bigl(j_s^2-\mathbf J_s\cdot\mathbf J_r\bigr).
\tag{21}
$$

To derive it, write the row density matrices as $N_sI/2+\mathbf J_s\cdot\boldsymbol\sigma$ and $N_rI/2+\mathbf J_r\cdot\boldsymbol\sigma$. The symmetric Pauli identity gives the cross term in (21); differentiating the intermediate row variable contributes $\delta_{ij}N_s/2$. The scalar sum is $N_s(N_r+2)/4=(c+1)^2/4=j_s^2$.

Because the $S_i$ commute, symmetrizing (20) and using (21) gives $\mathsf F^2S_iS_j=\mathcal B_{ij}$. Equation (12) proves (17). In particular,

$$
\sum_i\mathcal B_{ii}=\tfrac14\mathcal C^2,
\qquad
\mathcal D_I=\operatorname{id}.
\tag{22}
$$

This normalization follows from the actual transfer identity $\mathbf S^2=\mathsf D^2/4$.

## Explicit body spin data

Formula (17) can be implemented directly in the body spins $L=1,\ldots,c$. The vector $\mathbf W$ has only diagonal and adjacent-spin blocks. Its diagonal block is

$$
\boxed{
\Pi_L\mathbf W\Pi_L
=\frac{c+1}{L(L+1)}\,\mathbf T\Pi_L.}
\tag{23}
$$

In an orthonormal Clebsch–Gordan convention, its squared adjacent reduced matrix element is

$$
\boxed{
\left|\langle L+1\Vert\mathbf W\Vert L\rangle\right|^2
=\frac{\bigl((L+1)^2-1\bigr)
\bigl((c+1)^2-(L+1)^2\bigr)}{L+1}.}
\tag{24}
$$

The phases of successive spin summands can make the upward reduced element positive. The downward element is then fixed by Hermiticity in the chosen spherical convention. These phase choices only conjugate the full body matrix; the differential realization (1) fixes an exact basis-independent operator.

Equation (23) follows from $\mathbf T\cdot\mathbf W=j_s(j_s+1)-j_r(j_r+1)=c+1$. For (24), use $\mathbf W^2=(c+1)^2-\mathcal C$ and the rank-one selection rule. If $R_L$ is the squared upward reduced element, taking the trace on spin $L$ gives

$$
R_{L-1}+R_L+
\frac{(c+1)^2(2L+1)}{L(L+1)}
=(2L+1)\bigl((c+1)^2-L(L+1)\bigr).
$$

The lower boundary $R_0=0$ determines the recurrence, whose solution is (24); its upper boundary $R_c=0$ is automatic. Consequently (15) becomes

$$
\begin{aligned}
\Pi_L\mathbf A\Pi_L&=j_s\mathbf T\Pi_L,\\
\Pi_{L+1}\mathbf A\Pi_L
&=\tfrac{L+1}{2}\Pi_{L+1}\mathbf W\Pi_L,\\
\Pi_{L-1}\mathbf A\Pi_L
&=-\tfrac L2\Pi_{L-1}\mathbf W\Pi_L.
\end{aligned}
\tag{25}
$$

Thus (16)–(17) are explicit bandwidth-two operators in body spin, with all adjacent-spin mixing retained.

## Matched compound as an ordered Casimir expression

Let $\mathbf J_1,\mathbf J_2$ be the two auxiliary spin-$h$ operators before restriction to $\Lambda^2U$. The matched net is exactly $\Omega=2\mathbf J\cdot\mathbf S$. Define

$$
P_a=\mathbf J_a\cdot\mathbf A,\quad
W_a=\mathbf J_a\cdot\mathbf W,\quad
X_a=\mathbf J_a\cdot\mathbf J_s,\quad
Y_a=\mathbf J_a\cdot\mathbf J_r
\qquad(a=1,2).
$$

The complete normalized ordinary second compound is

$$
\boxed{
\begin{aligned}
(1\otimes\widehat Q^{-1})\Lambda^2\Omega
=16\mathcal C^{-2}\Big[&
\tfrac12\{P_1,P_2\}
+\tfrac12(W_1P_2+W_2P_1)\\
&-X_1Y_2-X_2Y_1\\
&-(\mathbf J_1\cdot\mathbf J_2)
\bigl(j_s^2-\mathbf J_s\cdot\mathbf J_r\bigr)
\Big]\Big|_{\Lambda^2U\otimes B_c}.
\end{aligned}}
\tag{26}
$$

The entire expression is symmetric under exchange of the auxiliary factors, so it preserves their exterior square. Individual auxiliary factors are formed on $U\otimes U$ before this restriction.

Every building block is an ordered expression in pairwise Casimirs. For example,

$$
X_a=\tfrac12\bigl(\mathcal C_{a,s}-h(h+1)-j_s(j_s+1)\bigr),
$$

$$
Y_a=\tfrac12\bigl(\mathcal C_{a,r}-h(h+1)-j_r(j_r+1)\bigr),
$$

$$
P_a=j_s(X_a+Y_a)+\tfrac14[\mathcal C,X_a-Y_a].
\tag{27}
$$

The two remaining dot products are similarly determined by the auxiliary and body total Casimirs. The pairwise Casimirs do not all commute: their order and the commutator in (27) are part of the actual map and cannot be replaced by scalar labels before resolving the multiplicity space.

Equations (23)–(27) give a finite exact recoupling problem for arbitrary $c$ and auxiliary spin, with the complete body module built in. They do not make its matched multiplicity matrices independently generic.

## The label four specialization and next layer

At $c=2$,

$$
B_2=\operatorname{Sym}^3\mathbb C^2\otimes\mathbb C^2
=V_4\oplus V_2,\qquad \dim B_2=8,
$$

and

$$
\mathcal C=2\Pi_1+6\Pi_2,\qquad
\mathcal C^{-2}=\tfrac14\Pi_1+\tfrac1{36}\Pi_2.
\tag{28}
$$

Here $j_s=3/2$, $j_r=1/2$, the adjacent reduced square in (24) is $15/2$, and the off-diagonal blocks of $\mathbf A$ are the corresponding $\mathbf W$ blocks with opposite signs. This is a complete eight-dimensional body model.

By contrast, $M_{1,2}$ has spins $0,1,2$ and dimension nine. Its quadratic operators mix the scalar summand with the others. Removing that summand is not the construction (3), and its pairing eigenvalues do not transfer to (28).

The separate [depth-zero label-four injection](depth-zero-four-injection.md) and [second ideal-layer conclusion](raw-second-ideal-layer.md) establish their stated generic ranges. The present note supplies a general model extending naturally to $M_{0,6}$ and higher labels. It proves no all-$c$ injection theorem: those complete compound ranks still require their own determinant, actual deformation, or other full-rank argument. Eta correction and the original RC objective remain separate obligations.
