# The sharp finite observation length on every even body channel

Date: 2026-10-28. Status: frozen at the proved complete finite-observation filtration and sharp length, derived from the actual Cartan presentation and clipped U action. The incoming and signed-Green quotient remain separate. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Keep the actual operators of [the curvature note](spin-cycle-curvature.md): a fixed symplectic $L=B_0$, $M=L^2$, $\Pi=1-LM^{-1}L$, compressed ratios $U_a=M^{-1}L\ell_a$, and detectors $\Pi\ell_a$. Assume the actual edge forms span the fixed body three-space. Their observation spaces equal those of a basis $x=B_+$, $y=L$, $z=B_-$; adding $U_y=1$ does not change the word-length filtration.

## The complete sharp statement

Fix an even body channel with $b=2c$, $s\ge0$, and Sp4 multiplicity

$$
M_{s,2c}=V_{(s+2c,s)}.
$$

Its critical source has relative S degree

$$
k=s+c-1.
\tag{1}
$$

Let $\mathcal W_m\subset M_{s,2c}[k]$ be the common kernel of every actual observation

$$
\Pi x\,U_{i_1}\cdots U_{i_j},\qquad
\Pi z\,U_{i_1}\cdots U_{i_j},
\qquad 0\le j\le m,\quad i_t\in\{x,z\}.
\tag{2}
$$

For $c\ge1$, the exact minimal length for $\mathcal W_m=0$ is

$$
\boxed{m_{min}=k+1=s+c.}
\tag{3}
$$

More precisely, there is an explicit parity summand $Q^-\subset M_{s,2c}/yM_{s,2c}$ defined below. If $\pi_d:M[d]\to(M/yM)[d]$ is the quotient map, then

$$
\boxed{
\mathcal W_m
=y^m\pi_{k-m}^{-1}\bigl(Q^-[k-m]\bigr)
\quad(0\le m\le k),\qquad
\mathcal W_{k+1}=0,\qquad
\dim\mathcal W_k=c.}
\tag{4}
$$

The formula is on the complete multiplicity space and is tensored with its entire fixed Sp(E) representation. No primitive component or L-string is omitted.

For $c=0$, the separate scalar-channel calculation supplied by the lead and recorded in [the quotient note](spin-cycle-observation-quotient.md) gives

$$
\boxed{
\mathcal W_m=y^{m+1}S_{k-m-1},\qquad
m_{min}=k=s-1\quad(s\ge1).}
\tag{5}
$$

The $s=c=0$ channel has no critical source.

## The literal two-variable parity split

Use the actual body presentation with bottom generators
$e_b=u^{2c-b}v^b$, $0\le b\le2c$.
Its complete first relation is the coefficient vector of

$$
(x+2yt+zt^2)^{s+1}(u+tv)^{2c}.
\tag{6}
$$

This is the actual SL2 orbit of $x^{s+1}u^{2c}$, including its binomial normalization. Rescale the bottom generators by
$g_b=\binom{2c}{b}e_b$.
After setting $y=0$, even and odd powers of t do not mix. Hence, over $R=\mathbb C[x,z]$, the entire quotient has the exact splitting

$$
\boxed{N:=M_{s,2c}/yM_{s,2c}
=Q_{s,c}\oplus Q_{s,c-1},\qquad Q^-=Q_{s,c-1}.}
\tag{7}
$$

The first block uses $g_0,g_2,\ldots,g_{2c}$ and the second uses $g_1,g_3,\ldots,g_{2c-1}$. Define $Q_{s,p}$ for $p\ge0$ by the actual matrix

$$
R^{(p)}_{ij}(x,z)
=\binom{s+1}{j-i}x^{s+1-j+i}z^{j-i},
\quad 0\le i\le p,\quad0\le j\le s+p+1,
\tag{8}
$$

with an entry zero when $j-i\notin[0,s+1]$. Thus
$Q_{s,p}=\operatorname{coker}[R(-s-1)^{s+p+2}\xrightarrow{R^{(p)}}R^{p+1}]$.
Equation (7) is an exact presentation split, not a conclusion from Hilbert dimensions alone.

Each binary block has the pure resolution

$$
\boxed{
0\longrightarrow R(-s-p-2)^{s+1}
\longrightarrow R(-s-1)^{s+p+2}
\xrightarrow{R^{(p)}}R^{p+1}
\longrightarrow Q_{s,p}\longrightarrow0.}
\tag{9}
$$

For a direct proof, identify column coordinates $F_j$ with the binary polynomial
$F(a,b)=\sum_j\binom{s+p+1}{j}F_j a^{s+p+1-j}b^j$.
The map (8) is, up to the nonzero factorial normalization, directional differentiation $(x\partial_a+z\partial_b)^{s+1}$. Its kernel consists precisely of

$$
F(a,b)=(za-xb)^{p+1}\zeta(a,b),\qquad
\zeta\in\operatorname{Sym}^s\mathbb C^2.
\tag{10}
$$

The divisibility also holds over $R[a,b]$: the linear form $za-xb$ is primitive, so divisibility over $\mathbb C(x,z)$ descends by Gauss's lemma. This gives the free last map and proves (9). All its entries have positive degree, and the cokernel is supported at the origin.

The two-variable Koszul second homology identifies the socle with the last minimal generators shifted down by two. Consequently $Q_{s,p}$ has only one socle degree, $s+p$, of dimension $s+1$. In (7), N therefore has exactly the two socle degrees

$$
k=s+c-1\quad\text{and}\quad k+1=s+c,
\tag{11}
$$

each of dimension $s+1$. The lower one is precisely the top of $Q^-$.

## The zero-step kernel and the actual first lift

The detector $\Pi x$ kills a source v exactly when $xv$ is in $yM[k]$, and similarly for z. Thus

$$
\mathcal W_0=\pi_k^{-1}(\operatorname{Soc}N[k])
=\pi_k^{-1}(Q^-[k]).
\tag{12}
$$

An essential actual identity is

$$
\boxed{U_a(yf)=af\quad(a=x,z).}
\tag{13}
$$

It follows directly from $M^{-1}y a y f=M^{-1}y^2af$. More generally, if $v\in\mathcal W_0$, then $U_av$ is the unique quotient of $av$ by y in the actual module. Uniqueness follows from Lefschetz injection below the middle degree; there is no division in the exterior algebra.

We prove the key escape statement

$$
\boxed{\mathcal W_1\subseteq yM[k-1].}
\tag{14}
$$

Write a source in $\mathcal W_0$ as $v=w+yv_1$, with w a y-independent polynomial representative in the odd block for a class in $Q^-[k]$. The equations $xw=zw=0$ in $Q^-$ have unique first-relation lifts

$$
xw=R^{(c-1)}F_x,\qquad zw=R^{(c-1)}F_z,
\tag{15}
$$

whose coefficient degree is $c-1$. They are unique because the last syzygy begins in coefficient degree c. Their compatibility is

$$
\Gamma=zF_x-xF_z\in\ker R^{(c-1)}.
\tag{16}
$$

At this first syzygy degree, (10) represents $\Gamma$ by a unique constant $\zeta\in\operatorname{Sym}^s\mathbb C^2$. Moreover $\zeta=0$ forces the class of w to be zero: if $zF_x=xF_z$, coprimality of x and z gives $F_x=xF$, $F_z=zF$, and (15) then expresses w as a relation. This also covers $c=1$, when the would-be degree of F is negative.

The first y derivative of the actual relation (6), from the odd relation columns to the even generators, is the matrix

$$
(R_y)_{ij}
=2(s+1)\binom{s}{j-i}x^{s-j+i}z^{j-i},
\quad0\le i\le c,\quad0\le j\le s+c.
\tag{17}
$$

If $A$ is the even component of $v_1$ modulo y, the condition $U_xv,U_zv\in\mathcal W_0$ gives, in $Q_{s,c}[k]$,

$$
xA=R_yF_x,\qquad zA=R_yF_z.
\tag{18}
$$

Indeed the actual full relation is $R(0)F+yR_yF+O(y^2)=0$, so dividing $xv$ or $zv$ by y gives these even components, with the same fixed normalization. Multiplying (18) by z and x and subtracting yields
$R_y\Gamma=0$ in the even top $Q_{s,c}[k+1]$.

## The socle transfer is an isomorphism

The last assertion forces $\Gamma=0$. Here is the complete nonzero certificate, including its binomial column normalization.

For the odd last syzygy (10), use
$F(a,b)=(za-xb)^c\zeta(a,b)$
with column coordinates divided by $\binom{s+c}{j}$. Directional differentiation of order s gives

$$
(x\partial_a+z\partial_b)^sF
=s!\,\zeta(x,z)(za-xb)^c.
$$

Together with (17), this yields the exact even-output vector

$$
\boxed{
R_y\Gamma
=\frac{2(s+1)}{\binom{s+c}{c}}\,
\zeta(x,z)\,(z^c,-xz^{c-1},\ldots,(-x)^c).}
\tag{19}
$$

In particular, for $\zeta=a^s$ the input coefficients are

$$
F_j=\frac{(-1)^j\binom cj}{\binom{s+c}{j}}
z^{c-j}x^j\quad(0\le j\le c),
$$

with all later coefficients zero. This is the normalization used in (19), rather than an unnormalized list of polynomial coefficients.

The output in (19) is nonzero in the actual even quotient. At its weight s, put

$$
v_t=x^{s+t}z^{c-t}e_t,\qquad0\le t\le c,
$$

where $e_t$ now denotes the even-block generator. The c first relations at that weight are triangular and give

$$
\sum_{t=0}^j\binom{s+1}{j-t}v_t=0\quad(1\le j\le c),
\qquad
v_t=(-1)^t\binom{s+t}{t}v_0.
\tag{20}
$$

There are c independent relations on c+1 vectors, so $v_0\ne0$. Hence

$$
x^s(z^c,-xz^{c-1},\ldots,(-x)^c)
=\binom{s+c+1}{c}v_0\ne0.
\tag{21}
$$

The normalized highest-vector transfer is therefore exactly $2(s+c+1)v_0$. For the binary SL2 action, identify the even-block generator $e_t$ with $\binom ct u^{c-t}v^t$. The first map (8) is then the Cartan embedding, and the vector in (19) is $(zu-xv)^c$. It is invariant under the simultaneous binary action, so multiplication by it is an equivariant map from $\operatorname{Sym}^s\mathbb C^2$ to the even top. Its nonzero highest-vector value makes it injective; the even top has the same dimension $s+1$. Thus the actual odd-socle to even-socle transfer is an isomorphism.

It follows from (18)–(19) that $\Gamma=0$, hence w is zero in $Q^-$, proving (14). This is the extra-step calculation that is not implied merely by the two-socle Hilbert profile.

## Induction through every source string

We now prove (4). From (14), every source in $\mathcal W_m$, $m\ge1$, is divisible by y. Suppose inductively $\mathcal W_m\subseteq y^mM[k-m]$, and take $v\in\mathcal W_{m+1}$. Write $v=yw$. By (13), $xw,zw\in\mathcal W_m$, hence both are divisible by $y^m$.

Reduce modulo y. The class of w has degree $k-1$, below both socle degrees in (11), so $x\bar w=z\bar w=0$ forces $\bar w=0$. Divide w by y and repeat. At every stage the degree remains below k, and cancellation of y is valid by actual Lefschetz injection below the middle. This proves

$$
\mathcal W_m\subseteq y^mM[k-m].
\tag{22}
$$

For a source $v=y^mw$, all observations of length less than m vanish automatically. At length m, (13) identifies every word with ordinary multiplication by its x,z monomial. The last detector therefore vanishes for all words precisely when

$$
(x,z)^{m+1}\bar w=0
\quad\text{in }N[k+1].
\tag{23}
$$

The odd summand of N has top degree k, so it always satisfies (23). The even summand is level with its only socle at degree $k+1$: any nonzero element of degree $k-m$ has some degree-$(m+1)$ multiple that reaches a nonzero socle vector. Thus (23) holds exactly when $\bar w$ lies in the odd summand. This proves the equality in (4).

For $m=k$, the remaining space is $y^k$ times the c odd bottom generators. Lefschetz injection makes it nonzero of dimension c. At $m=k+1$, (22) has negative source degree and is zero. This proves sharpness in (3), for every s and every $c\ge1$.

## The h-minus-one observation on the complete critical body

Restore the actual body labels $s=h+1-a-2c$. The sharp lengths are

$$
\boxed{
m_{\min}=
\begin{cases}
h-a,&c=0,\ s\ge1,\\
h+1-a-c,&c\ge1.
\end{cases}}
\tag{24}
$$

Therefore every channel with $a+c\ge2$ is observed by words of length at most $h-1$; the scalar channel $(a,c)=(1,0)$ is also observed at that length. The only missed multiplicity lines in the whole critical source are

$$
\boxed{
\mathbb C L^h\quad\text{in body type }0,
\qquad
L^{h-1}\mathbb C g_1\quad\text{in body type }(1,1).}
\tag{25}
$$

The second is the c=1 odd bottom line. Thus the full common observation kernel at length $h-1$ has exactly one invariant copy and one copy of $\Lambda^2_0E$. The sibling's quotient note separately handles the invariant missed line on the actual trace-free incoming source; that conclusion is not rederived here.

This theorem concerns the complete family of body observations (2). The actual curvature formula uses a specific signed combination of such observations followed by its Green correction and source change. Nothing in (3)–(25) asserts that its vanishing forces every detector to vanish. The incoming gradient image, canonical source, and cancellation intersection are retained separately in [the actual observation-quotient interface](spin-cycle-observation-quotient.md).

No finite physical instance, numerical rank calculation, generic-matrix replacement, RESULT edit, or commit was used.
