# The next terminal tail has an explicit repaired residual

Date: 2026-11-15. Status: the complete kernel with a square-null repair at a terminal star of size $c+1$, its explicit actual source and repair, and its exclusion after one further active edge are proved below, pending independent review. The unrestricted repair can leave the square-null subspace; no generic length-one injection is inferred.

The [entry](../ENTRY.md) was reread in full. The [next terminal quotient](next-terminal-repair.md), [actual square-null module](null-square-terminal-module.md), and [null-annihilated repair calculation](null-annihilator-mixed-repair.md) are accepted inputs. The calculation retains the entire old shortest-terminal source. No finite physical parameter instance or numerical rank is used.

## The actual free window and the source

Let $M=M_{s,2c}$ with $c\ge2$, set $d=s+c-1$, and put

$$
N_1=\operatorname{Ann}(z),\qquad N_2=\operatorname{Ann}(z^2),
\qquad l=h-1.
$$

Use distinct nonzero nodes and $f_i=x+t_i y$. The actual generator model of $N_2$ has $P\subset M_s$, $\dim P=s+1$, its codimension-one subspace $P'$, and the unique lift space $Q'\subset M_{s-1}$ with $z:Q'\simeq P'$. A further generator $q_*$ has $zq_*=2yp_0$.

The source degree $d$ and target degree $d+2=s+c+1$ both lie in the proved free $\mathbb C[x,y]$ window of $N_2$, which ends at degree $s+2c-1$. This is the reason for assuming $c\ge2$.

One may consequently calculate in the free generator cover

$$
\mathscr F=T\otimes P\ \oplus\ T\otimes Q'\ \oplus\ Tq_*;
\qquad T=\mathbb C[x,y],
$$

with the actual generator degrees and the degree-one operator $Z$ given by $ZP=0$, $ZQ'=P'$, $Zq_*=2yp_0$. It has $Z^2=0$, and agrees with $z$ on every degree used below. Localization in the following calculation means localization of this free cover, not of the finite body module, whose localization would be zero.

The complete source of terminal lengths zero and one is represented by

$$
q_j\in(N_2)_{d-1},\qquad \rho_j\in(N_1)_d,
\qquad b_j=zq_j,\qquad u_j=\rho_j-f_lq_j.
\tag{1}
$$

Its first-factor vector has coordinates $p_l^{(j)}=b_j$, $p_h^{(j)}=u_j$, and every earlier coordinate zero. Changing $q_j$ by an element of $(N_1)_{d-1}$ and changing $\rho_j$ by its $f_l$ multiple is the exact parameter redundancy. In particular the new input is $b_j$, while $\rho$ remains the full old source correction.

## Rational expression for a square-null repair

Let $D$ be the actual lower-bidiagonal matrix with diagonal $f_i$ and subdiagonal $z$. On the localized free cover, set $F_0=\operatorname{diag}(f_i)$ and let $S$ be the unit subdiagonal matrix. Since $Z^2=0$,

$$
\boxed{D^{-1}=F_0^{-1}-Z F_0^{-1}SF_0^{-1}.}
\tag{2}
$$

For a constant star vector $a$, its $i$th entry is the scalar operator

$$
(D^{-1}a)_i=\frac{a_i}{f_i}
-Z\frac{a_{i-1}}{f_if_{i-1}},
\qquad a_{-1}=0.
\tag{3}
$$

The top output of (1) is $y a\wedge Du$. Its unique rational repair is therefore

$$
\boxed{W=y(D^{-1}a)\wedge u.}
\tag{4}
$$

The wedge in (4) pairs scalar operators with body-valued entries; it does not multiply two body vectors. Written explicitly,

$$
W_{ij}=y\left[
\frac{a_i}{f_i}u_j-\frac{a_j}{f_j}u_i
-\frac{a_{i-1}}{f_if_{i-1}}zu_j
+\frac{a_{j-1}}{f_jf_{j-1}}zu_i\right].
\tag{5}
$$

The full root equation holds identically for this rational repair. Indeed, $zu=-f_lb$, so

$$
-z(DW)_{*,l}
=y a f_lb_l-y a_lDb,
\tag{6}
$$

which is exactly the retained root output of the length-one source. Thus a repair contained in $N_2$ exists exactly when (5) is polynomial in the actual free generator cover in degree $d$. This criterion keeps the root row and all old source corrections.

## A terminal star of size $c+1$

Assume $h\ge c+1$, put $b_0=h-c-1$, and take

$$
J=\{b_0,\ldots,l\},\qquad
I=J\setminus\{l\},\qquad
a_i\ne0\ (i\in J),\quad a_i=0\ (i\notin J).
$$

Write

$$
F=\prod_{i\in I}f_i,\qquad G=f_lF.
\tag{7}
$$

Choose arbitrary independent parameters $Q_i\in Q'$ for $i\in I$, and put $Q_i=0$ otherwise. Let $R_i=zQ_i\in P'$. Define

$$
\boxed{q_i=(F/f_i)Q_i\ (i\in I),\qquad q_i=0\ (i\notin I),}
\tag{8}
$$

and define the last-coordinate vector by the polynomial expression

$$
\boxed{u=-G D^{-1}Q.}
\tag{9}
$$

Explicitly, its possibly nonzero entries are

$$
\begin{aligned}
u_{b_0}&=-\frac{G}{f_{b_0}}Q_{b_0},\\
u_i&=-\frac{G}{f_i}Q_i+
\frac{G}{f_if_{i-1}}R_{i-1}
\quad(b_0<i<l),\\
u_l&=\frac{F}{f_{l-1}}R_{l-1}.
\end{aligned}
\tag{10}
$$

Every displayed denominator divides the numerator polynomial. The old source correction $\rho=u+f_lq$ is therefore

$$
\rho_{b_0}=0,\qquad
\rho_i=\frac{G}{f_if_{i-1}}R_{i-1}\ (b_0<i<l),
\qquad
\rho_l=\frac{F}{f_{l-1}}R_{l-1},
\tag{11}
$$

with every external entry zero. These entries lie in $N_1$. The literal identities are

$$
Du=-GQ,\qquad zu=-f_l b,
\qquad b_i=(F/f_i)R_i\ (i\in I),\quad b_i=0\text{ otherwise}.
\tag{12}
$$

The associated repair is

$$
\boxed{W=-yG(D^{-1}a)\wedge(D^{-1}Q).}
\tag{13}
$$

It is polynomial and lies in $\Lambda^2Y\otimes(N_2)_d$. To see polynomiality, expand (2). Each term contains at most three denominator factors from the active set $J$, all of which divide $G$. A repeated factor can occur only for adjacent indices, from the two terms containing the same $a_iR_i/(f_i^2f_{i+1})$; those terms cancel with opposite signs by skewness. Entries outside $J\times J$ vanish. Thus (13) is a literal actual repair, not only a rational one. Equations (6) and (12) include the complete root equation.

The map from $(Q_i)_{i\in I}$ to the actual source is injective: its initial coefficients $b_i=(F/f_i)zQ_i$ are independent in the free binary window, and $z:Q'\to P'$ is injective. We obtain an actual full mixed-kernel subspace of dimension

$$
\boxed{c\dim Q'=cs.}
\tag{14}
$$

This kernel exists for every choice of the nonzero active star weights and every distinct nonzero node choice at this specialization.

## Completeness among square-null repairs

Suppose a source (1) has a repair in $N_2$ at the same star specialization. Project (5) to the free quotient by $N_1$. Every term containing $z$ disappears. At an active node $i\in I$, the pole at $f_i$ in the $(i,j)$ entry, $j\ne i$, forces

$$
f_i\mid q_j\bmod N_1.
\tag{15}
$$

Here $f_i$ is coprime to $f_l,y,f_j$, and its coefficient $a_i$ is nonzero. In the quotient generator cover, a coefficient of $Q'$ in $q_j$ has degree $c-1$, while a coefficient of $q_*$ has degree $c-2$.

For $j\notin I$, condition (15) imposes all $c$ distinct factors of $F$, so $q_j=0$ modulo $N_1$. For $j\in I$, it imposes $F/f_j$, of degree $c-1$. Consequently the $q_*$ coefficient is zero, and the $Q'$ coefficient is exactly as in (8), with $Q_j$ constant in $Q'$. Use the source redundancy to choose precisely those lifts.

Subtract the solution (8)--(13) with those parameters. The difference is an old shortest-terminal source, and its repair lies in $N_1$: the quotient of (5) by $N_1$ is already fixed by the common $q$ data. The exact null-annihilated repair criterion forces each remaining old coefficient to be divisible by the active node product omitting at most its own node. There are $c+1$ active nodes, so the required degree is at least $c$, while the coefficient degree is $c-1$. The difference is therefore zero.

Thus (14) is the complete mixed kernel subject to the repair lying in $N_2$, with the old shortest-terminal image fully included. It is not asserted to be the complete unrestricted kernel at this star.

## One further active edge excludes this constrained kernel

More generally, take a terminal star with $k\ge c+2$ nonzero active coefficients, still including $a_l$. The same high-quotient pole condition forces each $q_j$ coefficient to contain at least $k-2\ge c$ distinct node factors. This exceeds both possible coefficient degrees $c-1,c-2$, so all new parameters vanish modulo $N_1$. The old source then vanishes by the null-annihilated repair criterion.

Therefore

$$
\boxed{\text{For }k\ge c+2,\text{ no nonzero length-}\le1
\text{ mixed-kernel source has its repair in }N_2.}
\tag{16}
$$

Equation (16) does not prove the unrestricted mixed map injective. A moving source may use a repair outside $\operatorname{Ann}(z^2)$, and the independent shifted-defect calculation shows why that possibility is substantive.

## The exact next normal and its square-null repair test

Assume $h\ge c+2$ and let $n=b_0-1$ be the next edge. Vary the actual star by $a(\epsilon)=a+\epsilon e_n$. For a leading source (8)--(12), retain arbitrary old two-layer source corrections $q^{(1)},\rho^{(1)}$, with

$$
b^{(1)}=zq^{(1)},\qquad
u^{(1)}=\rho^{(1)}-f_lq^{(1)}.
$$

Because the leading source has $Du^{(0)}=-GQ$ and $b_l^{(0)}=0$, its bare new-edge output is exactly

$$
\boxed{H_{\mathrm{new}}(Q)=(-yG\,e_n\wedge Q,\ 0).}
\tag{17}
$$

The actual corrected first normal vanishes precisely when there exist such arbitrary old source corrections and an unrestricted $W^{(1)}\in\Lambda^2Y\otimes M_d$ satisfying

$$
\boxed{
\begin{aligned}
D W^{(1)}D^{\mathsf T}
&=y a\wedge Du^{(1)}-yG e_n\wedge Q,\\
-z(DW^{(1)})_{*,l}
&=y a f_lb_l^{(1)}-y a_lDb^{(1)}.
\end{aligned}}
\tag{18}
$$

Thus (18), rather than the nonvanishing of (17), is the full-image test. It includes every old length-zero and length-one source correction and the entire exterior-square repair.

This corrected normal is injective if its repair is required to remain in $N_2$. Indeed, in that case (4) differentiates in the free generator cover. After projecting to the quotient by $N_1$, its $(n,j)$ entry for $j\in I$ is

$$
\boxed{
\overline W^{(1)}_{nj}
=y f_l\frac{a_j}{f_j}\overline q^{(1)}_n
-y f_l\frac{1}{f_n}\overline q^{(0)}_j,
\qquad
\overline q^{(0)}_j=(F/f_j)Q_j.
}
\tag{19}
$$

The first term is regular at $f_n$, independently of the chosen old correction. Polynomiality of the second therefore forces $f_n\mid(F/f_j)Q_j$. The forms are pairwise coprime and $Q_j$ is a constant generator vector, so $Q_j=0$ for every $j\in I$. This proves injectivity of the corrected normal with square-null repair, including the full old two-layer image in that test.

It does not prove injectivity of the unrestricted normal (18). A nonzero vector in its kernel must have $z^2W^{(1)}\ne0$; determining the actual possible higher-null repair is the remaining question. The explicit [first square-null relation](null-square-first-relation.md) supplies its first body boundary with all lower-layer corrections, but no rank is inferred from that relation alone.

## Why the earlier first-relation row theorem does not close this normal

Write $m=s+c$ and $P^{(1)}=DW^{(1)}$. Applying $z^2$ to the top equation of (18) gives homogeneous rows for

$$
R_{ij}=z^2P^{(1)}_{ij}\in M_{m+2}.
\tag{20}
$$

Applying $z$ to the root equation gives $R_{i,l}=0$. The initial closed auxiliary square of the normal retains rows of length $c+1$. Even for a row whose two endpoints are already available, the last potentially nonzero entry therefore lies in $N_1\cap M_{s+c+2}$ and is annihilated by a product of $c$ node forms with target $N_1\cap M_{s+2c+2}$.

This is one body degree higher than the [first-relation leakage-row theorem](first-relation-leakage-row.md). Its actual endpoint map is

$$
\boxed{
G:(\mathcal C_{2c,s})_{c+2}
\longrightarrow(\mathcal C_{2c,s})_{2c+2},
\qquad \deg G=c.
}
\tag{21}
$$

The target is the second relation degree. The earlier condition $(c-1)(s-1)\ge3$ concerns target degree $2c+1$ and does not apply to (21). For $c\ge2$, the exact source and target dimensions of (21) are $(c+3)(s+1)$ and $(2c+1)\max(s-1,0)$. Thus injectivity of this endpoint map requires

$$
\boxed{(c-2)s\ge3c+4.}
\tag{22}
$$

Inequality (22) alone is only necessary. The [second-relation cyclic theorem](second-relation-cyclic-rank.md) now supplies actual injective witnesses, and hence generic distinct-node injection, in its stated arithmetic range. Clean sufficient subranges include $c\ge7,s\ge5$ and $c\ge5,s\ge7$, together with $c=4,s\ge9$ and $c=3,s\ge13$. The same injective product kills the entire shifted row by right-to-left descent: each successive endpoint is killed by a prefix product dividing $G$. The exceptional cyclic witness patterns in that theorem are not asserted generic failures. Outside its proved range, nonzero endpoint annihilators still need actual intermediate lifts to produce a complete row.

There is a separate matrix-level obstruction to using only homogeneous rows. The [second-leakage construction](second-leakage-tail-obstruction.md) provides actual nonzero skew matrices

$$
Q=z^2W^{(1)},\qquad DQD^{\mathsf T}=0,\qquad DQe_l=0,
$$

supported in one terminal row and column, of dimension at least $\max(0,(h-1)(s+1)-r_3)$, with the exact $r_3$ given there. This obstruction occurs inside a physical range satisfying the earlier first-relation condition: for the uniform family $c=2$, $s\ge4$, $h\ge3s$, that lower bound is at least

$$
\frac{s(s+1)}2-4>0.
\tag{23}
$$

These are genuine lifted repair outputs in the necessary annihilator spaces. They are not asserted to belong to the special inhomogeneous image in (18). Consequently (23) does not give a kernel of the actual corrected normal. It shows that the required implication cannot discard that inhomogeneous source condition, even where the unshifted first-relation row theorem vanishes. More generally, the same all-label construction is nonzero whenever $(h-1)(s+1)>r_3$, including sufficiently large physical $h$ for labels in the new shifted-row vanishing range. Its upper leakage rows can already vanish while a lower-row single-factor defect remains. Thus the new product theorem closes a genuine row obstruction, but does not by itself recover a square-null skew repair or upgrade the conditional normal (19).

## Remaining unrestricted normal

The subspace (8)--(13) supplies a concrete $cs$-dimensional residual at the $(c+1)$-tail, with all its lower-layer corrections and its full actual repair. The next actual normal is exactly (18); equation (19) removes its kernel whenever the correction stays square-null. The unresolved step is the same normal with unrestricted repairs and any other old kernel retained.

When $h=c+1$, the displayed tail is the full star and (14) is a genuine uniform kernel lower bound for that actual chain. It does not give a generic full-net or RC counterexample. In the physical range $h\ge s+2c-1$ with $c\ge2$, the equality $h=c+1$ permits a nonzero $cs$ residual only outside that range; the allowed boundary $c=2,s=0$ has $cs=0$.
