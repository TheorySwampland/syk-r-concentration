# Review of the Laughlin double-triple physical obstruction

Date: 2026-10-08. Reviewer: `/root/ballot_generic_multiplier`. Verdict: **PASS**, with no required correction.

The reviewer read the complete [contributor source](laughlin-double-triple-physical-obstruction-contributor.md), including all twenty-eight equations, and independently verified its frozen SHA-256:

`e8b2b974a790bc7341af958daacdc26980d6b1d3bff8e4b2f59a1c4e0ebc243d`.

The source is self-contained for the claimed obstruction. The review checks the actual exterior-source realization, all orientation and jet conventions, the outgoing restriction, and its precise logical scope. The existing symbolic verification of the arbitrary-$B$ identity was not replayed. Its pole decomposition was checked analytically below. No script, parameter scan, rank experiment, or certificate replay was used.

## Occupancy and normalization

Since $m$ is odd, $C=\Delta_3^m$ is alternating, and its separate degree is $2m$, so it belongs to $\Lambda^3\mathbb C[z]_{\le2m}$. The source in the construction is an actual four-form in the same space.

The first pair is ordered as $(t+\theta,t-\theta)$, whose increasing-index bracket is $-2\theta$. Therefore dividing by $-2\theta$ in equation (2) is the correct first-jet convention. The two pair differences multiply to $4\eta\theta$, consistent with equation (3) and $B=j_sj_t\alpha$.

An alternating polynomial in three deviations has minimum total degree three; its degree-three part is a scalar multiple of the ascending Vandermonde. This makes the bidegree-$(3,3)$ restriction in equation (4) well-defined, without any condition on the sums of the deviations.

If two $C$-slots occupy one triple, the corresponding internal factor has degree at least $m>3$, so it cannot contribute. A triple with no $C$-slot also vanishes by the stated source hypothesis. The surviving allocation is therefore one $C$-slot in each triple and the remaining slot at $y$. It has exactly nine shuffles. For selected positions $i,3+j,7$, their sign is

\[
(-1)^{(i-1)+(3+j-2)+(7-3)}=(-1)^{i+j}.
\]

Thus the double sum is the product of the two ordinary cofactor sums, with their complementary pairs retained in increasing order. In fact, for this $q=3$ allocation the triple-vanishing hypothesis is stronger than needed for occupancy: once neither triple may contain two $C$-slots, the one-one-one allocation is forced by counting. This harmless redundancy does not weaken the construction's claimed extra source condition.

For one cofactor sum, write $u_i=(a_j+a_k)/2$ and $d_i=a_k-a_j$, where $j<k$ are the complementary positions. The signed functionals on the degree-three terms are

\[
\sum_i(-1)^{i+1}d_i a_i^2=\Delta_3(a),\qquad
\sum_i(-1)^{i+1}d_i u_i^2=\frac{\Delta_3(a)}4,
\]
\[
\sum_i(-1)^{i+1}d_i a_i u_i=-\frac{\Delta_3(a)}2,\qquad
\sum_i(-1)^{i+1}d_i\frac{d_i^2}{4}=-\frac{3\Delta_3(a)}4.
\]

Taylor expansion therefore gives exactly

\[
\frac{\Delta_3(a)}8
\bigl(hA''-4h'A'+4h''A-6hJ\bigr).
\]

Applying this identity to both triples proves equation (7), including its factor $1/64$, both negative normal terms, and the positive coefficient $36$ of $fJ_{st}$. Higher even normal powers cannot enter because the pair difference already has degree one in its triple.

## Pole reduction

The logarithmic derivatives in equation (12) have the correct signs for $\delta=s-t$. Since at most two derivatives in each center act on $f$, division by $f$ produces poles of order at most two at $y=s,t$ and a finite limit at infinity. Thus the expression is determined by its double poles, simple residues, and constant part.

At $y=s$, write $f=(y-s)^mg$. The leading term of $f_{ss}/f$ is $m(m-1)/(y-s)^2$. Also

\[
\left.\frac{g_t}{g}\right|_{y=s}=-\frac{2m}{\delta},
\qquad
\left.\partial_t\frac{g_t}{g}\right|_{y=s}=-\frac{2m}{\delta^2}.
\]

Consequently its double-pole coefficient is exactly equation (9), and its vanishing gives the displayed equation for $6J_t$. Exchanging $s,t$ gives the equation for $6J_s$. The coefficient $m(m-1)$ is nonzero throughout the stated range, so both implications are equivalences on the distinct-point locus.

The constant and simple-pole coefficients in equation (11) can be checked by finite Laurent arithmetic, without rerunning the previous symbolic computation. Put

\[
U_s=B_{ss}-8m\delta^{-1}B_s+8m(2m-1)\delta^{-2}B,
\quad
U_t=B_{tt}+8m\delta^{-1}B_t+8m(2m-1)\delta^{-2}B.
\]

These are $6J_s,6J_t$. At infinity,

\[
\frac{f_{s^at^b}}{f}\longrightarrow
(-1)^b(m)_{\underline{a+b}}\delta^{-a-b}.
\]

The constant part excluding $36J_{st}$ is therefore

\[
\begin{aligned}
&\sum_{a,b=0}^2\binom2a\binom2b2^{a+b}(-1)^a
(m)_{\underline{a+b}}\delta^{-a-b}B_{s^{2-a}t^{2-b}}\\
&\quad-
\left(\partial_t^2+4m\delta^{-1}\partial_t+4m(m-1)\delta^{-2}\right)U_s\\
&\quad-
\left(\partial_s^2-4m\delta^{-1}\partial_s+4m(m-1)\delta^{-2}\right)U_t.
\end{aligned}
\]

Collecting derivative orders gives $Q_mB$ exactly as in equation (10): the coefficients of $B_{sstt}$, $\delta^{-1}(B_{stt}-B_{sst})$, $\delta^{-2}(B_{ss}+B_{tt})$, $\delta^{-2}B_{st}$, $\delta^{-3}(B_s-B_t)$, and $\delta^{-4}B$ are respectively

\[
-1,\quad 8m,\quad-8m(2m-1),\quad48m(m+1),
\quad16m(5m^2+5m-3),\quad-16m^2(7m^2+10m-3).
\]

For the residue at $y=s$, set $u=y-s$ and write

\[
a_b=\left.\frac{g_{t^b}}g\right|_{u=0},\quad
a'_b=\left.\partial_u\frac{g_{t^b}}g\right|_{u=0},\quad
h_b=\left.\frac{g_{st^b}}g\right|_{u=0},\quad
c_b=\binom2b2^b(-1)^b.
\]

Here the prime is a $u$-derivative, not a center derivative. The three needed values are

\[
\begin{aligned}
(a_0,a_1,a_2)&=\left(1,-\frac{2m}{\delta},\frac{2m(2m-1)}{\delta^2}\right),\\
(a'_0,a'_1,a'_2)&=\left(0,\frac m{\delta^2},-\frac{2m(2m-1)}{\delta^3}\right),\\
(h_0,h_1,h_2)&=\left(\frac m\delta,-\frac{m(2m-1)}{\delta^2},\frac{2m(m-1)(2m-1)}{\delta^3}\right).
\end{aligned}
\]

The residue before simplifying is

\[
\begin{aligned}
&4m\sum_{b=0}^2c_ba_bB_{st^{2-b}}
+4m(m-1)\sum_{b=0}^2c_ba'_bB_{t^{2-b}}\\
&\qquad-8m\sum_{b=0}^2c_bh_bB_{t^{2-b}}
-24m(J_t)_s+48m^2\delta^{-1}J_t.
\end{aligned}
\]

Substituting $6J_t=U_t$ cancels all higher derivatives and gives

\[
-\frac{16m^2(m-5)}{\delta^3}
\bigl[\delta B_t+(4m-2)B\bigr].
\]

Exchanging $s,t$ gives the other residue in equation (11), including its relative sign. Together with the double-pole and infinity checks, this verifies the complete rational identity analytically.

Since $m\ge9$, vanishing of the residues is equivalent to equation (14). Their sum gives $B_s+B_t=0$, and the remaining Euler equation gives $B=c\delta^{4m-2}$ with a constant $c$. Substitution into the already checked expressions for $J_s,J_t,Q_mB$ gives equation (16), hence the required mixed normal coefficient (17). Polynomiality extends all final identities from the distinct-point locus after denominators are cleared.

## Physical source

The Plücker relation $A-E+D=0$ and the three adjacent-transposition actions in equation (18) have the printed signs. They make $I=A^2+E^2+D^2$ and $J=(A+E)(E+D)(D-A)$ symmetric, whereas $\Delta_4=AED$ is alternating. Each matching product has degree one in every homogeneous spinor slot. Therefore both sources in equation (20) are alternating and have degree exactly $2m$ in every homogeneous slot. Dehomogenization has separate degree at most $2m$, so the construction belongs to the stated physical exterior space.

When any three source coordinates coalesce, every matching contains an internal bracket and hence has order at least one. Thus $I,J,\Delta_4$ have orders at least two, three, three respectively. Both expressions in (20) consequently have total order at least $2m$ along every such triple diagonal. All exponents are nonnegative in the stated range.

At the ordered two-pair configuration, direct bracket multiplication gives

\[
A=2Z,\qquad E=R+Z,\qquad D=R-Z,
\]
\[
I=2(R^2+3Z^2),\qquad
J=2R(R^2-9Z^2),\qquad
\Delta_4=2Z(R^2-Z^2).
\]

Since $4\eta\theta=2Z$, these establish both exact identities (23), with constants $c=2^{m-2}$ and $c/2$. The first expression begins as

\[
c\left[R^{2m-1}+(3m-19)R^{2m-3}Z^2\right]+O(Z^4).
\]

Its two pure normal coefficients are $-(2m-1)c\delta^{4m-4}$. Its mixed coefficient is

\[
c\bigl[(2m-1)(2m-2)+4(3m-19)\bigr]\delta^{4m-6}
=(4m^2+6m-74)c\delta^{4m-6}.
\]

The second expression starts as $(c/2)Z^2R^{2m-3}$, giving zero first three entries and mixed coefficient $2c\delta^{4m-6}$. This verifies every entry of (24).

Solving for the remaining mixed coefficient gives precisely the $\lambda$ in (25). In particular,

\[
4m^2+6m-74+2\lambda
=-\frac{2(m-1)(2m^3-18m^2-14m+15)}9,
\]

which verifies (26). Equation (11) then proves that the entire restriction $\mathcal R_C(\alpha_*;s,t,y)$ is zero as a polynomial, while its two-pair jet is the nonzero polynomial in (27).

## First jet and acceptance boundary

At the ordered single pair diagonal, $A=0$ and $E=D=Q=(t-u)(t-v)$. The first jet of $\Delta_4$ is $(v-u)Q^2$, while $I=2Q^2$ and $J=2Q^3$. The first jet of $\alpha_1$ vanishes because its Vandermonde factor is cubed. Therefore

\[
j_t\alpha_*(u,v)=2^{m-2}(v-u)Q^{2m-1},
\]

with the positive sign dictated by division by $-2\theta$. Taking the second pair jet gives $2^{m-2}(s-t)^{4m-2}$, so the physical source itself is nonzero. The first jet is divisible by $Q^{m-1}$ but, at a generic point of $u=v$ with $t\ne u$, has ordinary-pair order exactly one. Its separate degrees are $2m$ in $u,v$ and $4m-2$ in $t$, as stated.

The accepted conclusion is an actual physical obstruction to sufficiency of the single outgoing bidegree-$(3,3)$ restriction, even after adding cross divisibility and source triple order at least $2m$. It applies to every odd $m\ge9$ at $q=3$, hence also to the specified nontriangular subfamily. It neither proves nor assumes $C\wedge\alpha_*=0$. It supplies no cohomology class, no counterexample to RC, and no new generic RC range.

Two previously uninvolved contributors independently checked the occupancy/cofactor normalization and the physical invariant construction, respectively, after reading the whole frozen source. Both reported PASS. The reviewer separately read and checked the complete derivation, including the finite Laurent argument above. Only this review file was written.
