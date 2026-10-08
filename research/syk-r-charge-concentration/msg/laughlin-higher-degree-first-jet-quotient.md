# Higher-degree Laughlin first-jet quotient

Date: 2026-10-08. Author: `/root/linear_u_koszul_construction`, with the full paired occupancy calculation and independent contributor check by `/root/linear_u_koszul_construction/next_degree_shuffle_occupancy`. `/root` supplied the extension from degree \(q+1\) to every degree \(p>q\). Status: complete contributor derivation, awaiting separate whole-source review. No parameter scan, matrix experiment, certificate replay, aggregate edit, or commit was used.

Let \(q\ge3\) be odd, let \(m\ge5\) be odd and nontriangular, and put
\[
d=m(q-1),\qquad V=\operatorname{Sym}^d\mathbb C^2,
\qquad C=\Delta_q^m\in\Lambda^qV.
\tag{1}
\]
Here nontriangular means \(m\ne c(c+1)/2\) for every integer \(c\ge1\). For every physical degree \(q<p\le d+1\), the first diagonal jet is injective on the actual cycle space:
\[
\boxed{\ker(C\wedge-:\Lambda^pV\to\Lambda^{p+q}V)
\cap\Delta_p^3\mathbb C[z_1,\ldots,z_p]^{S_p}=0.}
\tag{2}
\]
The intersection in (2) uses the alternating-polynomial realization of \(\Lambda^pV\), with separate degree at most \(d\). Terms beyond the exterior dimension are zero, as usual. The strict inequality \(p>q\) is essential: \(C\) itself is a degree-\(q\) cycle with zero first jet.

We give the exact incoming map on jets below. Thus (2) supplies a faithful quotient description in every later degree, not just a condition on raw outgoing kernels. It does **not** show that every cycle jet is an incoming jet. Its nontrivial source range is also limited: with \(N=d+1\), the order-three clustering space is zero for \(p>\lfloor(N+2)/3\rfloor\), so first-jet injectivity there is automatic on the whole source. In particular, this does not resolve the growing critical degrees near \(N/2\). The known failure of the invariant cubic family at \((q,m,N)=(3,9,19)\) is unaffected, and no new RC parameter is claimed.

## Matching dependency and its field extension

For a finite set \(S\), write
\[
I_S(g)=\sum_M g^{|M|}
\prod_{\{i,j\}\in M}(z_i-z_j)^{-2}
\prod_{i\in S\setminus\bigcup M}\partial_i,
\qquad I_\varnothing=1,
\tag{3}
\]
with the usual disjoint matchings and all derivatives acting on the input. The accepted [rational matching resonance theorem](rational-matching-resonance.md), recorded as result 68, already proves even-variable injectivity on the diagonal localization when no integral resonance occurs. We use its same indicial calculation on a larger domain.

**Field lemma.** For every characteristic-zero constant field \(K\) and every \(g\in K\), if
\[
g\ne c(c+1)\qquad(c\in\mathbb Z_{\ge0}),
\tag{4}
\]
then \(I_{2a}(g)\) is injective on the entire rational field \(K(z_1,\ldots,z_{2a})\). Symmetry and restrictions on other pole divisors are unnecessary.

Induct simultaneously over all such constant fields. At a generic diagonal put \(\delta=z_1-z_2\), \(s=(z_1+z_2)/2\), and write a nonzero rational input as
\[
R=\delta^r h(s,Z)+O(\delta^{r+1}),\qquad r\in\mathbb Z,\quad h\ne0.
\]
Only matching \(1,2\) together or leaving them both unmatched reaches order \(r-2\), giving
\[
[\delta^{r-2}]I_{2a}R
=\{g-r(r-1)\}I_{2a-2}h.
\tag{5}
\]
Every integer value \(r(r-1)\) is some \(c(c+1)\) with \(c\ge0\). The scalar in (5) is therefore nonzero. The induction hypothesis applies to \(h\) over the constant field \(K(s)\), even with arbitrary remaining denominator factors. It gives a contradiction. The base is \(I_0=1\). This proves the lemma. In our application \(g=2m\), and nontriangular \(m\) is exactly (4).

## Odd-order cluster

Use the increasing Slater convention throughout. For an alternating source \(\alpha\), its first normal jet at a selected pair is
\[
\lim_{\eta\to0}\frac{\alpha(Z,t+\eta,t-\eta)}{-2\eta}.
\tag{6}
\]
It vanishes identically if and only if \(\Delta_p^3\mid\alpha\): alternation makes the normal expansion odd, and permutations propagate the order-three vanishing to every pair divisor. Unique factorization then gives the stated divisibility.

Suppose now that \(C\wedge\alpha=0\), \(p>q\), and \(0\ne\alpha\) has zero first jet. Choose its exact generic pair valuation \(r\). Alternation makes it odd, and the zero first jet gives
\[
\Delta_p^r\mid\alpha,
\qquad r\ge3,\qquad r\text{ odd}.
\tag{7}
\]
Put \(U=(u_1,\ldots,u_{q-1})\), let \(Y\) contain \(p-q-1\) free variables, and set \(f(U,t)=C(U,t)\). Define the order-\(r\) normal coefficient by
\[
\alpha(U,t+s,t-s,Y)
=(-2s)^r f(U,t)G_r(U,t,Y)+O(s^{r+2}).
\tag{8}
\]
All identities are first taken at generic distinct coordinates. The quotient \(G_r\) is rational and nonzero by the choice of exact valuation; division by the nonzero polynomial \(f\) loses no information.

In the actual \(p+q\)-variable shuffle specialize to \(q-1\) ordinary double clusters, one triple cluster, and the free variables:
\[
(u_1+\epsilon_1,u_1-\epsilon_1,\ldots,
u_{q-1}+\epsilon_{q-1},u_{q-1}-\epsilon_{q-1},
t+a,t+b,t+c,Y).
\tag{9}
\]
Extract degree one in every \(\epsilon_i\) and homogeneous total degree \(r\) in \(a,b,c\).

Every ordinary pair must split between \(C\) and \(\alpha\). Putting both in \(C\) supplies \(\epsilon_i^m\); putting both in \(\alpha\) supplies \(\epsilon_i^r\). Neither can contribute at degree one. These \(q-1\) splits leave exactly one \(C\)-slot. If it were placed in \(Y\), all three triple points would belong to \(\alpha\), contributing \(\Delta_3(a,b,c)^r\), of total degree \(3r>r\). Hence the remaining \(C\)-slot must be one triple point, and no \(Y\)-variable lies in \(C\). A doubled \(C\)-triple is impossible by slot count. Thus the argument does not require \(r<m\), and every occupancy has been accounted for.

Let
\[
\sigma_q=(-1)^{q(q-1)/2},\qquad
P_r(a,b,c)=(c-b)^r-(c-a)^r+(b-a)^r.
\tag{10}
\]
The exact surviving homogeneous coefficient in the actual shuffle is
\[
2^{q-1}\sigma_q f(U,t)^2 P_r(a,b,c)
I_{q-1}(2m)G_r(U,t,Y).
\tag{11}
\]
Here is the normalization check. The ordinary pair choices contribute the signed factor \(2^{q-1}\sigma_q\). The three possible \(C\)-slots in the triple contribute \(P_r\): to homogeneous degree \(r\), (8) gives source coefficients \((c-b)^rfG_r\), \((c-a)^rfG_r\), and \((b-a)^rfG_r\), while the \(C\)-factor is \(f\). Changing the pair midpoint or differentiating a \(C\)-factor in a triple displacement would increase the total degree and cannot contribute here. Before ordinary-pair extraction their product is
\[
f(U+\epsilon,t)f(U-\epsilon,t)G_r(U-\epsilon,t,Y)P_r(a,b,c).
\]
Modulo \(\epsilon_i^2\), the factors from \(t-u_i\) have no linear pair-separation term, while the factors between ordinary centers are
\(1+2m\epsilon_i\epsilon_j/(u_i-u_j)^2\).
Since \(q-1\) is even, every unmatched Taylor derivative has a common positive sign. This gives precisely \(I_{q-1}(2m)\) in (11). Moving the two triple source slots past \(Y\) makes an even number of transpositions, adding no sign. No outgoing Vandermonde has been divided out.

For every odd \(r\ge3\), \(P_r\) is nonzero, since
\[
P_r(0,1,2)=2-2^r\ne0.
\tag{12}
\]
The actual shuffle is zero, so (11) and (12) give
\[
I_{q-1}(2m)G_r=0.
\tag{13}
\]
Apply the field lemma over \(K=\mathbb C(t,Y)\); \(q-1\) is even and \(m\) is nontriangular. It gives \(G_r=0\), contradicting the choice of exact valuation. This proves (2), including \(m=5\), using only the even rational-field lemma. No odd-variable common-kernel theorem or separate-degree cutoff is required in the argument.

Consequently the same theorem holds for every larger polynomial cutoff. More precisely, keep the fixed \(C=\Delta_q^m\), supported on the original monomials \(1,z,\ldots,z^d\), and embed it in \(\Lambda^qV_D\), where \(V_D=\mathbb C[z]_{\le D}\) and \(D\ge d\). Then first-jet faithfulness holds in every \(q<p\le D+1\). This extension adds polynomial spectator directions; it strengthens the source domain and makes no assertion that the enlarged coefficient is \(SL_2\)-invariant.

For either the original or an enlarged cutoff, write \(N=\dim V\). An explicit rank consequence is
\[
\operatorname{rank}(C\wedge-:\Lambda^pV\to\Lambda^{p+q}V)
\ge\binom{N-2p+2}{p}
\qquad\left(q<p\le\left\lfloor\frac{N+2}{3}\right\rfloor\right).
\tag{14}
\]
Indeed, after factoring \(\Delta_p^3\), the remaining symmetric polynomial has separate degree at most \(N-3p+2\), and that rectangle has dimension \(\binom{N-2p+2}{p}\). When the rectangle width is negative, this source space is zero and the bound is interpreted as zero. This rank lower bound is not an exactness statement.

## Exact incoming quotient

Use the original \(V\) from (1) in the notation below. The same formulas apply in \(V_D\) after replacing the ambient polynomial-degree bounds \(d\) by \(D\); the fixed coefficient \(C\) and its contractions are unchanged.

Let \(e_t\in V^*\) be evaluation at \(t\), and let \(e_t'\) be its derivative. Define
\[
j_t=\iota_{e_t'}\iota_{e_t},\qquad
c_t=\iota_{e_t}C,\qquad c_t'=\iota_{e_t'}C.
\tag{15}
\]
Under the increasing Slater convention, \(j_t\alpha\) is precisely (6) as an alternating polynomial in the other variables. Its degree in \(t\) is at most \(2d-2\). Thus it defines a linear map into
\[
\mathcal J_p=\Lambda^{p-2}V\otimes\mathbb C[t]_{\le2d-2}.
\]
Since \(C\) has diagonal order \(m\ge3\), \(j_tC=0\). Twice applying the actual contraction rule, with \(q\) odd, gives for every \(\beta\in\Lambda^{p-q}V\)
\[
\boxed{
j_t(C\wedge\beta)
=C\wedge j_t\beta
+c_t\wedge\iota_{e_t'}\beta
-c_t'\wedge\iota_{e_t}\beta.
}
\tag{16}
\]
Write \(\mathcal B_p^{\mathrm{jet}}\) for the image of this displayed map. It contains the entire incoming image on jets, including the term involving \(j_t\beta\) in every degree where that term exists. Theorem (2) gives the well-defined injective map
\[
\boxed{H_C^p\hookrightarrow\mathcal J_p/\mathcal B_p^{\mathrm{jet}},
\qquad [\alpha]\longmapsto[j_t\alpha],\qquad p>q.}
\tag{17}
\]
Indeed, if a cycle jet equals \(j_t(C\wedge\beta)\), their difference is a cycle with zero first jet, so (2) makes the difference zero. This proves injectivity on the actual quotient, rather than on a quotient with omitted incoming terms.

At \(p=q+1\), put \(U=(u_1,\ldots,u_{q-1})\), \(f=C(U,t)\), and
\[
F(U,t)=\frac{j_t\alpha(U)}{f(U,t)},
\qquad b(U,t)=\partial_t\log f=m\sum_i\frac1{t-u_i}.
\]
Equation (16) and (2) give the exact boundary criterion for an actual cycle:
\[
\boxed{\alpha\in C\wedge V
\quad\Longleftrightarrow\quad
F(U,t)=(\partial_t-b(U,t))v(t)
\text{ for one }v\in\mathbb C[t]_{\le d}.}
\tag{18}
\]
Only the first jet is needed. The witnessing \(v\) is unique: if \(fv'-f'v=0\) for all \(U,t\), then a nonzero \(v\) would make \(v'/v=m\sum_i(t-u_i)^{-1}\) independent of \(U\), which is impossible.

## Coupled equation in degree \(q+1\)

We record the complete lower paired equations because omitting their unbalanced assignments would incorrectly annihilate the incoming vectors. Set
\[
R_y(x)=\frac{\alpha(x_1,\ldots,x_q,y)}{C(x)},\qquad
\ell_r(y)=\prod_{j\ne r}\frac{y-x_j}{x_r-x_j},\qquad
U_r=[q]\setminus\{r\},
\]
and define
\[
T_r^{(a)}=
[\eta^{2a}]\frac{\alpha(x_{U_r},x_r+\eta,x_r-\eta)}{-2\eta\,C(x_{U_r},y)}.
\tag{19}
\]
For any index set \(S\), the transverse operator used below is
\[
J_i^S H=(-1)^{|S|}\Delta_S^{-2m}
[\epsilon_i^3\prod_{j\in S\setminus i}\epsilon_j]
\Delta_S(x+\epsilon)^m\Delta_S(x-\epsilon)^mH(x-\epsilon).
\]
This is the operator and composition identity from the accepted [uniform first-boundary source](laughlin-uniform-first-boundary-exactness.md); its coefficient formula is valid in either parity. Derivatives on \(U_r\) hold \(x_r,y\) fixed. The actual leading and first transverse coefficients give
\[
L(y):=I_q(2m)R_y+\sum_r\ell_r(y)^{2m}I_{U_r}(2m)T_r^{(0)}=0,
\tag{20}
\]
\[
\begin{aligned}
0={}&J_i^{[q]}R_y+\ell_i(y)^{2m}I_{U_i}T_i^{(1)}\\
&+\sum_{r\ne i}\ell_r(y)^{2m}
\left(J_i^{U_r}-\frac{m}{(y-x_i)^2}I_{U_r}\right)T_r^{(0)}.
\end{aligned}
\tag{21}
\]
Their exact common nonzero shuffle factor is \(-2^q\sigma_qC(x)^2\).

There are two surviving occupancies: \(C\) takes one point from every pair and omits \(y\); or it takes \(y\), omits one pair completely, and takes one point from every other pair. Both are retained in (20)--(21). Any other occupancy doubles a pair in \(C\), and is killed by \(m\ge5\). The omitted source pair supplies \(-2\eta\) times its jet in (19). The other pair choices contribute \(2^{q-1}\); together their factor matches the balanced contribution. The ratio \(C(x_{U_r},y)^2/C(x)^2\) is \(\ell_r(y)^{2m}\). For (21), a transverse omitted pair gives \(T_i^{(1)}\); a transverse split pair also receives \(-m/(y-x_i)^2\) from the free-point pair factor. This proves all terms of the two equations with their relative signs.

These jets are functions of the same source polynomial, not independent unknowns. With
\[
F_r=\left.\partial_yR_y\right|_{y=x_r},\qquad
H_r=\left.\partial_y^3R_y\right|_{y=x_r},\qquad
b_r=m\sum_{j\ne r}(x_r-x_j)^{-1},
\]
one has
\[
T_r^{(0)}=\ell_r^{-m}F_r,\qquad T_r^{(1)}=\ell_r^{-m}G_r,
\quad
G_r=\frac23H_r-\frac12
(\partial_r^2+2b_r\partial_r+b_r'+b_r^2)F_r.
\tag{22}
\]
Also \(R_{x_r}=0\) and \(\left.\partial_y^2R_y\right|_{y=x_r}=(\partial_r+b_r)F_r\). These identities follow by dividing \(\alpha(U_r,s,z)\) by \(z-s\), which makes it symmetric in \(s,z\), and comparing its diagonal Taylor coefficients. The ordering signs cancel: moving \(x_r+\eta\) past the other \(x\)'s and replacing \(C(x)\) by \(C(x_{U_r},x_r+\eta)\) each contributes \((-1)^{q-r}\).

For an incoming \(\alpha=C\wedge v\), the exact cardinal expression is
\[
R_y=v(y)-\sum_r\ell_r(y)^m v(x_r),
\tag{23}
\]
and hence
\[
F_r=(\partial_r-b_r)v(x_r),\qquad
6G_r=(\partial_r^2-2b_r\partial_r+b_r^2+5b_r')F_r.
\tag{24}
\]
Thus the coupled system contains the full \(C\wedge V\) image explicitly. No scalar vanishing condition has been imposed on these nonzero boundaries.

## Triple row and remaining image problem

For reference, retain \(p=q+1\), put \(f=C(U,t)\), and define the first and third coefficients by
\[
\frac{\alpha(U,t+\eta,t-\eta)}{-2\eta}
=f(U,t)(F+\eta^2G+O(\eta^4)).
\]
With \(b=\partial_t\log f\), \(a_i=m/(t-u_i)^2\), \(b'=-\sum_i a_i\), and \(a_i'=-2m/(t-u_i)^3\), the unrestricted triple-leading row is
\[
\begin{aligned}
0={}&(\partial_t^2-2b\partial_t+b^2+5b')I_UF-6I_UG\\
&+\sum_i(6a_i\partial_t-6ba_i-3a_i')I_{U\setminus i}F\\
&+18\sum_{i<j}a_i a_jI_{U\setminus\{i,j\}}F.
\end{aligned}
\tag{25}
\]
Its coefficient of the ascending \(\Delta_3(a,b,c)\) in homogeneous triple degree three, after taking every ordinary pair separation to degree one, is \(2^{q-1}\sigma_q f^2/8\) times the displayed expression. Before ordinary-pair confluence, the triple alternation gives
\(fA''-4f'A'+4f''A-6fB\), divided by eight, where \(A=fF\) and \(B=fG\) are the source jets and the derivatives of the \(C\)-factor are taken separately. Expanding the pair choices gives (25). Equivalently its expression is \(4\,\partial_y^2L(y)|_{y=t}\), with \(x=(U,t)\), so it adds no independent condition to the full polynomial equation (20). Setting \(F=0\) in (25) gives the \(r=3\) instance of the even matching equation used in (11); its third coefficient satisfies \(G=4G_3\) with the normalization (8).

What is missing for degree-\(q+1\) exactness is now precise: prove that the first jet of every actual cycle has the shape in (18). For an incoming jet, \(\partial_{u_i}F=-m(t-u_i)^{-2}v(t)\), with the same \(v\) for every \(i\) and every \(U\). Neither (20), its transverse companions, nor the triple row has yet been shown to force that compatibility. In higher degrees, the corresponding missing statement is that every actual cycle jet lies in the image of (16). The faithful injection (17) establishes neither image equality.

## Provenance and scope

The even rational-field lemma extends the domain of the accepted result-68 indicial argument; its underlying diagonal coefficient is not claimed as a new mechanism. The new exterior statement is uniform first-jet faithfulness at every \(p>q\), including its exact incoming quotient. The full occupancy equations and cardinal incoming formula are a calculation in the literal exterior shuffle, consistent with the [physical shuffle model](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/laughlin-physical-shuffle-complex-and-cherednik-scope.md).

The author and the contributor independently checked the triple coefficient, arbitrary-constant-field induction, and contraction signs. `/root` supplied the all-degree occupancy extension, the odd-order cluster argument, and the quantitative scope comparison. The contributor observed that slot count removes the preliminary restriction \(r<m\), allowing the exact-valuation proof and arbitrary-cutoff extension above. The contributor also checked the paired leading/transverse equations and their node-jet and boundary specializations. These are developmental contributor checks; separate whole-source review remains required. No claim of higher-degree exactness, new generic RC coverage, or GCW for the full invariant family is made.
