# Laughlin next-boundary simple pole

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy`, with the general collision recurrence and mixed endpoint developed jointly with `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy/u_collision_audit`. `/root/linear_u_koszul_construction` independently rederived the complete recurrence and endpoint coefficient. Status: complete analytic derivation, awaiting complete contributor read and separate whole-source review. No parameter scan, rank experiment, certificate replay, aggregate edit, or commit was used. The Markdown style skill is applied.

Let \(q\ge3\) be odd, let \(m\ge9\) be odd and nontriangular, and put
\[
d=m(q-1),\qquad V=\operatorname{Sym}^d\mathbb C^2,
\qquad C=\Delta_q^m\in\Lambda^qV.
\tag{1}
\]
Here nontriangular means \(2m\ne c(c+1)\) for every integer \(c\ge0\). All exterior polynomials use the increasing Slater convention and \(\Delta_n(z)=\prod_{i<j}(z_j-z_i)\).

**Theorem.** For every actual cycle \(\alpha\in\Lambda^{q+1}V\), \(C\wedge\alpha=0\), its first diagonal jet satisfies
\[
\boxed{\quad
\prod_{u\in U}(t-u)^{m-1}\ \bigm|\ j_t\alpha(U),
\qquad |U|=q-1.
\quad}
\tag{2}
\]
Consequently
\[
F(U,t)=\frac{j_t\alpha(U)}{C(U,t)}
\tag{3}
\]
has at most simple poles along every divisor \(t=u_i\). This proves the distinguished-point pole bound satisfied by incoming jets. It does not remove poles on diagonals within \(U\), identify the incoming image, or prove degree-\((q+1)\) exactness.

The proof uses no separate-degree cutoff. It applies unchanged when the same fixed \(C\) is embedded into a larger polynomial space and \(\alpha\) is an alternating polynomial of degree \(q+1\) in the exterior sense. No larger-space invariance is asserted.

## Dependency and notation

We use the even rational-field injectivity theorem from the accepted [higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md): the matching operator
\[
I_S(g)=\sum_M g^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\in S\setminus\bigcup M}\partial_i,
\qquad I_\varnothing=1,
\tag{4}
\]
is injective on the full rational field whenever \(|S|\) is even and \(g\ne c(c+1)\) for \(c\ge0\). All derivatives act on the input to their right. We put \(g=2m\) throughout.

The base step is the [triple-germ contributor source](laughlin-next-boundary-triple-germ-contributor.md), frozen at SHA-256 `7f93170c2b69ff75875993e27177013ee3875a55860a0f141dd4a852b0a5bb9c`. Its complete author and contributor reads passed. It proves, in the range (1), that the lowest triple germ vanishes and hence the first jet below is divisible by \((t-z)^4\). Its derivation retains every occupancy of the complete leading shuffle equation, obtains the factor \(m-7\), and closes with the same even rational-field theorem. This source retains that result as a dependency and does not alter its frozen text.

Put \(W=(w_1,\ldots,w_{q-2})\), so \(|W|\) is odd, and define
\[
\begin{gathered}
H(z,t;W)=j_t\alpha(z,W),\qquad K(z,y)=C(z,W,y),\\
A(z,y)=K(z,y)^2 I_W\circ M_{K(z,y)^{-1}},\\
D(s,W)=\Delta_W^m\prod_{w\in W}(w-s)^{2m},\\
Q(z,y)=\frac{K(z,y)}{(y-z)^m},\qquad
\widetilde A(z,y)=Q(z,y)^2 I_W\circ M_{Q(z,y)^{-1}}.
\end{gathered}
\tag{5}
\]
Here \(M_h\) denotes multiplication by \(h\). These operators differentiate only \(W\). Subscripts \(z,y\) differentiate their operator coefficients. The polynomial \(Q\) and the operator \(\widetilde A\) are symmetric in \(z,y\), and
\[
A=(y-z)^m\widetilde A,\qquad Q(s,s)=-D(s,W).
\tag{6}
\]
We write \(\widetilde A_0=\widetilde A(s,s)\) and use \(\widetilde A_z\) without displayed arguments for its coefficient derivative at \(z=y=s\).

## Complete collision equation

For paired centers \(x=(x_1,\ldots,x_q)\), let \(U_r=[q]\setminus\{r\}\). The complete leading equation of an actual cycle is
\[
0=C(x)^2I_q\left(\frac{\alpha(x,y)}{C(x)}\right)
+\sum_{r=1}^q C(x_{U_r},y)^2 I_{U_r}
\left(\frac{j_{x_r}\alpha(x_{U_r})}{C(x_{U_r},y)}\right).
\tag{7}
\]
The actual exterior coefficient is the right side times \(-2^q(-1)^{q(q-1)/2}\). This includes the balanced assignments and every assignment that takes \(y\) in \(C\) while omitting one pair. Assignments with a doubled \(C\)-pair cannot reach the leading pair coefficient.

Set \(x_1=s+\delta/2\), \(x_2=s-\delta/2\), and \((x_3,\ldots,x_q)=W\). The two summands of (7) omitting \(x_1\) or \(x_2\) have sum
\[
P_{12}=
\left[(A\partial_z-A_z)H\right]_{z=s-\delta/2,t=s+\delta/2}
+\left[(A\partial_z-A_z)H\right]_{z=s+\delta/2,t=s-\delta/2}.
\tag{8}
\]
Indeed, the matching decomposition and the commutator
\[
[I_W,\partial_z\log K]
=\sum_{w\in W}\frac{m}{(z-w)^2}I_{W\setminus w}
\]
give \(K^2I_{\{z\}\cup W}(H/K)=(A\partial_z-A_z)H\). Let \(E_j=[\delta^j]P_{12}\). Every other summand of (7) has order at least \(\delta^{m-1}\): its \(C\)-factor has order \(m\), its source factor is alternating and has order at least one, and the matching operator lowers normal order by at most two. Therefore
\[
E_j=0\qquad(j<m-1).
\tag{9}
\]
This statement is first made at generic \(s,W,y\). It imposes no vanishing on \(E_{m-1}\) by itself.

For use at precisely that first mixed order, put
\[
\begin{gathered}
J(s;W,y)=j_s\alpha(W,y),\qquad
\kappa=m(3-m),\\
B_r(s,W)=j_sj_r\alpha(W\setminus r),\\
D_r(s,W,y)=\Delta_{W\setminus r,y}^{m}
\prod_{v\in(W\setminus r,y)}(v-s)^{2m}
\qquad(r\in W).
\end{gathered}
\]
In \(B_r\), the notation \(j_r\) means the first jet at the center \(r\), and the two degree-minus-two contractions commute. The \(\delta^{m-1}\) coefficient of the full equation (7) is exactly
\[
\boxed{
0=E_{m-1}+\kappa\left\{
D^2I_W(J/D)
+\sum_{r\in W}D_r^2I_{W\setminus r}(B_r/D_r)
\right\}.
}
\tag{10}
\]
To check its normalization, \(C(x)=-\delta^mD+O(\delta^{m+2})\) and \(\alpha(x_1,x_2,W,y)=-\delta J+O(\delta^3)\). The gauged input starts as \(\delta^{1-m}J/D\). The indicial coefficient is \(2m-(1-m)(-m)=\kappa\). The same calculation applies to each omitted \(r\in W\), with \(j_r\alpha(x_1,x_2,W\setminus r)=-\delta B_r+O(\delta^3)\). Thus (10) retains every remaining occupancy and fixes its relative sign.

## Two adjacent coefficient formulas

Use the triple centroid and separation
\[
\xi=(z+2t)/3,\qquad \tau=t-z.
\]
Since \(H=\tau^2 B(z,t,t;W)\) with a symmetric triple quotient \(B\), its coefficient of \(\tau^3\) in these coordinates vanishes. The base dependency also kills the \(\tau^2\) coefficient, so \(H=O(\tau^4)\).

Suppose inductively, for an even integer \(k\ge4\), that
\[
H(z,t;W)=\tau^k h(\xi,W)+\tau^{k+1}g(\xi,W)
+\tau^{k+2}h_2(\xi,W)+\tau^{k+3}g_2(\xi,W)
+O(\tau^{k+4}).
\tag{11}
\]
Primes below differentiate the centroid argument, evaluated at \(\xi=s\). Expanding (8) gives the exact formulas
\[
E_k=(k-2)(A_z h-Ah'/3)-2(k+1)Ag,
\tag{12}
\]
\[
\begin{aligned}
E_{k+2}={}&\frac{k-6}{24}
\left(A_{zzz}h-A_{zz}h'+\frac13A_zh''-\frac1{27}Ah'''\right)\\
&+\frac{3-k}{4}
\left(A_{zz}g-\frac23A_zg'+\frac19Ag''\right)\\
&+k(A_zh_2-Ah_2'/3)-2(k+3)Ag_2.
\end{aligned}
\tag{13}
\]
All operators in these formulas are at \(z=s\), with \(y\) free. For a direct coefficient check, the two evaluations in (8) have \(\tau=\pm\delta\), \(\xi=s\pm\delta/6\), and \(z=s\mp\delta/2\), while \(\partial_z\tau=-1\) and \(\partial_z\xi=1/3\). A term \(\tau^k h\) contributes \((k-2)(A_zh-Ah'/3)\) in degree \(k\); a term \(\tau^{k+1}g\) contributes \(-2(k+1)Ag\). Expanding each two powers farther gives the first two lines of (13), and the next two source coefficients give its last line. Higher source coefficients cannot reach this degree. In particular, (13) includes all possible higher-germ terms.

## Even closure for one coefficient

We will repeatedly use the following consequence of the even rational-field theorem:
\[
\widetilde A_0 a=0,\quad \widetilde A_z a=0
\quad\Longrightarrow\quad a=0
\tag{14}
\]
for any rational \(a(s,W)\). Indeed, put \(R=a/D\) and \(b=m\sum_{w\in W}(s-w)^{-1}\). From (6),
\[
\widetilde A_0a=-D^2I_WR,
\qquad
\widetilde A_za=2b\widetilde A_0a+D^2I_W(bR).
\]
Thus the two zero identities give
\[
I_WR=0,\qquad
\sum_{w\in W}\frac{m}{(s-w)^2}I_{W\setminus w}R=0.
\]
Treating \(s\) as an additional differential variable gives
\[
I_{\{s\}\cup W}(2m)R
=\partial_s(I_WR)
+\sum_{w\in W}\frac{2m}{(s-w)^2}I_{W\setminus w}R=0.
\]
This operator has \(q-1\) variables, so its rational injectivity proves (14).

## Interior induction

Suppose \(k+2<m-1\), so both (12) and (13) vanish by (9). Put \(e=y-s\). Since \(A=e^m\widetilde A\), the coefficient of \(e^{m-1}\) in (12) is \(-m(k-2)\widetilde A_0h\). Hence
\[
\widetilde A_0h=0,
\qquad 2\widetilde A_zh+\widetilde A_0h'=0,
\tag{15}
\]
where the second identity is its derivative along \(z=y=s\). Define
\[
Z=\widetilde A_zh,\qquad G=\widetilde A_0g.
\]
The coefficient of \(e^m\) in (12), using symmetry \(\widetilde A_y=\widetilde A_z\), gives
\[
G=-\frac{(k-2)(3m-5)}{6(k+1)}Z.
\tag{16}
\]
Only the \(A_{zzz}\) and \(A_{zz}\) terms of (13) can reach \(e^{m-2}\); all other terms start at \(e^{m-1}\). After using (15), its coefficient is
\[
\frac{m(m-1)}{24}
\left((k-6)(7-m)Z+6(3-k)G\right).
\tag{17}
\]
Eliminating \(G\) between (16) and the vanishing of (17) leaves
\[
\frac{2\bigl((m+1)(k-4)(k-1)+8(m-5)\bigr)}{k+1}\,Z=0.
\tag{18}
\]
Its coefficient is nonzero for \(m\ge9\) and even \(k\ge4\). Equations (14)--(15) therefore give \(h=0\).

Now (12) becomes \(-2(k+1)A(s,y)g=0\) for every \(y\). Divide by \((y-s)^m\) and take the constant and linear coefficients at \(y=s\). They give \(\widetilde A_0g=0\) and \(\widetilde A_yg=\widetilde A_zg=0\), so (14) gives \(g=0\). The next two source orders have been removed.

Starting from \(H=O(\tau^4)\), iterate with \(k=4,6,\ldots,m-5\). This proves
\[
H(z,t)=O(\tau^{m-3}).
\tag{19}
\]
The endpoint \(k=m-3\) requires the full mixed equation (10); it is not covered by (9).

## Mixed endpoint

Set \(k=m-3\), and use expansion (11). Equation \(E_k=0\) still holds, so (15)--(16) remain valid. For the \(E_{k+2}=E_{m-1}\) part of (10), the coefficient of \(e^{m-2}\) is still (17), but it must be combined with the other terms of (10).

Because \(|W|\) is odd, moving \(y\) from the final to the first uncontracted source position gives
\[
J(s;W,y)=j_s\alpha(W,y)=-H(y,s).
\tag{20}
\]
At \(y=s+e\), one has \(\tau=-e\) and \(\xi=s+e/3\). The integer \(k=m-3\) is even, so
\[
J=-e^k\left(h+e(h'/3-g)+O(e^2)\right).
\]
Since \(\widetilde A_0=-D^2I_W\circ M_{D^{-1}}\), the balanced bracket in (10) is
\[
D^2I_W(J/D)
=e^k\widetilde A_0h
+e^{k+1}\widetilde A_0(h'/3-g)+O(e^{k+2}).
\tag{21}
\]
Its coefficient of \(e^{m-2}=e^{k+1}\) is \(-2Z/3-G\), by (15).

Every other omitted-pair bracket in (10) is \(O(e^{2m})\). In fact, \(D_r\) contains exactly the factor \((y-s)^{2m}\) times a function regular and nonzero at generic \(y=s\), while \(B_r\) is independent of \(y\). The operator \(I_{W\setminus r}\) differentiates neither \(y\) nor \(s\), so
\[
D_r^2I_{W\setminus r}(B_r/D_r)=O(e^{2m}).
\tag{22}
\]
These terms are retained in (10); their orders show that they do not contribute to the particular coefficient now being extracted.

Combining (17), (21), and (22), the \(e^{m-2}\) coefficient of the actual mixed equation is
\[
0=\frac{m(m-1)}{24}
\left((k-6)(7-m)Z+6(3-k)G\right)
+m(3-m)(-2Z/3-G).
\tag{23}
\]
Insert (16) and \(k=m-3\). The complete coefficient factors as
\[
0=\frac{m(m-3)(m-5)(m-7)}{12}\,Z.
\tag{24}
\]
It is nonzero in the stated range. Thus (14)--(15) give \(h=0\). Equation \(E_k=0\) then gives \(g=0\) by the same constant-and-linear \(y\)-coefficient argument used in the interior induction. We obtain
\[
H(z,t)=O((t-z)^{m-1}).
\tag{25}
\]
The sign in (20) and the minus sign in \(\widetilde A_0=-D^2I_WM_{D^{-1}}\) are both necessary for (23)--(24).

Apply (25) to each uncontracted source coordinate. The polynomial \(j_t\alpha(U)\) is divisible by each distinct irreducible factor \((t-u_i)^{m-1}\), so it is divisible by their product. This proves (2).

## Scope and remaining image problem

For an incoming \(\alpha=C\wedge v\), put \(f=C(U,t)\). Its jet is
\[
j_t\alpha(U)=fv'(t)-\partial_tf\,v(t),
\qquad
F(U,t)=v'(t)-m\sum_{u\in U}(t-u)^{-1}v(t).
\tag{26}
\]
It has exactly the kind of distinguished-point poles allowed by (2). The proof never sets these nonzero incoming jets to zero.

The result is about the first jet. For large \(m\), it must not be rephrased as a full triple-collision order bound for \(\alpha\). The restriction of the symmetric triple quotient to \((z,t,t)\) does not detect its factors of \(\Delta_3^2\); such terms are invisible to this first jet. The base theorem's total-order-five statement remains valid, but no general total-order-\((m-2)\) or total-order-\(m\) claim follows here.

The range \(m\ge9\) uses the base theorem. At \(m=7\), its initial \(m-7\) coefficient vanishes, and at \(m=5\) its initial fourth row is already mixed. This source makes no extension to those exponents.

What remains for the full incoming pole target is divisibility by \(\Delta_{q-1}(U)^m\), or equivalently absence of poles of \(F\) when two uncontracted coordinates collide. Even the full incoming divisibility must still be combined with the actual cycle equations: the [physical-lift obstruction](laughlin-next-boundary-image.md) shows that polynomial jet integrability alone does not force the one-polynomial expression in (26). No incoming-image equality, next-boundary exactness, or new RC parameter is claimed.
