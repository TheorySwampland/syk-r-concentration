# Laughlin next-boundary triple germ

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy`, with the collision calculation developed by `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy/u_collision_audit` and independently checked by the author. Status: complete analytic derivation, awaiting complete contributor read and separate whole-source review. No parameter scan, rank experiment, certificate replay, aggregate edit, or commit was used. The Markdown style skill is applied.

Let \(q\ge3\) be odd, let \(m\ge9\) be odd and nontriangular, and put
\[
d=m(q-1),\qquad V=\operatorname{Sym}^d\mathbb C^2,
\qquad C=\Delta_q^m\in\Lambda^qV.
\tag{1}
\]
Nontriangular means \(2m\ne c(c+1)\) for every integer \(c\ge0\). We use the increasing Slater convention, with \(\Delta_n(z)=\prod_{i<j}(z_j-z_i)\).

**Proposition.** If \(\alpha\in\Lambda^{q+1}V\) is an actual cycle, \(C\wedge\alpha=0\), then its total-degree-three term at every generic triple collision vanishes. In fact, its total degree in the triple displacements is at least five.

Equivalently, put \(W=(w_1,\ldots,w_{q-2})\) and define the polynomial
\[
B(z,a,b;W)
=\frac{\alpha(z,W,a,b)}{(a-z)(b-z)(b-a)}.
\tag{2}
\]
Then
\[
B(s,s,s;W)=0.
\tag{3}
\]
Alternation of \(\alpha\) makes \(B\) symmetric in its three displayed variables. The conclusion propagates to every choice of three source positions by alternation. In particular, for the first jet \(j_t\alpha(U)\), with \(|U|=q-1\),
\[
\prod_{u\in U}(t-u)^4\ \bigm|\ j_t\alpha(U).
\tag{4}
\]
This is a necessary condition on actual cycles. It does not classify the cycle-jet image, prove next-boundary exactness, or establish the stronger incoming divisibility with exponent \(m-1\).

## Operator and complete leading equation

For a finite set \(S\), let
\[
I_S(g)=\sum_M g^{|M|}
\prod_{\{i,j\}\in M}(x_i-x_j)^{-2}
\prod_{i\in S\setminus\bigcup M}\partial_i,
\qquad I_\varnothing=1,
\tag{5}
\]
where \(M\) ranges over disjoint matchings and every displayed derivative acts on the input to its right. Throughout the proof \(g=2m\).

We use the even rational-field lemma from the accepted [higher-degree first-jet source](laughlin-higher-degree-first-jet-quotient.md): if \(g\ne c(c+1)\) for \(c\ge0\), then \(I_{2a}(g)\) is injective on the full rational field in its \(2a\) variables. The statement allows an arbitrary characteristic-zero constant field. Its proof takes a generic pair valuation \(r\in\mathbb Z\); the leading coefficient is \(\{g-r(r-1)\}I_{2a-2}h\), and induction applies over the field obtained by adjoining the pair center. No symmetry or restriction on other pole divisors is required.

Write
\[
R_y(x)=\frac{\alpha(x,y)}{C(x)},\qquad
H_r(x_{U_r},x_r)=j_{x_r}\alpha(x_{U_r}),\qquad
U_r=[q]\setminus\{r\},
\]
where
\[
j_t\alpha(Z)=\lim_{\eta\to0}
\frac{\alpha(Z,t+\eta,t-\eta)}{-2\eta}.
\]
The complete leading equation from the actual paired shuffle, multiplied by \(C(x)^2\), is
\[
0=C(x)^2I_q\left(\frac{\alpha(x,y)}{C(x)}\right)
+\sum_{r=1}^q C(x_{U_r},y)^2
I_{U_r}\left(\frac{H_r(x_{U_r},x_r)}{C(x_{U_r},y)}\right).
\tag{6}
\]
The actual exterior coefficient equals the right side of (6) times \(-2^q(-1)^{q(q-1)/2}\). The first summand corresponds to one \(C\)-variable from every pair. The other summands take \(y\) in \(C\), omit one pair from \(C\), and take one variable from every remaining pair. Thus all unbalanced assignments are retained. Terms with a doubled \(C\)-pair cannot reach the leading pair coefficient because \(m\ge5\). Equation (6) is the complete leading equation, not a scalar condition imposed on a quotient with incoming terms removed.

## Collision of two pair centers

Set
\[
x_1=s+\delta/2,\qquad x_2=s-\delta/2,
\qquad (x_3,\ldots,x_q)=W.
\]
For the two omitted-pair summands \(r=1,2\), define
\[
K(z,y)=C(z,W,y),\qquad
H(z,t)=j_t\alpha(z,W),\qquad
A(z,y)=K(z,y)^2\,I_W\circ M_{K(z,y)^{-1}}.
\tag{7}
\]
Here \(M_h\) denotes multiplication by \(h\). The operator \(A\) differentiates only the \(W\)-variables. A subscript \(z\) or \(y\) on \(A\) differentiates its operator coefficients and never an eventual input.

The matching decomposition and commutator give
\[
I_{\{z\}\cup W}
=I_W\partial_z+
\sum_{w\in W}\frac{2m}{(z-w)^2}I_{W\setminus w},
\qquad
[I_W,\partial_z\log K]
=\sum_{w\in W}\frac{m}{(z-w)^2}I_{W\setminus w}.
\tag{8}
\]
For the commutator, \(\partial_z\log K\) is a sum of single-\(w\) functions and a function of \(z,y\); two distinct \(W\)-derivatives of it vanish. These identities show that
\[
K^2 I_{\{z\}\cup W}(H/K)
=(A\partial_z-A_z)H.
\tag{9}
\]
Consequently the sum of precisely the \(r=1,2\) terms of (6) is
\[
P_{12}
=\left[(A\partial_z-A_z)H\right]_{z=x_2,t=x_1}
+\left[(A\partial_z-A_z)H\right]_{z=x_1,t=x_2}.
\tag{10}
\]

Every other term of (6) has \(\delta\)-valuation at least \(m-1\). To see this before any pole cancellation, put
\[
D(s,W)=\Delta_W^m\prod_{w\in W}(w-s)^{2m}.
\]
Then \(C(x)=-\delta^mD+O(\delta^{m+2})\), whereas \(\alpha(x,y)=O(\delta)\). The normalized input of the first summand of (6) has valuation at least \(1-m\), and its matching operator lowers normal valuation by at most two. Multiplying by \(C(x)^2\) therefore gives order at least \(m-1\). For an omitted index \(r\in W\), both colliding centers remain in \(C(x_{U_r},y)\), which has order \(m\), while \(H_r\) remains alternating in them and has order at least one. The same bound applies. These statements are made first at generic \(s,W,y\), so all other coefficient denominators are regular in \(\delta\).

It follows from (6) that
\[
E_4:=[\delta^4]P_{12}=0\qquad(m\ge7).
\tag{11}
\]
In particular, no balanced or omitted-index-in-\(W\) term has been silently dropped at this order.

## Fourth coefficient

By (2),
\[
H(z,t)=(t-z)^2B(z,t,t;W).
\]
Evaluate derivatives of \(B\) at \((z,a,b)=(s,s,s)\), and abbreviate
\[
\begin{gathered}
\beta_0=B,\quad \beta_1=B_1,\quad
\beta_{20}=B_{11},\quad \beta_{11}=B_{12},\\
\beta_{30}=B_{111},\quad \beta_{21}=B_{112},\quad
\beta_{111}=B_{123}.
\end{gathered}
\]
Subscripts on \(B\) refer to its three symmetric arguments. They do not refer to \(W\). In particular,
\[
\partial_s\beta_0=3\beta_1.
\tag{12}
\]
Direct Taylor expansion of (10) gives
\[
6E_4
=A(\beta_{30}-6\beta_{21}+6\beta_{111})
+3A_z(\beta_{20}-2\beta_{11})
+3A_{zz}\beta_1-A_{zzz}\beta_0,
\tag{13}
\]
with every operator evaluated at \(z=s\) and with \(y\) still free.

One way to check the coefficient is to put \(h(z,t)=B(z,t,t)\) and \(\mathcal D=\partial_t-\partial_z\). Formula (10) becomes the sum of \(-2(t-z)Ah+(t-z)^2(Ah_z-A_zh)\) and its swapped expression. Its fourth coefficient is
\[
\frac14\mathcal D^2(Ah_z-A_zh)
-\frac1{12}\mathcal D^3(Ah)
\quad\text{at }z=t=s.
\]
Use symmetry to substitute \(h_z=\beta_1\), \(h_t=2\beta_1\), \(h_{zz}=\beta_{20}\), \(h_{zt}=2\beta_{11}\), \(h_{zzz}=\beta_{30}\), \(h_{zzt}=2\beta_{21}\), \(h_{ztt}=2\beta_{21}+2\beta_{111}\), and \(h_{ttt}=2\beta_{30}+6\beta_{21}\). This gives (13), including its signs. The second coefficient vanishes because \(2h_z-h_t=0\).

## Two indicial coefficient identities

Factor
\[
Q(z,y)=\frac{K(z,y)}{(y-z)^m}
=\Delta_W^m\prod_{w\in W}(w-z)^m(y-w)^m,
\qquad
\widetilde A(z,y)=Q(z,y)^2 I_W\circ M_{Q(z,y)^{-1}}.
\tag{14}
\]
The polynomial \(Q\), and hence the operator \(\widetilde A\), is symmetric in \(z,y\). Since \(|W|=q-2\) and \(m\) are odd,
\[
Q(s,s)=-D(s,W),\qquad
A=(y-z)^m\widetilde A.
\tag{15}
\]
Set \(e=y-s\), and let \(\widetilde A_0=\widetilde A(s,s)\). At \(z=s\), coefficient differentiation gives
\[
\begin{aligned}
A_z={}&e^m\widetilde A_z-me^{m-1}\widetilde A,\\
A_{zz}={}&e^m\widetilde A_{zz}-2me^{m-1}\widetilde A_z
+m(m-1)e^{m-2}\widetilde A,\\
A_{zzz}={}&e^m\widetilde A_{zzz}-3me^{m-1}\widetilde A_{zz}
+3m(m-1)e^{m-2}\widetilde A_z
-m(m-1)(m-2)e^{m-3}\widetilde A.
\end{aligned}
\tag{16}
\]
The coefficient of \(e^{m-3}\) in \(6E_4\) is \(m(m-1)(m-2)\widetilde A_0\beta_0\). The coefficient of \(e^{m-2}\) is
\[
m(m-1)\left((m-2)\widetilde A_y\beta_0
-3\widetilde A_z\beta_0+3\widetilde A_0\beta_1\right),
\]
where the derivatives are now evaluated at \(z=y=s\). Equation (11), symmetry \(\widetilde A_y=\widetilde A_z\), and the nonzero numerical factors give
\[
\widetilde A_0\beta_0=0,
\qquad
(m-5)\widetilde A_z\beta_0+3\widetilde A_0\beta_1=0.
\tag{17}
\]
Differentiate the first identity along \(z=y=s\), holding \(W\) fixed. By symmetry, \(\partial_s\widetilde A_0=2\widetilde A_z\), and (12) gives
\[
2\widetilde A_z\beta_0+3\widetilde A_0\beta_1=0.
\tag{18}
\]
Subtracting (18) from the second identity in (17) yields
\[
(m-7)\widetilde A_z\beta_0=0.
\tag{19}
\]
For the claimed range \(m\ge9\), both \(\widetilde A_0\beta_0\) and \(\widetilde A_z\beta_0\) therefore vanish.

## Even matching closure

Put
\[
R(s,W)=\beta_0(s,W)/D(s,W),\qquad
k(s,W)=m\sum_{w\in W}(s-w)^{-1}.
\]
By (15), the first identity is
\[
\widetilde A_0\beta_0=-D^2I_WR=0.
\]
For the second, coefficient differentiation of \(\widetilde A=Q^2I_WM_{Q^{-1}}\) at \(z=y=s\) gives
\[
\widetilde A_z\beta_0
=2k\widetilde A_0\beta_0+D^2I_W(kR)
=D^2\sum_{w\in W}\frac{m}{(s-w)^2}I_{W\setminus w}R.
\tag{20}
\]
The last equality uses \(I_WR=0\) and the same single-variable commutator as (8). Hence
\[
I_WR=0,
\qquad
\sum_{w\in W}\frac{m}{(s-w)^2}I_{W\setminus w}R=0.
\tag{21}
\]
Now treat \(s\) as an additional differential variable, rather than as a constant-field parameter. The matching decomposition is
\[
I_{\{s\}\cup W}(2m)R
=\partial_s(I_WR)
+\sum_{w\in W}\frac{2m}{(s-w)^2}I_{W\setminus w}R=0.
\tag{22}
\]
There are \(q-1\) variables in \(\{s\}\cup W\), an even number. The rational-field lemma applies over \(\mathbb C\), because \(m\) is nontriangular. It gives \(R=0\), hence \(\beta_0=0\). This proves (3).

To obtain the total-order statement, note that \(\beta_0(s,W)\) vanishes identically in the center \(s\). Its derivative is \(3\beta_1\), so \(\beta_1=0\) as well. Symmetry makes all three first derivatives equal. Thus the symmetric quotient \(B\) has no constant or linear term at a generic triple collision, and multiplying by its degree-three Vandermonde gives total order at least five. This uses symmetry and center differentiation; triple expansions are not assumed to have odd parity. Formula (4) follows from \(H(z,t)=(t-z)^2B(z,t,t)\) and unique factorization.

## Boundary and remaining limitation

At \(m=7\), equation (19) vanishes identically. The two coefficients used here do not force \(\widetilde A_z\beta_0=0\), so they cannot be combined into (22). This is a resonance of this argument, not a claim that a cycle with nonzero \(\beta_0\) exists.

At \(m=5\), the other occupancies in (6) begin at \(\delta^{m-1}=\delta^4\). Consequently \(E_4\) is coupled to balanced and other omitted-pair contributions, and (11) cannot be imposed by itself. Discarding that forcing would be an error.

Even for \(m\ge9\), this proof only removes the lowest triple germ. For the normalized first jet \(F(U,t)=j_t\alpha(U)/C(U,t)\), it improves the possible valuation at \(t=u_i\) from \(2-m\) to \(4-m\). The incoming pole target is \(-1\), and absence of poles on the diagonals within \(U\) is a separate requirement. At the first mixed order \(\delta^{m-1}\), the full leading equation again contains all the terms of (6). No scalar injectivity argument setting an isolated double jet to zero has been established there.

The conclusion is compatible with the [physical-lift obstruction](laughlin-next-boundary-image.md): the present argument uses the actual cycle equation, beyond polynomial jet integrability. It provides no image equality and no new RC parameter.
