# Higher exterior primitives and an incoming Koszul ladder

Date: 2026-10-20. Author: Lacia research team.

Status: new deduction with a complete argument below, awaiting independent review. The general theorem assumes a lower cohomology gap; inherited nonic concentration supplies that premise for the degree-11 action theorem on 31 or more variables. The abstract reconstruction permits arbitrarily many incoming layers for its auxiliary odd coefficients, while the physical application stays below the second incoming layer of the physical coefficient. No new unconditional RC parameter or universal concentration theorem is claimed.

The later [every-parity correction theorem](unified-correction-route.md) removes the matching and auxiliary-tuple conditions from the physical application, permits even star degree, and treats every coefficient degree from $r$ through $q-1$. The incoming Koszul construction below remains a proved auxiliary mechanism and records how the earlier result was obtained.

## Result

Let $q,r$ be odd, $r\ge3$, let $t\ge1$, and put $p=q+t$. Assume

\[
q\ge3r,\qquad 2r+t\le q-1,\qquad n\ge2p+q.
\tag{1}
\]

Write

\[
k=q-1-r,\quad u=n-k,\quad
R=\binom{u-q-t}{r},\quad m=r+t+1,\quad
M=\lfloor u/r\rfloor,\quad d=t\bmod r.
\tag{2}
\]

Suppose also that

\[
u\ge rm,\qquad
M(R-1)<(M-m+1)\binom ur,\qquad
R-1<\binom{u-r-t}{r}-\binom ud+1.
\tag{3}
\]

If a generic $q$-form on $n-1$ variables has $H^j=0$ for every $j<p$, then there is a nonempty open in the full coefficient space $\Lambda^q\mathbb C^n$, chosen before $\alpha$, on which every

\[
\alpha\in\Lambda^pW\setminus\beta\Lambda^tW
\]

satisfies

\[
\operatorname{codim}
\{\gamma\in\Lambda^{q-1}W:
       \alpha\gamma\in\beta\Lambda^{p-1}W\}\ge R.
\tag{4}
\]

The form $\alpha$ need not be a cycle. At the wall $n=2p+q$, the bound is

\[
R=\binom{q+t+r+1}{r}.
\tag{5}
\]

Examples satisfying all displayed inequalities are:

| $q$ | $t=p-q$ | $r$ | $p$ | Wall $n$ | Bound $R$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 2 | 3 | 11 | 31 | 455 |
| 11 | 2 | 3 | 13 | 37 | 680 |
| 11 | 3 | 3 | 14 | 39 | 816 |
| 11 | 4 | 3 | 15 | 41 | 969 |
| 13 | 2 | 3 | 15 | 43 | 969 |
| 17 | 3 | 5 | 20 | 57 | 65,780 |
| 21 | 5 | 5 | 26 | 73 | 201,376 |
| 27 | 10 | 5 | 37 | 101 | 962,598 |

The rows with $t\ge r$ require the incoming Koszul ladder below: a single auxiliary odd coefficient does not act injectively on the correction degree. The lower-gap premise in (4) is known for the nonic row, so its action-rank bound is unconditional. That premise has not been proved at all the other displayed parameters. None of these action bounds alone adds a parameter to the unconditional RC coverage table.

## A uniform cubic-star range

For $r=3$, all numerical conditions above hold throughout

\[
q\ge9\text{ odd},\qquad
1\le t\le q-7,\qquad n\ge2(q+t)+q.
\tag{5a}
\]

Consequently, under the same explicit lower-gap premise, the coefficient action of every nonboundary degree-$(q+t)$ form has rank at least

\[
\binom{n-2q-t+4}{3},
\quad\text{or}\quad\binom{q+t+4}{3}\text{ at the wall}.
\tag{5b}
\]

Here is a uniform check, rather than an extrapolation from a finite scan. Put $p=q+t$ and $u=n-q+4\ge2p+4$. The condition $t\le q-7$ implies $t+3\le(p-1)/2$ and $u\ge3(t+4)$. With $M=\lfloor u/3\rfloor$ and $R=\binom{u-p}{3}$,

\[
\begin{aligned}
M\left(1-\frac{R}{\binom u3}\right)
&\ge\frac{u-2}{3}\left(1-\left(1-\frac pu\right)^3\right)\\
&=p\left(1-\frac2u\right)
     \left(1-\frac pu+\frac{p^2}{3u^2}\right)\\
&\ge\frac{p(p+1)}{2(p+2)}
 >\frac{p-1}{2}\ge t+3.
\end{aligned}
\]

This gives the full-packing inequality in (3). For the final incidence, put $B=\binom{u-t-3}{3}$. The hockey-stick identity and $q-3\ge6$ give

\[
B-R\ge(q-3)\binom{u-p}{2}
\ge6\binom{u-p}{2}>\binom u2
\ge\binom u{t\bmod3}.
\]

The strict inequality follows from $u-p\ge(u+4)/2$. Finally, (1) is $q\ge9$ and $t\le q-7$, which are already supplied. This proves (5a)–(5b) in every ambient dimension in the stated range. For $q=11$, it reaches $p=12,13,14,15$ conditionally, with respective wall bounds $560,680,816,969$. It does not provide the required lower-gap premise or a wall witness at the missing degrees.

## An unconditional nonic action bound

Take $q=9$, $r=3$, $t=2$, and $p=11$. The accepted nonic RC theorem on $30$ variables gives $H^j=0$ for every $j\le10$, since $2j-30<-9$ there. Spectators preserve this lower gap. Hence the premise of (4) is established for every $n\ge31$, and on a full coefficient open every nonboundary degree-11 form satisfies

\[
\operatorname{codim}
\{\gamma\in\Lambda^8W:
       \alpha\gamma\in\beta\Lambda^{10}W\}
\ge\binom{n-16}{3}.
\tag{5c}
\]

At $n=31$, the bound is $\binom{15}{3}=455$. For an explicit check of the newly admitted endpoint, $u=26$, $m=6$, $M=8$, and

\[
8(455-1)=3632<3\binom{26}{3}=7800,
\qquad
\binom{21}{3}-455=875>\binom{26}{2}=325.
\]

The generic incoming space in degree $11$ is the actual image $\beta\Lambda^2W$. Multiplication by $\beta$ in degree $2$ is injective on the established lower-gap open, so its dimension is exactly

\[
I_{11}(31)=\binom{31}{2}=465.
\]

It follows that any one actual nonic coefficient on $31$ variables with

\[
\dim\ker\bigl(\beta:\Lambda^{11}W\longrightarrow\Lambda^{20}W\bigr)
\le465+455=920
\tag{5d}
\]

would settle the first uncovered nonic dimension $N=32$. To see this, its rank condition defines a nonempty open that intersects the coefficient open of (5c) and the lower-gap open. On that intersection, removing the full incoming space gives $h_\beta^{11}\le455$. The actual one-variable cone for $C=\beta+x\gamma$ has $H_C^{11}$ equal to the kernel of the induced map

\[
\gamma:H_\beta^{11}\longrightarrow H_\beta^{19},
\]

because $H_\beta^{10}=0$. For each nonzero class, (5c) gives coefficient codimension at least $455$ for its annihilation. Incidence over the projective class space, of dimension at most $454$, therefore supplies a coefficient $\gamma$ making this map injective. Lower degrees vanish by the same cone and the established lower gap; top-wedge duality then gives the complete RC profile at $N=32$.

No coefficient satisfying (5d) is supplied here. The unconditional result is the action-rank lower bound; $920$ is its sufficient raw-kernel target, including the incoming dimension $465$ exactly once.

## Source

The [existing odd-star theorem](higher-star-route.md) treats the vector correction $t=1$. The present argument extends its reconstruction to exterior corrections and gives an explicit finite ladder that retains auxiliary incoming spaces. The support-division and global-lifting mechanism follows the actual incoming-quotient method of the pinned upstream [all-layer quotient Koszul theorem](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/all-layer-quotient-koszul-and-fourth-band-star-rank.md), especially Sections 3, 5–7, and 10. The full source was read for this deduction.

The pinned upstream [uniform line-quotient construction, Section 2](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md) supplies a full coefficient open with injection through degree $s$ on every line quotient in dimension at least $q+2s+3$, for $s\le q-1$. For the separate general-support compatibility injection, the accepted [full RC theorem through $3q+2$](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/degree-q-vanishing-full-rc-through-3q-plus-two.md) gives a smaller even-dimensional seed: degree-$j$ injection for $j<q$ on $q+2j+1$ variables. The latter removes one variable from the compatibility requirement and allows $q=3r$.

## An arbitrary large odd-form space supplies a tuple

Let $U$ have dimension $u$, let $E=\Lambda U$, and let $K\subset E^r$ have codimension $c$, with $r$ odd. Fix $t\ge0$ and set

\[
a=\lfloor t/r\rfloor+1,\qquad
m=r+t+1,\qquad M=\lfloor u/r\rfloor,\qquad d=t-(a-1)r<r.
\]

Assume

\[
u\ge rm,\qquad Mc<(M-m+1)\binom ur.
\tag{6}
\]

A diagonal Grassmannian degeneration of $K$ gives a monomial subspace $K_0$ of the same dimension. Select uniformly an ordered collection of $M$ disjoint $r$-subsets of a basis of $U$. Each member is marginally uniform among all $\binom ur$ possibilities. The expected number present in $K_0$ is $M(1-c/\binom ur)>m-1$. Since this number is integer valued, some collection contains at least $m$ present members. Thus $K_0$ contains $m$ disjoint monomials $z_1,\ldots,z_m$. Averaging a full packing, instead of only the required $m$ blocks, is a useful strengthening of the earlier matching criterion.

Choose $a$ general linear combinations $\omega_1,\ldots,\omega_a$ of these monomials so that every square minor of their coefficient matrix is nonzero. Put

\[
\Omega_j=\omega_1\cdots\omega_j,\qquad
I_j=(\omega_1,\ldots,\omega_j)\subset E.
\]

For this tuple,

\[
\ker(\Omega_j:E^e\longrightarrow E^{e+jr})=I_j^e
\quad\text{whenever }e<m-j+1.
\tag{7}
\]

To prove (7), decompose the exterior algebra of each $r$-dimensional block as

\[
\Lambda(\text{block})
  =\operatorname{span}\{1,z_i\}\oplus
    \bigoplus_{b=1}^{r-1}\Lambda^b(\text{block}).
\]

The first summand is an exterior algebra on the odd generator $z_i$; the second is annihilated by $z_i$. Decompose the full tensor product according to which blocks use the first summand. If at least $j$ blocks are active, the nonzero-minor condition makes the restrictions of $\omega_1,\ldots,\omega_j$ independent odd generators. That summand is free over their exterior algebra, where the kernel of their top product is exactly their generated ideal. If fewer than $j$ blocks are active, at least $m-j+1$ blocks contribute a positive exterior degree, so this summand has no element in degree $e<m-j+1$. Spectator variables cannot lower this degree. This proves (7).

Only finitely many instances of (7) will be needed. Each is an open condition on a tuple: universally $I_j^e\subset\ker\Omega_j$, and equality is equivalent to

\[
\operatorname{rank}\Bigl[\bigoplus_{i=1}^j E^{e-r}
                  \xrightarrow{(\omega_i)}E^e\Bigr]
 +\operatorname{rank}(\Omega_j:E^e\to E^{e+jr})=\dim E^e.
\tag{8}
\]

The left side never exceeds the right side and is lower semicontinuous. Lift the seed tuple regularly through the degeneration of $K$. The finite intersection of the opens (8) contains its special fiber and hence some nonzero fiber. Transporting by the diagonal transformation gives a tuple in the original $K$ with the same identities. This argument applies to every $K$ satisfying (6); $K$ is not assumed general.

## Reconstruction with every auxiliary incoming term

Suppose, in addition to (6), that

\[
c<\binom{u-r-t}{r}-\binom ud+1.
\tag{9}
\]

Every linear map

\[
F:K\longrightarrow E^{r+t},\qquad
\eta F(\theta)=-\theta F(\eta)
\tag{10}
\]

has the form

\[
F(\eta)=\eta w
\quad\text{for one unique }w\in E^t.
\tag{11}
\]

Use the preceding construction with the finite instances

\[
e=D_{j-1}=r+t-(j-1)r
\quad\text{and}\quad e=D_{j-1}-r,
\qquad1\le j\le a.
\tag{12}
\]

Both degrees are smaller than $m-j+1$. The identity (7) implies exactness of multiplication by $\omega_j$ on $A_{j-1}=E/I_{j-1}$ at these degrees. Indeed, if $\omega_j f\in I_{j-1}$, then $\Omega_jf=0$; (7) gives $f\in I_j=I_{j-1}+\omega_jE$. This retains the full incoming ideal instead of declaring $\omega_j$ injective.

Set $F^0=F$. Inductively suppose that $F^{j-1}:K\to A_{j-1}^{D_{j-1}}$ is compatible as in (10). Its diagonal value gives $\omega_jF^{j-1}(\omega_j)=0$. Exactness supplies

\[
F^{j-1}(\omega_j)=\omega_j a_{j-1},
\qquad a_{j-1}\in A_{j-1}^{t-(j-1)r}.
\]

Subtract the compatible map $\eta\mapsto\eta a_{j-1}$. The residual vanishes at $\omega_j$, so its compatibility with $\omega_j$ puts every value in the image of multiplication by $\omega_j$. Exactness at degree $D_{j-1}-r$ makes its inverse unique modulo $\omega_j$. This defines a linear map

\[
F^j:K\longrightarrow A_j^{D_j},\qquad D_j=D_{j-1}-r.
\]

Compatibility descends: for arbitrary lifts $v_\eta$ of $F^j(\eta)$, the preceding compatibility says

\[
-\omega_j\bigl(\eta v_\theta+\theta v_\eta\bigr)=0
\quad\text{in }A_{j-1}.
\]

The term in parentheses has degree $D_{j-1}$. Exactness there puts it in the ideal generated by $\omega_j$, so it vanishes in $A_j$. The minus sign comes from commuting the two odd degree-$r$ factors.

Reassemble these $a$ stages in the original exterior algebra. Multiplication by $\Omega_{j-1}$ kills every ambiguity in $I_{j-1}$, and $\Omega_{j-1}\eta=(-1)^{j-1}\eta\Omega_{j-1}$. Thus

\[
F(\eta)=\eta w+\Omega_a v(\eta),
\qquad
w=\sum_{j=1}^a(-1)^{j-1}\Omega_{j-1}\widetilde a_{j-1}
\in E^t.
\tag{13}
\]

Here $v:K\to E^d$ is literal: its final quotient has degree $d<r$, where $I_a^d=0$. The last instance of (7) also says that $\Omega_a:E^d\to E^{r+t}$ is injective. The diagonal compatibility in (13) gives

\[
\Omega_a\eta v(\eta)=0.
\tag{14}
\]

For any $0\ne x\in E^d$, the form $\Omega_ax$ is nonzero of degree $r+t$. Its multiplication on $E^r$ has rank at least $B=\binom{u-r-t}{r}$, by choosing one nonzero monomial coefficient and inputs on its coordinate complement. Restriction to $K$ lowers this by at most $c$. The incidence of $(\eta,[x])$ satisfying $\Omega_a\eta x=0$ therefore has dimension at most

\[
\dim K-B+c+\binom ud-1<\dim K.
\]

Its projection is closed since the second factor is projective. A nonempty open of $\eta\in K$ consequently makes $\Omega_a\eta:E^d\to E^{2r+t}$ injective. Equation (14) forces $v$ to vanish there and hence everywhere by linearity. This proves existence in (11). For uniqueness, a nonzero $w\in E^t$ has multiplication rank at least $\binom{u-t}{r}>c$ on $E^r$, so it cannot annihilate $K$.

## Physical primitive division

Under (1), the accepted line-injection seed gives a common full coefficient open on which $\beta\bmod L$ is injective in degree $t-1$ for every line $L\subset W$. The lower-gap premise gives exactness in degree $p-1$ on $W$ and a nonempty good-line open

\[
\mathcal G=\{L:H_{\beta\bmod L}^{p-1}=0\}.
\]

For a fixed $\alpha$ and division domain $D$ in (4), actual exactness defines

\[
P:D\longrightarrow
 \Lambda^{p-1}W/(\beta\Lambda^{t-1}W),
\qquad \beta P(\gamma)=\alpha\gamma.
\tag{15}
\]

No incoming term is discarded in (15).

Let $A$ be a $k$-plane meeting $\mathcal G$, choose $a_A\in\det A\setminus0$, and let

\[
K_A=\{\eta\in\Lambda^r(W/A):a_A\eta\in D\}.
\]

Its codimension is at most $\rho=\operatorname{codim}D$. For each $\eta$, reduce a representative $\widetilde P(a_A\eta)$ modulo a good line $L\subset A$. Its product with $\beta\bmod L$ vanishes, so it equals $(\beta\bmod L)v_L$ with $\deg v_L=t-1$. Every-line injection makes this multiplier unique and gives a constant-rank subbundle on $\mathbb P(A)$. The equality, initially on the good-line open, extends to every line. Its inverse is a regular section of $\Lambda^{t-1}Q_W$ on $\mathbb P(A)$.

The projective-space exterior Euler sequence gives surjectivity

\[
\Lambda^{t-1}W\longrightarrow
 H^0(\mathbb P(A),\Lambda^{t-1}Q_W).
\]

Thus the multipliers lift to one $v\in\Lambda^{t-1}W$, and $\widetilde P(a_A\eta)-\beta v$ is divisible by every line of $A$, hence by $a_A$. This gives

\[
P(a_A\eta)=a_AF_A(\eta)
\pmod{\beta\Lambda^{t-1}W},\qquad
F_A:K_A\longrightarrow\Lambda^{r+t}(W/A).
\tag{16}
\]

The map $F_A$ is unique. If $\beta v$ is divisible by $a_A$, every-line injection forces $v$ to be divisible by $a_A$. But $t-1<k$, by (1), so $v=0$. In particular the star image has zero intersection with the full incoming space and forms a subbundle of the constant quotient in (15). This is a literal primitive obtained from the actual quotient, rather than an arbitrary local section.

For a general $A$, impose injection of $\beta_A$ in degree $j=2r+t$. The accepted full RC range supplies this injection on the even seed dimension

\[
n_0=q+2j+1\le3q-1,\qquad 2j-n_0=-q-1.
\]

Indeed $j<q$, so $H^j=0$ there means literal injection with no incoming space. The same coefficient is injective in every lower degree, and adding spectators preserves these injections. Consequently the desired compatibility injection defines a nonempty full coefficient open whenever

\[
u\ge2q+2t+r+1\ge q+2(2r+t)+1.
\]

The last inequality is precisely $q\ge3r$. Projection to a fixed support quotient is surjective on coefficient spaces, so the fixed-support injection open gives injection for a general $A$ before $\alpha$ is chosen. The quotient equation from (15) is

\[
\alpha_A\eta=(-1)^{k(p-q)}\beta_AF_A(\eta)
             =(-1)^t\beta_AF_A(\eta),
\tag{17}
\]

because $k=q-1-r$ is odd. Its two products with $\eta,\theta$, using that $r$ is odd, give

\[
\beta_A\bigl(\eta F_A(\theta)+\theta F_A(\eta)\bigr)=0.
\]

The imposed injection makes this literal compatibility. If $\rho<R$, conditions (3) permit the preceding reconstruction on every general star. It gives a unique rational section $w_A$ of $\Lambda^tQ$ with $F_A(\eta)=\eta w_A$.

## Extension and the rank contradiction

The bad supports contained entirely in the complement of $\mathcal G$ have codimension at least $k$ in $\operatorname{Gr}(k,W)$, by the independent-frame argument used in the odd-star note. Here $k\ge2r-1\ge5$. Hence every divisor has a generic point where (16) is regular.

At that divisor's DVR, the saturated star-kernel sheaf and its quotient are free, and its special fiber $K_0$ has codimension at most $\rho$. A pole of $w_A$ would have a nonzero leading coefficient $w_0\in\Lambda^tQ_0$ annihilated by every $\eta\in K_0$. The elementary monomial rank bound gives

\[
\operatorname{rank}(w_0:\Lambda^rQ_0\to\Lambda^{r+t}Q_0)
 \ge\binom{u-t}{r}>R>\rho,
\]

a contradiction. Thus $w_A$ extends across every divisor and then across the smooth Grassmannian. The usual exterior-quotient Borel–Weil identity gives

\[
H^0(\operatorname{Gr}(k,W),\Lambda^tQ)=\Lambda^tW.
\]

Therefore $w_A$ is the projection of one fixed $w\in\Lambda^tW$.

Since $\eta$ has odd degree $r$, equation (17) and $F_A(\eta)=\eta w_A=(-1)^t w_A\eta$ give

\[
(\alpha-\beta w)_A\eta=0\quad(\eta\in K_A).
\]

The form $\zeta=\alpha-\beta w$ is nonzero. Its degree-$r$ multiplication on a general quotient has rank at most $\rho$. This is a closed determinantal condition, so it holds on every quotient by a $k$-plane. Some such quotient preserves a nonzero monomial coefficient of $\zeta$, and its multiplication rank is at least

\[
\binom{u-p}{r}=R.
\]

This contradicts $\rho<R$ and proves (4).

## A bridge for physical incoming quotients

There is an additional algebraic observation relevant beyond the range (1), but it does not yet complete that extension. Let $b\in\Lambda^qU$ and $\omega\in\Lambda^rU$ be odd, with $r<q$. If

\[
H_\omega^i(U)=0\quad(0\le i\le j),\qquad
H_b^i(U)=0\quad(0\le i\le j+2r-q),
\tag{18}
\]

then multiplication by $\omega$ on $E/(b)$ is exact in degree $j$.

Indeed, a quotient cycle has representatives satisfying $\omega f=bg_1$, with $\deg f=j$ and $\deg g_1=j+r-q$. Anticommutation gives $b\omega g_1=0$. The $b$-gap permits $\omega g_1=bg_2$, and recursively

\[
\omega g_i=bg_{i+1},\qquad \deg g_i=j+i(r-q).
\]

The first $b$-exactness use is degree $j+2r-q$ and later degrees decrease by $q-r$. The ladder terminates in negative degree. Working backward with $\omega$-exactness gives $f+bv=\omega z$, hence exactness in the actual quotient. This argument includes every incoming $b$-boundary and does not assume injection of $b$ in an incoming degree.

To use this bridge for universal RC, one still needs suitable auxiliary tuples inside each possible large division domain, with all required relative exactness and product-rank properties after quotienting by the fixed physical coefficient $b$. The monomial degeneration above moves the tuple but does not preserve a prescribed $b$. The block proof therefore cannot silently be applied in $E/(b)$. In addition, when $t\ge r$, a proposed product injection on $\Lambda^tU$ already fails because of the actual incoming $\eta\Lambda^{t-r}U$; the finite ideal ladder is essential. These are concrete remaining requirements, not assertions that the unrestricted quotient problem has been solved.
