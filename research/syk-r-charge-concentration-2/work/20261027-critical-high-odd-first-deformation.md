# First deformation of the high odd Wick block

Date: 2026-10-27. Author: Lacia research team.

Status: a cubic whole-block corank bound for the actual common-coefficient family, awaiting independent review. For every odd $q=2m+1\ge5$, the high odd block has generic corank at most
\[
13\binom q3-2q+2.
\]
The proof computes the complete radical at the Jacobian-injection point and exhibits a first variation of rank at least $12\binom q4+2\binom q3$ on that radical. Two successive Schur arguments turn this first variation into a rank witness for the whole actual block. It does not provide the critical small-total-corank witness.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or additional review of a completed result is used. The [Jacobian pullback identity](20261027-critical-wick-high-odd-jacobian.md) and [Jacobian injection](20261027-critical-pfaffian-jacobian-injection.md) supply the notation.

## Statement

Let $\dim A=q$, $\dim B=2q$, and set
\[
\mathcal D=\Lambda^2A^*\otimes\Lambda^2B,\qquad
n=\binom q2.
\]
An actual coefficient $\beta\in\mathcal D$ is a skew $q$-by-$q$ matrix of body two-forms. Its signed maximal-Pfaffian vector, derivative, and pulled-back alternating form are
\[
P_i(\beta)=(-1)^{i-1}\operatorname{Pf}(\beta_{\widehat i,\widehat i}),
\quad
J_\beta=dP_\beta,
\quad
\mathcal B_\beta(\delta,\varepsilon)
=\operatorname{top}_B\bigl((J_\beta\delta)^{\mathsf T}\beta J_\beta\varepsilon\bigr).
\tag{1}
\]
The whole block $M_{q-2}(\beta)$ is congruent to $(-1)^{m-1}\mathcal B_\beta$, so the common sign is immaterial below.

Write $B=X\oplus Y$ with bases $x_1,\ldots,x_q$ and $y_1,\ldots,y_q$, and use
\[
\beta^0_{ij}=x_i y_j-x_j y_i.
\tag{2}
\]
The derivative $J_0:=J_{\beta^0}$ is injective on all of $\mathcal D$.

**Theorem.** At the actual point (2),
\[
\operatorname{rank}\mathcal B_0
=2n^2+2(q^2-1),
\qquad
\operatorname{corank}\mathcal B_0
=q^2(n-2)+2.
\tag{3}
\]
There is an actual variation $\eta\in\mathcal D$ such that, for generic $t$,
\[
\operatorname{rank}\mathcal B_{\beta^0+t\eta}
\ge 2n^2+2(q^2-1)+12\binom q4+2\binom q3.
\tag{4}
\]
Consequently a nonempty open of the full actual parameter space satisfies
\[
\boxed{\quad
\operatorname{corank}M_{q-2}(\beta)
\le q^2(n-2)+2-12\binom q4-2\binom q3
=13\binom q3-2q+2.
\quad}
\tag{5}
\]

## Complete radical at the initial point

Identify $X$ and $Y$ with two copies of $A$. The diagonal $\operatorname{GL}(A)$ action fixes $\beta^0$. The body torus $x_i\mapsto z x_i$, $y_i\mapsto z^{-1}y_i$, and the reflection $x_i\leftrightarrow y_i$ also fix it.

As in the injection proof, the complete decomposition of $\mathcal D$ is
\[
\begin{aligned}
\mathcal D_{2}&=\mathbb C\oplus\mathfrak{sl}(A)\oplus W_e,\\
\mathcal D_{-2}&=\mathbb C\oplus\mathfrak{sl}(A)\oplus W_e,\\
\mathcal D_0^+&=\mathbb C\oplus\mathfrak{sl}(A)\oplus W_e,\\
\mathcal D_0^-&=\mathfrak{sl}(A)\oplus W_s.
\end{aligned}
\tag{6}
\]
Subscripts are body-torus weights, and superscripts are reflection eigenvalues. Here
\[
\begin{aligned}
W_e&:\ (1,1,0^{q-4},-1,-1),
&
\dim W_e&=n^2-q^2,\\
W_s&:\ (2,0^{q-3},-1,-1),
&
\dim W_s&=n\binom{q+1}{2}-(q^2-1).
\end{aligned}
\tag{7}
\]
Each summand has multiplicity one within its indicated sector.

The form $\mathcal B_0$ is $\operatorname{GL}(A)$ invariant. More explicitly, the two determinant twists in the Pfaffian target cancel the determinant of the body-volume transformation. The body torus also preserves the form, while reflection reverses it: reflection exchanges $q$ pairs of body generators and hence has determinant $-1$.

It follows that the only possible nonzero pairings in (6) are the three matching pairs between weights $2$ and $-2$, and the pairing of the two weight-zero adjoint summands. The three other weight-zero summands must lie in the radical:
\[
\mathbb C\beta^0\oplus (W_e)_0^+\oplus (W_s)_0^-.
\tag{8}
\]
The coefficient calculation below proves that all four allowed pairings are nonzero. Schur's lemma then makes each nondegenerate. Thus
\[
\boxed{\quad
K:=\operatorname{rad}\mathcal B_0
=\mathbb C\beta^0\oplus (W_e)_0^+\oplus (W_s)_0^-.
\quad}
\tag{9}
\]
The paired weight-$2$ and weight-$-2$ spaces each have dimension $n^2$. The remaining nondegenerate adjoint pair has dimension $2(q^2-1)$. This gives the rank in (3). Since $\dim\mathcal D=nq(2q-1)$, subtracting yields its stated corank.

## Coefficient calculation

Fix the body volume
\[
\Omega_B=x_1y_1x_2y_2\cdots x_qy_q.
\]
For an ordered subset $T\subset[q]$, let $v_a(T)$ denote the sum of all index-ordered monomials using one generator per index, with exactly $a$ of the generators chosen from $X$ and the others from $Y$. Put $v_a(T)=0$ outside $0\le a\le |T|$.

The actual Pfaffian calculation gives
\[
P_i(\beta^0)=(-1)^{i-1}m!v_m([q]\setminus\{i\}).
\tag{10}
\]
For $u\in A\otimes\Lambda^{q-1}B$, put
\[
X(u)=\sum_i x_i u_i,\qquad
Y(u)=\sum_i y_i u_i.
\]
Because the body generators are odd, $\beta^0=xy^{\mathsf T}+yx^{\mathsf T}$, and hence
\[
\mathcal B_0(\delta,\varepsilon)
=\operatorname{top}_B\bigl(
X(J_0\delta)Y(J_0\varepsilon)
+Y(J_0\delta)X(J_0\varepsilon)
\bigr).
\tag{11}
\]
A useful coefficient rule, valid for $N=|T|$, is
\[
\operatorname{top}_T\bigl(v_a(T)v_{N-a}(T)\bigr)
=(-1)^{N(N-1)/2+N-a}\binom Na.
\tag{12}
\]
Indeed, only complementary label choices contribute. Moving the second word into index order gives $(-1)^{N(N-1)/2}$, and each index where the first word uses $y$ contributes one additional sign.

For the scalar pair, take $\delta_{ij}=x_ix_j$ and $\varepsilon_{ij}=y_iy_j$, and set $C=m!(m+1)/2$. These variations are induced by half the corresponding body shears. Directly from (10),
\[
\begin{aligned}
X(J_0\delta)&=C(m+2)v_{m+2}([q]),&
Y(J_0\delta)&=Cm\,v_{m+1}([q]),\\
X(J_0\varepsilon)&=Cm\,v_m([q]),&
Y(J_0\varepsilon)&=C(m+2)v_{m-1}([q]).
\end{aligned}
\]
Equations (11)–(12) give
\[
\mathcal B_0(\delta,\varepsilon)
=-2m C^2\binom q{m+1}\ne0.
\tag{13}
\]

For the adjoint pair between weights $2$ and $-2$, use the body shears $x_2\partial_{y_1}$ and $y_1\partial_{x_2}$. Their variations have entries $\delta_{1j}=x_2x_j$ and $\varepsilon_{2j}=y_1y_j$, respectively, with skew completion and all other independent entries zero. Let $R=[q]\setminus\{1,2\}$, so $|R|=2m-1$. Then
\[
\begin{aligned}
X(J_0\delta)&=m!(m+1)x_2y_2v_{m+1}(R),&
Y(J_0\delta)&=m!m\,x_2y_2v_m(R),\\
X(J_0\varepsilon)&=m!m\,x_1y_1v_{m-1}(R),&
Y(J_0\varepsilon)&=m!(m+1)x_1y_1v_{m-2}(R).
\end{aligned}
\]
Thus
\[
\mathcal B_0(\delta,\varepsilon)
=(m!)^2\left[
m^2\binom{2m-1}m-(m+1)^2\binom{2m-1}{m+1}
\right]
=(m!)^2\binom{2m-1}m\ne0.
\tag{14}
\]

For the $W_e$ pair between weights $2$ and $-2$, take the sole independent entries $\delta_{12}=x_3x_4$ and $\varepsilon_{34}=y_1y_2$. Put $C'=m(m-1)!$, $T=[q]\setminus\{1,2\}$, and $T'=[q]\setminus\{3,4\}$. Differentiating (10) gives
\[
\begin{aligned}
X(J_0\delta)&=C'x_3x_4v_m(T),&
Y(J_0\delta)&=C'x_3x_4v_{m-1}(T),\\
X(J_0\varepsilon)&=C'y_1y_2v_m(T'),&
Y(J_0\varepsilon)&=C'y_1y_2v_{m-1}(T').
\end{aligned}
\]
Saturating the four indicated physical indices and then using (12) on the remaining $2m-3$ indices yields
\[
\mathcal B_0(\delta,\varepsilon)
=(C')^2\left[
\binom{2m-3}{m-1}-\binom{2m-3}m
\right]
=\frac2m(C')^2\binom{2m-3}{m-1}\ne0.
\tag{15}
\]
The zero-binomial convention covers $m=2$.

Finally, for the two weight-zero adjoints, choose $d_1=1$, $d_2=-1$, and all other $d_i=0$, and set
\[
\delta_{ij}=(d_i+d_j)(x_iy_j-x_jy_i),
\qquad
\varepsilon_{ij}=(d_i-d_j)(x_iy_j+x_jy_i).
\tag{16}
\]
For a global $x$-label subset $S$, write $D_S=\sum_{i\in S}d_i$. The coefficients of $X(J_0\delta)$ and $Y(J_0\delta)$ are respectively $-m!D_S$ and $m!D_S$ in $x$-degrees $m+1$ and $m$. The coefficients of both $X(J_0\varepsilon)$ and $Y(J_0\varepsilon)$ are $qm!D_S$ in their corresponding degrees. One obtains these expressions by differentiating the simultaneous body scalings in (16), including the derivative of $X$ or $Y$ itself. Since $D_{S^c}=-D_S$, (12) now gives
\[
\mathcal B_0(\delta,\varepsilon)
=2q(m!)^2\sum_{|S|=m+1}D_S^2
=4q(m!)^2\binom{q-2}m\ne0.
\tag{17}
\]
This proves the four nonzero pairings required for (9).

## Derivative on the old radical

For an arbitrary actual direction $\eta$, differentiation of (1) gives
\[
\begin{aligned}
F_\eta(\delta,\varepsilon)
:={}&\left.\frac d{dt}\right|_{t=0}
\mathcal B_{\beta^0+t\eta}(\delta,\varepsilon)\\
={}&\operatorname{top}_B\bigl(
(dJ_0[\eta]\delta)^{\mathsf T}\beta^0J_0\varepsilon
+(J_0\delta)^{\mathsf T}\eta J_0\varepsilon
+(J_0\delta)^{\mathsf T}\beta^0(dJ_0[\eta]\varepsilon)
\bigr).
\end{aligned}
\tag{18}
\]
In general both terms involving the moving Jacobian are essential. The restricted-radical condition alone does not remove them.

There is, however, an exact ambient-radical statement on $(W_s)_0^-$:
\[
J_0(W_s)\subset\operatorname{rad}M_1(\beta^0).
\tag{19}
\]
To see it, use the vector with sole independent entry $\delta_{12}=x_3y_3$. Its Jacobian has only component $3$ nonzero:
\[
(J_0\delta)_3
=\pm(m-1)!\,x_3y_3v_{m-1}([q]\setminus\{1,2,3\}).
\tag{20}
\]
Every other possible component contains a repeated $x_3$ or $y_3$. Consequently $X(J_0\delta)=Y(J_0\delta)=0$, so $\beta^0J_0\delta=0$. This vector lies in the irreducible $W_s$ summand, and equivariance extends the assertion to the entire summand.

It follows that (18) simplifies on this whole summand to
\[
\boxed{\quad
F_\eta(\delta,\varepsilon)
=\operatorname{top}_B\bigl((J_0\delta)^{\mathsf T}\eta J_0\varepsilon\bigr),
\qquad \delta,\varepsilon\in W_s.
\quad}
\tag{21}
\]
This simplification is not asserted on $W_e$.

Only the $W_s$ part of $\eta$ contributes to (21). Body-torus weights first force $\eta$ to have weight zero; reflection then forces its negative eigenspace. The other summand in that sector, the adjoint, consists of body-orbit tangent directions. Differentiating body equivariance of $\mathcal B$ shows that any such direction has zero first variation on $K\times K$, since every term on the other side contains $\mathcal B_0$ with an argument in $K$.

The resulting invariant trilinear form on $W_s$ is alternating in all three arguments. Besides its evident alternation in $\delta,\varepsilon$, differentiate
\[
\beta J_\beta\delta=-\delta P(\beta)
\]
in direction $\eta$ to get
\[
\eta J_0\delta+\delta J_0\eta
=-\beta^0dJ_0[\eta]\delta.
\tag{22}
\]
Pairing this with $J_0\varepsilon$ and using (19) proves alternation in $\eta,\delta$.

For the full radical $K$, the canonical line remains in the radical of the first variation:
\[
F_\eta(\beta^0,k)=0\qquad(k\in K).
\tag{23}
\]
Indeed, differentiating the universal identity $\mathcal B_\beta(\beta,k)=0$ gives $F_\eta(\beta^0,k)+\mathcal B_0(\eta,k)=0$.

## A simultaneous first-order rank witness

For three distinct indices $a,b,i$, let $u^a_{bi}$ denote the variation with sole independent entry
\[
(u^a_{bi})_{bi}=x_ay_a,
\tag{24}
\]
with skew completion. Choose one orientation for each lower pair. Its weight is $2e_a-e_b-e_i$, absent from the adjoint, so it belongs to $W_s$. These are distinct coordinate vectors. Their span
\[
W=\operatorname{span}\{u^a_{bi}:a,b,i\ \text{distinct}\}
\subset W_s
\]
has dimension $3\binom q3$.

As in (20), the only nonzero Jacobian component of $u^a_{bi}$ is the carrier component $a$:
\[
(J_0u^a_{bi})_a
=s_{abi}(m-1)!\,x_ay_a
v_{m-1}([q]\setminus\{a,b,i\}),
\qquad s_{abi}\in\{1,-1\}.
\tag{25}
\]
The sign depends only on the chosen orientation.

Choose the actual variation
\[
\eta_{ab}=\sum_{i\notin\{a,b\}}c_{ab,i}x_iy_i,
\qquad c_{ba,i}=-c_{ab,i}.
\tag{26}
\]
Every displayed coordinate belongs to $W_s$, so $\eta\in W_s$. Equations (21) and (25) show that the form $F_\eta|_W$ is a direct sum indexed by unordered triples $\{a,b,i\}$, with one alternating $3$-by-$3$ block on
\[
u^a_{bi},\quad u^b_{ai},\quad u^i_{ab}.
\tag{27}
\]

Here is the support argument for this exact decomposition. If one Jacobian carrier is $a$ and the other is $b$, the first form already contains $x_ay_a$ and the second $x_by_b$. Avoiding repeated body generators forces $b$ to be one of the first variation's omitted lower indices, and $a$ to be one of the second's. Let the respective third omitted indices be $i$ and $j$. A diagonal body term $x_ky_k$ from $\eta_{ab}$ can complete the top degree only when $i=j=k$. If $i\ne j$, one of these physical indices would have a single generator or a repeated generator. Thus only vectors from the same triple can pair.

Inside the block (27), for example,
\[
F_\eta(u^a_{bi},u^b_{ai})
=\pm\kappa_m c_{ab,i},
\qquad
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1}\ne0.
\tag{28}
\]
Indeed, the two carrier components and $\eta_{ab}$ supply the three doubled physical indices $a,b,i$. On the remaining $2m-2$ indices, the two balanced words in (25) multiply to top degree with the positive coefficient $\binom{2m-2}{m-1}$ by (12).

The three edge coefficients in each block are independent parameters, and coefficients belonging to different unordered triples are disjoint. Choose them so that each block is nonzero, for example by setting every oriented coordinate $c_{ab,i}$ with $a<b$ to $1$. A nonzero alternating $3$-by-$3$ block has rank $2$. Therefore
\[
\boxed{\quad
\operatorname{rank}(F_\eta|_W)=2\binom q3.
\quad}
\tag{29}
\]
In particular the invariant alternating form on $W_s^3$ is nonzero. This is one simultaneous symbolic family for all odd $q\ge5$.

## A weight-zero direction on both large summands

We next use a different actual direction
\[
(\eta^0)_{ij}=c_{ij}(x_i y_j+x_j y_i),
\qquad c_{ji}=-c_{ij},\qquad
\sum_jc_{ij}=0\quad\text{for every }i.
\tag{30}
\]
It has weight zero for the full diagonal $\operatorname{GL}(A)$ torus. Within this weight space, contraction to the adjoint summand is the vector of row sums of $c$, up to a common nonzero factor. Thus (30) lies in $W_s$. The complementary adjoint directions have $c_{ij}=d_i-d_j$.

We calculate the first variation on an opposite pair of four-distinct weights in each of the two large summands in (9). Set
\[
h=(m-1)!,\quad
R=\{5,\ldots,q\},\quad
A_R=v_{m-2}(R),\quad B_R=v_{m-1}(R),\quad
E_i=x_i y_i,
\]
and put
\[
a_m=2h^2\binom{2m-3}{m-2}\ne0.
\tag{31}
\]
Both $A_R$ and $B_R$ have the odd body degree $2m-3$. Formula (12) gives $\operatorname{top}_R(A_RB_R)=-\binom{2m-3}{m-2}$.

First take the $W_s$ vectors with sole independent entries
\[
\delta_{12}=x_3y_4+x_4y_3,\qquad
\varepsilon_{34}=x_1y_2+x_2y_1.
\]
With $w_i=x_iA_R+y_iB_R$, their Jacobians have just the following nonzero components:
\[
\begin{aligned}
(J_0\delta)_3&=-hE_4w_3,&
(J_0\delta)_4&=hE_3w_4,\\
(J_0\varepsilon)_1&=-hE_2w_1,&
(J_0\varepsilon)_2&=hE_1w_2.
\end{aligned}
\tag{32}
\]
For example, every other possible component of $J_0\delta$ contains both physical indices $3,4$ in its residual Pfaffian. The two symmetric upper terms cancel after multiplication with that balanced Pfaffian; components $1,2$ vanish because the differentiated entry is absent.

Substitution in (21) gives the exact coefficient
\[
F_{\eta^0}(\delta,\varepsilon)
=a_m(c_{13}-c_{14}-c_{23}+c_{24}).
\tag{33}
\]
One way to check the coefficient is to use the $c_{31}$ term: the relevant exterior product is
\[
w_3(x_3y_1+x_1y_3)w_1
=2E_1E_3A_RB_R.
\]
The remaining three terms have the signs in (33). This functional does not vanish on the row-sum-zero space in (30): use the directed triangle with $c_{13}=c_{35}=c_{51}=1$ and all other unoriented edges zero. It has zero row sums and makes the parenthesis in (33) equal to $1$.

Next take the $W_e$ vectors
\[
\delta_{12}=x_3y_4-x_4y_3,\qquad
\varepsilon_{34}=x_1y_2-x_2y_1.
\tag{34}
\]
We retain all three terms of (18). Temporarily allow arbitrary skew $c$ in the formula for $\eta^0$, without imposing its row sums, and write
\[
L(c)=F_{\eta^0}(\delta,\varepsilon).
\]
For the single cross coefficient $c_{13}$, both terms involving the moving Jacobian vanish exactly. To verify this, use $\beta^0J_0\varepsilon=-\varepsilon P$ in the first term of (18). It needs only carrier components $3,4$ of $dJ_0[\eta^0]\delta$, whose residual Pfaffians already omit the lower pair $\{1,2\}$. The entry $\eta^0_{13}$ is therefore absent. The third term can similarly be written using $\delta P$ and needs only carrier components $1,2$ of $dJ_0[\eta^0]\varepsilon$, whose residual Pfaffians omit $\{3,4\}$. Again the entry $\eta^0_{13}$ is absent.

For this cross coefficient the middle term alone remains. The needed components are
\[
(J_0\delta)_3=hE_4(-x_3A_R+y_3B_R),\qquad
(J_0\varepsilon)_1=hE_2(-x_1A_R+y_1B_R).
\]
Compared with (32), one of the two factors in each surviving mixed product changes sign. Hence the coefficient of $c_{13}$ in $L$ is
\[
\alpha=-a_m\ne0.
\tag{35}
\]

The other coefficients, including all possible Jacobian-motion contributions, are controlled by equivariance. Define
\[
\begin{aligned}
S_{\mathrm{cross}}&=c_{13}+c_{14}+c_{23}+c_{24},\\
S_{\mathrm{lower,out}}&=\sum_{i\in\{1,2\}}\sum_{k\in R}c_{ik},\\
S_{\mathrm{upper,out}}&=\sum_{j\in\{3,4\}}\sum_{k\in R}c_{jk}.
\end{aligned}
\]
Swapping $1,2$ changes the sign of both vectors in (34), as does swapping $3,4$. Permuting the outside labels fixes them. Thus $L$ is invariant under each of these operations. In particular its coefficients on $c_{12}$, $c_{34}$, and outside-outside edges vanish, and each of its remaining three edge classes has a common coefficient. Exchanging the pairs $\{1,2\}$ and $\{3,4\}$ interchanges $\delta,\varepsilon$, so alternation gives
\[
L(c)=
\alpha S_{\mathrm{cross}}
+b\bigl(S_{\mathrm{lower,out}}-S_{\mathrm{upper,out}}\bigr)
\tag{36}
\]
for one scalar $b$.

For an adjoint direction $c_{ij}=d_i-d_j$, the first variation vanishes on $K\times K$ by body-orbit equivariance, as established after (21). The two expressions in (36) then become $2(D_{\mathrm{lower}}-D_{\mathrm{upper}})$ and $(q-4)(D_{\mathrm{lower}}-D_{\mathrm{upper}})$, respectively. Therefore
\[
2\alpha+(q-4)b=0.
\]
On the row-sum-zero space (30),
\[
S_{\mathrm{lower,out}}=-S_{\mathrm{cross}},
\qquad
S_{\mathrm{upper,out}}=S_{\mathrm{cross}}.
\]
Consequently the full derivative, with its Jacobian-motion terms included, is
\[
\boxed{\quad
F_{\eta^0}(\delta,\varepsilon)
=-a_m\frac q{q-4}
(c_{13}+c_{14}+c_{23}+c_{24})
\qquad\text{for the vectors in (34).}
\quad}
\tag{37}
\]
The same directed triangle used after (33) makes this nonzero.

For each weight $e_a+e_b-e_c-e_d$ with four distinct labels, the corresponding weight space in $W_e$ and in $W_s$ has dimension one. It is represented by the antisymmetric or symmetric upper version used in (34) or (32). The opposite weight is also present. There are $6\binom q4$ such weight lines in each summand. By permuting the calculation, the coefficient on every opposite pair is a nonzero linear functional on the circulation space (30). One generic choice of $c$ therefore makes all of them nonzero simultaneously.

Because $\eta^0$ has full diagonal weight zero, the first variation pairs only opposite weights. Furthermore it does not mix $W_e$ and $W_s$: its reflection sign is negative, and differentiating reflection equivariance of the alternating form forces its two arguments to have the same reflection sign. Thus the subspace $E\subset K$ consisting of all these four-distinct weight lines in both summands is nondegenerate for $F_{\eta^0}$, with
\[
\boxed{\quad
\dim E=12\binom q4,\qquad
\operatorname{rank}(F_{\eta^0}|_E)=12\binom q4.
\quad}
\tag{38}
\]

## Combining the two first-order gains

Let $\eta^1$ be any choice from (26) for which (29) holds, and retain the generic circulation direction $\eta^0$ from (38). The weights of $W$ in (24) are $2e_a-e_b-e_i$. Their opposites are absent from the entire source $\mathcal D$: an upper symmetric square can repeat an index, but the lower exterior square cannot. Hence weight preservation gives
\[
F_{\eta^0}(W,K)=0.
\]
In particular the restriction of $F_{\eta^0}$ to $E\oplus W$ has nondegenerate block $E$ and radical $W$.

Consider the first-variation direction
\[
\eta(s)=\eta^0+s\eta^1.
\]
The form $F_{\eta(s)}$ depends linearly on $s$. On the fixed subspace $E\oplus W$, its matrix has an invertible $E$ block at $s=0$, zero off-diagonal block at $s=0$, and $W$ block exactly $sF_{\eta^1}|_W$. Eliminating the $E$ block therefore leaves
\[
sF_{\eta^1}|_W+O(s^2).
\]
A leading minor from (29) cannot be canceled by the order-$s^2$ correction. For generic actual $s$ this proves
\[
\boxed{\quad
\operatorname{rank}(F_{\eta(s)}|_K)
\ge12\binom q4+2\binom q3.
\quad}
\tag{39}
\]
Fix such a value of $s$, and denote the resulting actual direction by $\eta$. This first Schur argument concerns the derivative on the old radical; the next one concerns the entire polynomial Wick block.


## Passage to the entire perturbed block

Choose a complement $H$ to $K$ on which $\mathcal B_0$ is nondegenerate. In the fixed decomposition $\mathcal D=H\oplus K$, the actual polynomial family has the matrix
\[
\mathcal B_{\beta^0+t\eta}
=
\begin{pmatrix}
A(t)&C(t)\\
-C(t)^{\mathsf T}&D(t)
\end{pmatrix},
\]
where $A(0)$ is invertible, $C(0)=0$, and
\[
D(t)=tF_\eta|_K+O(t^2).
\]
Over $\mathbb C((t))$, eliminating the $H$ block leaves the Schur complement
\[
D(t)+C(t)^{\mathsf T}A(t)^{-1}C(t)
=tF_\eta|_K+O(t^2).
\tag{40}
\]
The correction from the off-diagonal blocks starts at order $t^2$. Thus it cannot cancel a nonzero leading minor of $F_\eta|_K$. Equation (39) yields
\[
\operatorname{rank}_{\mathbb C((t))}
\mathcal B_{\beta^0+t\eta}
\ge\dim H+\operatorname{rank}(F_\eta|_K)
\ge 2n^2+2(q^2-1)+12\binom q4+2\binom q3.
\]
A nonzero Laurent-series minor here is a nonzero rational function of $t$, and the original matrix is polynomial in $t$. Consequently the same rank lower bound holds at generic actual values of $t$. This proves (4), and its nonzero minor gives the open condition (5) in unrestricted $\mathcal D$.

This rank open can be intersected with the established Jacobian-injection and highest-even-block opens because all three are nonempty opens of the same irreducible actual parameter space. The argument does not claim that the displayed one-parameter family has suitable rank in any other critical block.

The remaining bound in (5) is of order $q^3$. It still falls short of the critical small-total-corank condition. The retained result is the complete restricted radical at (2), the exact derivative formula on that radical with its justified simplification on $W_s$, and a cubic corank bound for the entire high odd block using the same actual $\beta$ throughout. The moving-Jacobian terms on $W_e$ enter through the equivariance calculation (36)–(37); neither Schur argument replaces them by an independently chosen pairing.
