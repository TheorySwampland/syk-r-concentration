# Full spin-body module decomposition

Date: 2026-10-28. Status: the full Howe decomposition, actual generator/relation presentation, grading, and critical-degree extraction below are proved. Independent review pending. No incidence or residual eta calculation is included.

The unit [entry](../ENTRY.md) was reread in full. Let $q=2h+1$, $r=h+1$, let E be symplectic of dimension $2r$, let $H=\mathbb C^2$, and put $Z=E\otimes H$. The body is $Z\oplus\mathbb Cz$. The polynomial ring is $S=\operatorname{Sym}(\operatorname{Sym}^2H)$, whose three variables act by actual exterior multiplication and have physical exterior degree two.

## Actual quadratic action and convention

Choose a symplectic basis $e_i,f_i$ of E and a basis $u,v$ of H. Write

$$
B_+=\sum_{i=1}^r(e_i\otimes u)\wedge(f_i\otimes u),\qquad
B_-=\sum_{i=1}^r(e_i\otimes v)\wedge(f_i\otimes v),
$$

$$
B_0=\frac12\sum_{i=1}^r
\bigl((e_i\otimes u)\wedge(f_i\otimes v)
+(e_i\otimes v)\wedge(f_i\otimes u)\bigr).
\tag{1}
$$

Thus $S=\mathbb C[x_+,x_0,x_-]$ acts by $x_\bullet\mapsto B_\bullet\wedge-$. The SL2 lowering operator sends $x_+\mapsto2x_0$, $x_0\mapsto x_-$, $x_-\mapsto0$, and the discriminant convention is $\Delta=x_0^2-x_+x_-$.

The three algebraic symplectic contractions, these three wedge operators, and the natural H linear operators form the commuting $\mathfrak{sp}_4$ action. Its Levi $\mathfrak{gl}_2$ diagonal is

$$
(N_u-r,\ N_v-r).
\tag{2}
$$

Consequently the natural GL2 action on the exterior algebra is $\det^r$ times the Levi action of $\mathfrak{sp}_4$. This twist is essential for physical grading. No positivity assertion is used.

The external input is symplectic skew Howe duality, in the precise complement-partition form of Howe–Lavička–Lee–Souček, [Proposition 3.2 and Definition 3.1](https://arxiv.org/pdf/1611.08473). The complementary diagram is obtained by conjugating and then reversing the complement in the rectangle. The grading and S-module consequences below fix its specialization to the present actual wedge action.

## Every primitive channel

For integers $a,b\ge0$ with $a+b\le r$, put

$$
\lambda_{a,b}=(2^a,1^b),\qquad
s=r-a-b,\qquad
\nu_{a,b}=(r-a,r-a-b)=(s+b,s).
\tag{3}
$$

Partitions label symplectic highest weights. The corresponding Sp4 Dynkin labels are $(b,s)$.

The full decomposition is

$$
\boxed{
\Lambda Z
=\bigoplus_{\substack{a,b\ge0\\a+b\le r}}
V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{a,b},\qquad
M_{a,b}\cong V_{\operatorname{Sp}_4}(s+b,s).}
\tag{4}
$$

The natural GL2 grading on the last factor includes the twist in (2). This is the decomposition of the entire exterior algebra, not only its Sp(E) invariants.

The simultaneous contraction kernel supplies precisely the minimal S-generators. In channel $(a,b)$ it is

$$
\det^a\operatorname{Sym}^bH
\quad\text{in exterior degree}\quad
g_{a,b}=2a+b.
\tag{5}
$$

An actual highest vector is

$$
\xi_{a,b}
=\bigwedge_{i=1}^{a}
\bigl((e_i\otimes u)\wedge(e_i\otimes v)\bigr)
\wedge
\bigwedge_{i=a+1}^{a+b}(e_i\otimes u).
\tag{6}
$$

It has Sp(E) highest weight $(2^a,1^b)$ and natural GL2 highest weight $(a+b,a)$. Its contraction by each of the three symplectic contraction operators is zero.

The channel is generated from (5) by S. Its top and its entire S-socle are

$$
\det^{\,2r-a-b}\operatorname{Sym}^bH
\quad\text{in exterior degree}\quad
4r-2a-b.
\tag{7}
$$

Thus the relative S degrees run from zero to $2s+b$. The top degree is the exterior complement of the bottom degree, and the generator and socle dimensions are both $b+1$.

## Exact relation channel

Give S its ordinary polynomial grading, so each variable has S degree one and exterior degree two. In the following presentation the bottom generator has relative S degree zero. The exact module is

$$
\boxed{
M_{a,b}\cong
\operatorname{coker}\left[
S(-s-1)\otimes\det^a\operatorname{Sym}^{b+2s+2}H
\ \longrightarrow\
S\otimes\det^a\operatorname{Sym}^{b}H
\right].}
\tag{8}
$$

The arrow is the unique Cartan relation embedding, with highest relation

$$
\boxed{x_+^{s+1}\xi_{a,b}=0.}
\tag{9}
$$

This is literal exterior vanishing: the occupied u sites in (6) leave exactly s unused symplectic pairs, so a product of $s+1$ copies of $B_+$ is zero. Its SL2 orbit has highest weight $b+2s+2$ and physical degree $2a+b+2s+2$. All relation components are determined by applying the actual SL2 lowering derivation to (9).

For completeness, there are no further minimal relation channels hidden in (8). The generalized parabolic module with bottom Levi type $\det^{-(s+b)}\operatorname{Sym}^bH$ is free over the abelian positive nilradical $\operatorname{Sym}^2H$. The Levi simple-root integrability is already imposed by the finite module $\operatorname{Sym}^bH$. The remaining simple-root relation is the $(s+1)$st power of the $2\epsilon_1$ raising root on its Levi-highest vector, namely (9). The usual highest-weight quotient by these two simple-root integrability relations is the finite irreducible Sp4 module of weight $(s+b,s)$. This identifies the entire quotient with (4), rather than merely producing some exterior relations.

The higher relation dependencies are retained by the minimal resolution derived in [the all-channel Tor note](spin-body-tor.md). Equation (8) is its actual generator/relation presentation, not a claim that the relation module is free.

The invariant channel is $a=b=0$, $s=r$. It is the scalar apolar algebra of $Q^r$, where Q is the invariant quadratic in the dual variables. With ordinary differential pairing and variables $y_+,y_0,y_-$ dual to those in (1),

$$
Q=y_0^2-4y_+y_-,\qquad
\Delta=x_0^2-x_+x_-.
\tag{9a}
$$

The factor four distinguishes the dual quadratic from the quadratic in S; identifying them requires the invariant pairing rather than the coordinatewise identification. The invariant body relation has harmonic degree $r+1$, distinct from the accepted harmonic degree $h=r-1$ of the separate scalar Pfaffian ideal. For $b>0$, the body channel has $b+1$ generators and is not a scalar apolar quotient.

## Full graded character

Let $\chi_m(z)=z^m+z^{m-2}+\cdots+z^{-m}$ be the SL2 character. Let t record relative S degree, and retain the exterior shift $2a+b$ separately. The type-C2 Weyl character formula, grouped into its four Levi pairs, gives

$$
\boxed{
\operatorname{ch}_{\mathrm{SL}_2}M_{a,b}(t,z)
=
\frac{
\chi_b(z)
-t^{s+1}\chi_{b+2s+2}(z)
+t^{s+b+2}\chi_{b+2s+2}(z)
-t^{2s+b+3}\chi_b(z)}
{(1-tz^2)(1-t)(1-tz^{-2})}.}
\tag{10}
$$

The expression is a finite polynomial. Its degree-$d$ coefficient has physical exterior degree $2a+b+2d$. The natural GL2 determinant weights are fixed by that physical degree and the SL2 highest weight.

In particular

$$
\boxed{
\dim M_{a,b}
=\frac{(b+1)(s+1)(s+b+2)(2s+b+3)}6,}
\tag{11}
$$

and

$$
\operatorname{Hilb}M_{a,b}(t)
=
\frac{(b+1)-(b+2s+3)t^{s+1}
+(b+2s+3)t^{s+b+2}
-(b+1)t^{2s+b+3}}{(1-t)^3}.
\tag{12}
$$

Equations (4), (8), and (10) specify every Sp(E) channel, its actual S action, and every graded SL2 multiplicity. There is no truncation to a scalar or invariant component.

## The critical body degree

At physical exterior degree $2r-k$, the $(a,b)$ channel has relative S degree

$$
\boxed{d=s+\frac{b-k}{2}.}
\tag{13}
$$

It is absent unless $b\equiv k\pmod2$ and $d\ge0$. For $k\ge0$, one always has $d<s+b+2$, so only the first relation channel can enter (10). Consequently the complete graded component is the exact short sequence

$$
\boxed{
0\longrightarrow
S_{d-s-1}\otimes\det^a\operatorname{Sym}^{b+2s+2}H
\longrightarrow
S_d\otimes\det^a\operatorname{Sym}^{b}H
\longrightarrow M_{a,b}[d]
\longrightarrow0.}
\tag{14}
$$

Negative S degrees mean zero. Exactness on the left follows either from the first syzygy shift in the companion resolution or directly from (8) and the character (10), since the later Weyl terms have not yet entered.

The first relation appears exactly when $b\ge k+2$, and its polynomial degree is

$$
d-s-1=\frac{b-k-2}{2}.
\tag{15}
$$

Thus all channels with $b\le k$ are free in this particular graded component, while the other channels retain their explicit Cartan relation. The critical component dimension in an allowed channel is

$$
\boxed{
\dim M_{a,b}[d]
=(b+1)\binom{d+2}{2}
-(b+2s+3)\binom{d-s+1}{2},}
\tag{16}
$$

where a binomial term arising from a negative S degree is zero. This is a channel multiplicity, to be tensored with the full $V_{\operatorname{Sp}(E)}(2^a,1^b)$ in (4).

Finally the spectator z is S-trivial and gives the complete body decomposition

$$
\boxed{
\Lambda(Z\oplus\mathbb Cz)=\Lambda Z\oplus z\,\Lambda Z.}
\tag{17}
$$

At degree $2r-k$, the second summand uses (13)–(16) with k replaced by $k+1$. Its primitive-channel parity is therefore opposite to the first summand. This retains every body component at the requested degree.

No finite parameter instance, numerical rank certificate, positivity hypothesis, RESULT edit, or commit was used.
