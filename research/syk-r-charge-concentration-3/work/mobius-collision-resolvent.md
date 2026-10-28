# Möbius truncation of the actual collision coefficient

Date: 2026-10-28. Status: the Möbius invariance, finite resolvent formula, and actual multiplier support below are proved. Their extension to a closed source module for the full coupled graph remains open. Independent review pending.

This note gives an all-order generating identity for the shared collision coefficients. It retains the complete C coefficient polynomial and the same D weights throughout. It is a continuation of [the finite normal-recursion criterion](normal-recursion-termination.md), not another low-order rank calculation.

## Möbius invariance at the D middle degree

Let $D$ have $2q$ sites, and put

$$
P_q=P_q(T_D),\qquad F_w=\sum_{i\in D}w_if_i,
\qquad K_k(w)=\ker(F_w^k|P_q).
\tag{1}
$$

For distinct w and every parameter s at which the denominators are nonzero,

$$
\boxed{
K_k\left(\frac{w}{1+sw}\right)=K_k(w).}
\tag{2}
$$

Affine changes of w likewise leave this kernel unchanged, because $f_D$ kills $P_q$. Thus $K_k$ is unchanged under every invertible fractional linear change of its weights. The assertion concerns the actual subspace of the fixed primitive module, not just its dimension.

Here is an elementary proof from [the primitive Gaudin commutator](gaudin-normal-closure.md). Write $w_i(s)=w_i/(1+sw_i)$ and

$$
B_k(s)=F_{w(s)}^k,\qquad
G_i(w)=\sum_{j\ne i}\frac{\sigma_{ij}}{w_i-w_j},\qquad
Q(w)=\sum_iw_i^2G_i(w).
$$

The exact identity $[F_w^k,G_i]=-k(k+1)f_iF_w^{k-1}$ on $P_q$ gives

$$
B_k'(s)=\frac{B_k(s)Q(w(s))-Q(w(s))B_k(s)}{k+1}.
\tag{3}
$$

On $P_q(T_{2q})$ one has

$$
\sum_{j\ne i}\sigma_{ij}=(q-2)I,
\qquad
Q(w)=(q-2)\left(\sum_iw_i\right)I.
\tag{4}
$$

For completeness, the first equality follows directly from the one-site spin identity. With $n_i=z_if_i$, the permutation sum on ordinary primitives of degree r is

$$
\sum_{j\ne i}\sigma_{ij}
=(N-1-r)I-(N-2r+2)n_i+Lf_i.
$$

At $N=2q,r=q$, $Lz=0$ for every $z\in P_q$, and $[f_i,L]=1-2n_i$ gives $Lf_iz=(2n_i-1)z$. Substitution proves (4).

Consequently (3) has the form $B_k'=C_k(s)B_k$, with a rational target endomorphism $C_k(s)$. If $B_k(0)z=0$, the unique formal solution of this linear equation is $B_k(s)z=0$. This is a rational identity, so it holds wherever defined. Applying the inverse fractional linear change proves equality in (2). No Bethe-basis theorem or rank assumption is needed.

For $z\in K_3(w)$, (2) is the all-order shared-moment identity

$$
\boxed{
\left(F_1-sF_2+s^2F_3-s^3F_4+\cdots\right)^3z=0,\qquad
F_r=\sum_iw_i^rf_i.}
\tag{5}
$$

For example its first three nonconstant coefficients are

$$
F_1^2F_2z=0,
\qquad
F_1^2F_3z=-F_1F_2^2z,
$$

$$
3F_1^2F_4z+6F_1F_2F_3z+F_2^3z=0.
\tag{6}
$$

The last two equations relate higher fields; they do not say that each summand vanishes. This distinction is required when using them in the actual normal quotient.

## Multiplication on a middle primitive

Write $Y=L_D$ and $W_b=\sum_{i\in D}b_i z_i$. For any homogeneous Boolean polynomial u of degree r and $z\in P_q(T_{2q})$,

$$
\boxed{
uz=\frac{(-1)^r}{(2r)!}Y^{2r}u(f)z.}
\tag{7}
$$

To prove (7), Boolean complement satisfies $\star z=(-1)^qz$ and $\star(uz)=u(f)\star z$. The vector $u(f)z$ is ordinary primitive of degree $q-r$. Its string has capacity $2r$, and $\star(Y^{2r}u(f)z)=(-1)^{q-r}(2r)!u(f)z$. Applying $\star$ proves the identity.

In particular $F_b^kz=0$ implies $W_b^kz=0$. Combining (2) and (7), every fractional linear reweighting b of w gives the exact truncation

$$
\exp(sW_b)z
=z-\frac{sY^2}{2}F_bz+\frac{s^2Y^4}{48}F_b^2z
\qquad(z\in K_3(w)).
\tag{8}
$$

This statement remains true with a formal fractional linear parameter in b. That is precisely the situation introduced by the actual primitive projector.

## Exact projected-power resolvent

Now use the actual $3q$-site collision algebra, with $|C|=q$, $|D|=2q$, and $X=L_C$, $Y=L_D$, $L=X+Y$. Allow arbitrary C weights $a_i$ and the actual D weights

$$
a_i=d+t w_i\quad(i\in D).
\tag{9}
$$

The directions w and the vector $z\in K_3(w)$ are held fixed when evaluating the coefficient family. Put

$$
\mathcal P_n(a)=\pi_n\left((\sum_{i\in C\sqcup D}a_i z_i)^n\right),
\qquad n\le\lfloor3q/2\rfloor.
\tag{10}
$$

Use the usual rising factorial $(b)_k$. Define the two-parameter product and the D resolvent by

$$
E_C(s,u)=\prod_{i\in C}(1+sa_i(z_i+u)),
\qquad
P_D(su)=\prod_{i\in D}(1+sua_i),
$$

$$
A_i(s,u)=\frac{a_i}{1+sua_i}\quad(i\in D),
\qquad F_A=\sum_{i\in D}A_i(s,u)f_i.
\tag{11}
$$

Every $A_i$ is the same fractional linear function of $w_i$. Equations (2) and (8) therefore give

$$
\prod_{i\in D}(1+sa_i(z_i+u))z
=P_D(su)\left(z-\frac{sY^2}{2}F_Az+\frac{s^2Y^4}{48}F_A^2z\right).
\tag{12}
$$

The actual primitive-projector identity is

$$
\boxed{
\mathcal P_n(a)z
=n![s^n]\sum_{k=0}^n
\frac{(-X)^k}{(3q-2n+2)_k}[u^k]
E_C(s,u)P_D(su)
\left(z-\frac{sY^2}{2}F_Az+\frac{s^2Y^4}{48}F_A^2z\right).}
\tag{13}
$$

To verify the normalization, write

$$
\pi_n=\sum_{k=0}^n
\frac{(-1)^kL^kf^k}{k!(3q-2n+2)_k},
$$

$$
e^{uf}e^{sW_a}=\prod_{i\in C\sqcup D}(1+sa_i(z_i+u)).
$$

The coefficient $[s^nu^k]$ of the latter is $f^kW_a^n/(n!k!)$. Multiplication by z allows every outside $L^k$ to be replaced by $X^k$, since $Yz=0$. Insert (12) to obtain (13).

The apparent resolvent denominators cancel. In fact

$$
P_D(su)F_A^rz
=r!\sum_{\substack{I\subset D\\|I|=r}}
\left(\prod_{i\in I}a_i\right)
\prod_{j\in D\setminus I}(1+sua_j)f_Iz,
\qquad f_I=\prod_{i\in I}f_i.
\tag{14}
$$

Thus (13) is a finite polynomial formula for the actual coefficients, not a replacement by independent formal moment parameters.

An equivalent expression with no auxiliary coefficient extraction is

$$
\boxed{
\begin{aligned}
\mathcal P_n(a)z
={}&n!\sum_{r=0}^{\min(2,n)}\frac{(-1)^rY^{2r}}{(2r)!}
\sum_{\substack{I\subset D\\|I|=r}}a_I f_Iz\\
&\quad\cdot
\sum_{\substack{J\subset C\\|J|\le n-r}}
\frac{a_Jz_J(-X)^{n-r-|J|}}
{(3q-2n+2)_{n-r-|J|}}
e_{n-r-|J|}(a_{(C\sqcup D)\setminus(I\cup J)}),
\end{aligned}}
\tag{15}
$$

where $a_I=\prod_{i\in I}a_i$ and $e_j$ is the ordinary elementary symmetric polynomial in the displayed coefficient set. All C coefficients and every dependence on the omitted D indices remain visible. No source lift has yet been discarded or solved by this formula.

## Support for the shared H and G

For every n in (10), equations (13)–(15) prove the exact D-degree support

$$
\boxed{
\mathcal P_n(a)z\in
\bigoplus_{r=0}^{2}(T_C)_{n-r}\otimes
Y^{2r}P_{q-r}(T_D).}
\tag{16}
$$

The D primitive fields in these three summands are coefficient-dependent combinations of $f_Iz$, $|I|\le2$. They need not be scalar multiples of $z,F_wz,F_w^2z$.

The actual collision coefficients use $J=\mathcal P_{q-1}$, $G=\mathcal P_q$, $U_+=\mathcal P_{q+1}$ and the shared coefficient operator

$$
\mathscr R=\sum_i a_i-\sum_i a_i^2\partial_{a_i},
$$

with H the fixed combination of $U_+$, $L\mathscr RG$ and $L^2\mathscr R^2J$ in [the reciprocal-factorization proof](mixed-collision.md). The vector field in $\mathscr R$ preserves the fractional linear D-weight locus, and its scalar term changes no support. Hence (16) holds after any number of $\mathscr R$ applications, with the same three D primitive degrees. Multiplication by an outside L again reduces to X after multiplication by z.

It follows that each actual coefficient multiplier

$$
H,\quad fH,\quad f^2H,\quad G
\tag{17}
$$

sends the D-top field z into the same three-height D module, at every order of the actual mixed family. This conclusion uses the actual common H,G construction, rather than a matrix with independently selected entries.

For example, on the middle source $x_z=(Lz,q^2z/4)$ one has $f(Lz)=qz$ and $f^2(Lz)=0$, so the complete four-row image is exactly

$$
\left(
LH z,
-\frac{qHz+L(fH)z}{2},
\frac{q(fH)z+L(f^2H)z-q^2Gz}{4},
\frac{q^2Hz}{4}
\right).
\tag{18}
$$

Each entry is computable by (15) and the fixed coefficient operator above. C capacity clips the first row to D degree $q+2$. The other rows retain every available C monomial; no target projection or Schur quotient has been suppressed.

## Exact extension to every leading graph component

The lower D fields in the complete second-normal graph can also be retained exactly. Put

$$
b_i=\frac{sa_i}{1+sua_i},\qquad
H_c=\sum_{i\in D}c_i(1-2z_if_i),\qquad
Z_c=\sum_{i\in D}c_i z_i,
$$

$$
\mathcal J_w(b)=F_w-H_{wb}-Z_{wb^2},
\qquad
\mathcal B_z(s,u)=z-\frac{sY^2}{2}F_Az+\frac{s^2Y^4}{48}F_A^2z.
\tag{19}
$$

Products of coefficient vectors in (19) are pointwise. The one-site $\mathfrak{sl}_2$ commutator gives the exact finite conjugation

$$
e^{W_b}F_we^{-W_b}=\mathcal J_w(b).
\tag{20}
$$

Indeed $[z_i,f_i]=-(1-2z_if_i)$, its second commutator is $-2z_i$, and the third is zero. Consequently, for every $\ell\ge0$,

$$
\boxed{
\prod_{i\in D}(1+sa_i(z_i+u))F_w^\ell z
=P_D(su)\mathcal J_w(b)^\ell\mathcal B_z(s,u).}
\tag{21}
$$

In particular (21) treats all three D fields of the actual graph, with $\ell=0,1,2$. It does not impose the false condition that $F_A^{3-\ell}F_w^\ell z$ vanish. The higher fields generated by the conjugation are retained as operators on the same z.

There is also an exact bounded expression for every outside Y power. Introduce an auxiliary variable y. Since $Yz=0$ and $b+y$ is still fractional linear in w,

$$
\boxed{
e^{yY}\prod_{i\in D}(1+sa_i(z_i+u))F_w^\ell z
=P_D(su)\mathcal J_w(b+y)^\ell\mathcal B_z(s,u).}
\tag{22}
$$

The right side is polynomial of degree at most $2\ell$ in y. This identity accounts for every global raising factor in the primitive projector and in the actual source strings.

For the graph field $\zeta_\ell=c_\ell\otimes F_w^\ell z$, with $c_\ell\in P_\ell(T_C)$, the complete replacement for (13) is

$$
\boxed{
\begin{aligned}
\mathcal P_n(a)\zeta_\ell
={}&n![s^n]\sum_{k=0}^n
\frac{(-1)^k}{(3q-2n+2)_k}[u^k]\,c_\ell E_C(s,u)P_D(su)\\
&\qquad\cdot
\left.\partial_y^k\left(e^{yX}\mathcal J_w(b+y)^\ell\mathcal B_z(s,u)\right)\right|_{y=0}.
\end{aligned}}
\tag{23}
$$

Only derivatives of $\mathcal J_w(b+y)^\ell$ through order $2\ell$ occur. Thus (23), followed by the fixed $\mathscr R$ operations, evaluates every multiplier on every component of the actual leading graph. Its middle/highest source strings are linear combinations of $X\zeta_\ell$ and $Y\zeta_\ell$; these extra factors are included by multiplication or by one further y derivative. The global f and $f^2$ source factors in the augmented map are the exact ordinary string scalars, since each $\zeta_\ell$ is globally primitive.

## Uniform primitive support of the whole leading graph

Equation (23) has a stronger support consequence than a finite Taylor truncation. Under the global D $\mathfrak{sl}_2$, the field $\mathcal B_z$ belongs to the sum of the spin-zero, spin-one and spin-two modules: its three displayed terms are top string vectors with primitive degrees $q,q-1,q-2$.

The operator space spanned by the individual $f_i$, $1-2z_if_i$, and $z_i$ is a direct sum of spin-one modules under commutation with the global D $\mathfrak{sl}_2$. Hence applying $\ell$ such operators can increase the spin by at most $\ell$. This follows directly from the equivariant evaluation map from the $\ell$th tensor power of that operator space; the largest weight in its tensor product with a spin-r module is $2(r+\ell)$. Every $\mathcal J_w(b+y)^\ell\mathcal B_z$ therefore has only spins at most $\ell+2$. Outside Y powers stay in those same strings, and the other operations in (23) act only on the coefficients or C variables.

Thus the exact all-order result is

$$
\boxed{
\mathcal P_n(a)\zeta_\ell
\text{ has D primitive index at least }q-\ell-2.}
\tag{24}
$$

Its D degree is between $q-\ell$ and $q+\ell+2$. The same bounds on primitive index and upper D degree hold for the actual multipliers H, $fH$, $f^2H$, G, and for a source with one extra X or Y. All $\mathscr R$ derivatives preserve the spin bound because they only change the scalar coefficient vectors in the spin-one operator space.

For the whole leading graph, $0\le\ell\le2$, so its actual four-row image has

$$
\boxed{q-4\le\text{D primitive index}\le q.}
\tag{25}
$$

The target total degrees of the four augmented rows are $2q+2,2q+1,2q,2q+1$. Since the upper D degree is $q+4$, the respective C primitive indices are at most $2,3,4,3$. Missing or negative indices are simply omitted. In particular the complete actual image of this leading source family occupies only the fixed primitive rectangle

$$
\boxed{0\le\text{C primitive index}\le4,
\qquad q-4\le\text{D primitive index}\le q,}
\tag{26}
$$

independently of q. The primitive multiplicity fields in that rectangle remain correlated through z and the exact formula (23); they are not independent generic entries.

## Boundary of the reduction

Equations (21)–(26) are formulas for the actual family applied to its complete leading graph, valid at every parameter order. They do not solve the old-image source equations at every order. Those further lifts can introduce additional coupled source fields, and no invariant source extension inside (26) has been established.

Consequently the result supplies a finite primitive-support matrix for testing a proposed actual source gauge or a Wong closure. It does not assert that the graph is an exact kernel, that its third repair extends to every order, or that the eventual source module stays in the displayed rectangle. The remaining obligation is to show that the true lower-image relations close inside an explicitly controlled extension of (23), or to derive a surviving obstruction after all those relations have been removed.

No finite model instance or numerical exterior-rank certificate is used.
