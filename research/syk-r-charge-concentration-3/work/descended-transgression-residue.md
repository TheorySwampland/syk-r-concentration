# Fixed primitive residue and the complete shifted row

Date: 2026-10-28. Status: the correlated primitive, zero-curvature rigidity, shifted-row recurrence, and complete product expansion below are proved. They do not prove that the full all-multiplier lift is faithful on the descended source. The ordinary critical-torsion theorem is accepted input, with its independent review still pending. No finite parameter instance or numerical rank was used.

The unit entry was reread in full. The actual ordinary presentation and product-transgression reduction are in [koszul-current-presentation.md](koszul-current-presentation.md) and [koszul-critical-relation.md](koszul-critical-relation.md). The new ordinary termination theorem is [koszul-bessel-termination.md](koszul-bessel-termination.md). The normalization quotient used here is the one in [normalization-jet-complex.md](normalization-jet-complex.md); its ordinary two-cycle ambiguity is retained throughout.

## The fixed primitive after ordinary closure

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
b_r=\sum_{i+j=r}a_i a_j,\qquad \alpha(B_r)=b_r.
$$

Let $K$ be the actual Koszul complex on $b_0,\ldots,b_n$, with

$$
\delta(e_r\wedge e_s)=b_r e_s-b_s e_r.
$$

For a homogeneous source $Q(g_0,\ldots,g_{n+1})$ of degree n, write

$$
Q(G(a,x))=\sum_{r=0}^{n}f_r(Q)(a)x^r,
\qquad G_j(a,x)=a_j-xa_{j-1},
$$

with missing a-indices zero. Set

$$
c_r(Q)=\frac{(-1)^r}{\binom{2n}{r}}f_r(Q),\qquad
z_Q=\sum_{r=0}^{n}c_r(Q)e_r.
\tag{1}
$$

The square-power isomorphism is $\alpha_n:S_n\xrightarrow{\sim}R_{2n}$. For $h\in R_n$, the actual lift is

$$
\Theta_h(Q)=\sum_{r=0}^{n}B_r\alpha_n^{-1}(hc_r(Q)).
\tag{2}
$$

Suppose every polynomial in (2) is zero. Then $hz_Q$ is an ordinary boundary for every $h\in R_n$. In particular, the ordinary class of $z_Q$, of internal degree $n+2$, is killed by $a_n^n$. The accepted ordinary termination theorem therefore gives one fixed primitive

$$
\boxed{z_Q=\delta p_Q,\qquad
p_Q\in R_{n-2}\otimes\Lambda^2E_0.}
\tag{3}
$$

This removes the ordinary first-homology obstruction. It does not put the coefficients of any multiple of $p_Q$ in the square-coordinate image.

Put

$$
A_{n-1}=\alpha_{n-1}(S_{n-1}),\qquad
D_{n-1}=R_{2n-2}/A_{n-1},
$$

and let $\pi$ denote coefficientwise projection to $D_{n-1}$. Equivalently, the full residue realization is

$$
\pi_n(v)=\left.\alpha_n^{-1}(b_0v)\right|_{B_0=0}.
\tag{4}
$$

Let $Z_2(2n-2)$ denote ordinary Koszul two-cycles whose coefficients have degree $2n-2$. Define

$$
\mathcal C_n=
\frac{D_{n-1}\otimes\Lambda^2E_0}
{\pi\bigl(Z_2(2n-2)\bigr)}.
\tag{5}
$$

This quotient includes both higher Koszul boundaries and the image of ordinary $\operatorname{Tor}_2$ in the normalization sequence. In particular it does not replace that sequence by its numerator alone. For the one primitive in (3), the exact remaining condition is

$$
\boxed{\Theta_h(Q)=0\ \Longleftrightarrow\ [\pi(hp_Q)]=0
\text{ in }\mathcal C_n.}
\tag{6}
$$

Indeed, a zero lift is equivalent to an allowed primitive $p_h$ with coefficients in $A_{n-1}$. Then $p_h-hp_Q$ is an actual ordinary two-cycle. Conversely such a two-cycle repair produces an allowed primitive. Every multiplier h is retained in (6).

There is an explicit linear choice of allowed primitive when (2) vanishes. Write

$$
H_{h,r}=\alpha_n^{-1}(hc_r),\qquad
\mathcal H_h=\sum_rH_{h,r}e_r,
$$

and use the polynomial exterior derivative $d_B$. Euler's identity and $\sum B_rH_{h,r}=0$ give

$$
\boxed{\delta_B\left(\frac{1}{n+1}d_B\mathcal H_h\right)=\mathcal H_h.}
\tag{7}
$$

Applying $\alpha$ to the coefficients in (7) gives $p_h$. Thus a linear repair family always exists under the all-lift hypothesis, but its coefficients need not be multiples of one fixed two-cycle.

## The actual transgression has a correlated primitive

This identity records how the earlier product-transgression image enters (6). It remains valid independently of the ordinary termination theorem.

For $1\le i\le n$, put

$$
\mu_i=\sum_{r=0}^{i}(3r-2i)a_{i-r}e_r,
\qquad
\eta_i=\sum_{r=1}^{i-1}(3r-2i)a_{i-r}e_r,
$$

so that

$$
\overline\mu_i:=\mu_i+2i a_i e_0=\eta_i+i a_0e_i.
$$

Set $L_{ij}=i a_i\mu_j-j a_j\mu_i$. Its $e_0$ coefficient is zero, and

$$
\mu_i\wedge\mu_j=-2e_0\wedge L_{ij}
+\overline\mu_i\wedge\overline\mu_j.
\tag{8}
$$

Since the product on the left is a two-cycle,

$$
\boxed{\delta(\overline\mu_i\wedge\overline\mu_j)=2b_0 L_{ij}.}
\tag{9}
$$

Consequently, if a literal representative has the complete decomposition

$$
z=\sum_{2\le i<j\le n}F_{ij}a_0L_{ij}+\delta k,
\qquad F_{ij}\in R_{n-3},\quad
k\in R_{n-2}\otimes\Lambda^2E_0,
$$

then the single chain

$$
\boxed{
T=a_0k+\frac12\sum_{i<j}F_{ij}
(\eta_i+i a_0e_i)\wedge(\eta_j+j a_0e_j)
\quad\text{satisfies}\quad\delta T=a_0z.}
\tag{10}
$$

For every $h=a_0\ell$, $\ell\in R_{n-1}$, the corresponding ordinary primitive is therefore $\ell T$. Formula (10) keeps all a-coefficient dependence in $F_{ij}$ and k. Its three displayed layers are the constant product $\eta_i\wedge\eta_j$, the mixed terms, and the $a_0^2ij e_i\wedge e_j$ term; none can be dropped. The range is empty when no indices or nonnegative coefficient degrees occur. After (3), these products no longer need to be treated as potentially nonzero ordinary critical classes.

## A zero-curvature repair would force zero

For a fixed primitive p in (3), choose repairs linearly in h:

$$
p_h=hp+q_h\in A_{n-1}\otimes\Lambda^2E_0,
\qquad q_h\in Z_2(2n-2).
\tag{11}
$$

Their coefficient-variable curvature is the actual two-cycle

$$
\mathfrak R_{ij}(u)=a_iq_{a_ju}-a_jq_{a_iu},
\qquad u\in R_{n-1}.
\tag{12}
$$

**Proposition.** If a family (11) can be chosen with every expression (12) equal to zero as a polynomial chain, then $z_Q=0$, and hence $Q=0$.

**Proof.** A linear map $h\mapsto q_h$ on $R_n$ satisfying (12) is multiplication by one fixed polynomial chain q. To see this, compare monomials after inverting $a_0$. Repeatedly replacing a factor $a_j$ by $a_0$ gives

$$
q_h=\frac{h}{a_0^n}q_{a_0^n}.
$$

Taking $h=a_j^n$ for $j\ne0$ and using coprimality shows that $a_0^n$ divides every coefficient of $q_{a_0^n}$. Thus q is polynomial, has coefficient degree $n-2$, and $q_h=hq$ for every h. Since every $q_h$ is a two-cycle, so is q.

Equation (11) now gives $h(p+q)\in A_{n-1}\otimes\Lambda^2E_0$ for every $h\in R_n$. The accepted scalar level-conductor lemma in [rectangle-conormal-closure.md](rectangle-conormal-closure.md) applies separately to each coefficient of $p+q$, giving $p+q=0$. Hence $z_Q=\delta p=0$. Injectivity of the full root-incidence substitution gives $Q=0$. $\square$

The proposition does not prove that the repairs admit zero curvature. Changes of repair by two-cycles already lying in $A_{n-1}\otimes\Lambda^2E_0$ change (12). Thus a remaining counterclass would require a nonzero curvature for every admissible repair choice; a splitting of finite-dimensional vector spaces alone does not remove it.

## Exact source and multiplier differential

Define the coefficient raising derivations

$$
\mathsf D_a=\sum_{j=0}^{n-1}(j+1)a_{j+1}\partial_{a_j},\qquad
\mathsf D_B=\sum_{j=0}^{2n-1}(j+1)B_{j+1}\partial_{B_j},
$$

$$
\mathsf D_g=\sum_{j=0}^{n}(j+1)g_{j+1}\partial_{g_j}.
\tag{13}
$$

They are the actual binary-form derivations: $\mathsf D_a b_r=(r+1)b_{r+1}$, so $\alpha\mathsf D_B=\mathsf D_a\alpha$. Coefficientwise inversion at degree n consequently intertwines them.

For the full incidence source, direct differentiation gives

$$
\mathsf D_aG_j=\mathsf D_gG_j+xG_j-x^2\partial_xG_j.
$$

Since Q has coefficient degree n, this proves

$$
\mathsf D_aQ(G)= (\mathsf D_gQ)(G)+nxQ(G)-x^2\partial_xQ(G),
$$

and therefore

$$
\boxed{\mathsf D_af_r(Q)=f_r(\mathsf D_gQ)+(n-r+1)f_{r-1}(Q).}
\tag{14}
$$

Missing f-indices are zero. In particular, the would-be $x^{n+1}$ coefficient cancels exactly. Formula (14) keeps the derivative of the original source Q; it is not a formula with Q held constant.

## Every shifted row and its endpoint

For $0\le s\le n$, define

$$
\Theta_h^{(s)}(Q)=
\sum_{r=0}^{n}
\frac{(-1)^{r+s}B_{r+s}}{\binom{2n}{r+s}}
\alpha_n^{-1}(hf_r(Q)).
\tag{15}
$$

Thus $\Theta^{(0)}$ is the actual lift (2). These shifted rows use every $r+s$ coefficient through $2n$.

**Theorem.** For $0\le s<n$,

$$
\boxed{
\mathsf D_B\Theta_h^{(s)}(Q)
=\Theta_{\mathsf D_ah}^{(s)}(Q)
+\Theta_h^{(s)}(\mathsf D_gQ)
+(s-n)\Theta_h^{(s+1)}(Q).}
\tag{16}
$$

At $s=n$ the last term is absent and the same identity holds with coefficient zero.

**Proof.** Apply $\mathsf D_B$ to both the explicit $B_{r+s}$ factor and its coefficient in (15). The latter derivative is the inverse image of

$$
(\mathsf D_ah)f_r+h\mathsf D_af_r.
$$

Use (14). After reindexing its $f_{r-1}$ term, the contribution to the next shifted row has coefficient $n-r$. Differentiation of the explicit B factor gives coefficient $-(2n-r-s)$ in that same normalization, because

$$
\mathsf D_B\left(\frac{B_k}{\binom{2n}{k}}\right)
=(2n-k)\frac{B_{k+1}}{\binom{2n}{k+1}}.
$$

Their sum is $s-n$, independent of r. At $s=n$, the top explicit coordinate is $B_{2n}$ and its derivative is zero, so no coefficient beyond the actual range is introduced. $\square$

Let an operator on bilinear row maps be

$$
(\mathsf TF)(Q,h)
=F(\mathsf D_gQ,h)+F(Q,\mathsf D_ah)-\mathsf D_BF(Q,h).
$$

The three slot actions commute. Thus (16) has the complete finite iteration

$$
\boxed{\Theta^{(s)}=\frac{\mathsf T^s\Theta^{(0)}}{(n)_{\underline s}},
\qquad0\le s\le n,}
\tag{17}
$$

or explicitly

$$
\boxed{
\Theta_h^{(s)}(Q)=
\sum_{i+j+k=s}
\frac{(-1)^k s!}{i!j!k!(n)_{\underline s}}
\mathsf D_B^k\Theta_{\mathsf D_a^j h}^{(0)}(\mathsf D_g^iQ).}
\tag{18}
$$

Every denominator in this finite range is nonzero. At the next formal step the coefficient $n-s$ vanishes; division through that endpoint would be invalid.

Under the actual hypothesis $\Theta_h^{(0)}(Q)=0$ for every h, precisely the terms with $i=0$ in (18) vanish automatically. Already at the first shift,

$$
\boxed{\Theta_h^{(1)}(Q)=\frac1n\Theta_h^{(0)}(\mathsf D_gQ).}
\tag{19}
$$

No vanishing of the right side follows from the original hypothesis. In particular, the fixed all-multiplier kernel has not been proved stable under $\mathsf D_g$.

## The complete product convolution

Let H be any source polynomial of coefficient degree n, and write

$$
H(G(a,x))=\sum_{s=0}^{n}h_s(H)(a)x^s.
$$

The unique lower square-coordinate inverse of the full product is

$$
K_{QH}(B,x)
=\sum_{r,s=0}^{n}x^{r+s}\alpha_n^{-1}(h_s(H)f_r(Q)).
\tag{20}
$$

Its complete apolar contraction, with the inherited full-width convention, is

$$
\Gamma_n(QH)=\sum_{s=0}^{n}\Theta_{h_s(H)}^{(s)}(Q).
\tag{21}
$$

Combining (18) and (21) gives the exact full-source identity

$$
\boxed{
\Gamma_n(QH)=
\sum_{s=0}^{n}\ \sum_{i+j+k=s}
\frac{(-1)^k s!}{i!j!k!(n)_{\underline s}}
\mathsf D_B^k
\Theta_{\mathsf D_a^j h_s(H)}^{(0)}(\mathsf D_g^iQ).}
\tag{22}
$$

There is also an explicit formula retaining all source-H derivatives:

$$
\boxed{
\mathsf D_a^j h_s(H)=
\sum_{\ell=0}^{\min(j,s)}
\binom{j}{\ell}(n-s+1)^{\overline\ell}
h_{s-\ell}(\mathsf D_g^{j-\ell}H).}
\tag{23}
$$

This follows by iterating (14) for H; the coefficient-lowering action commutes with the action on H, and its repeated factors are $n-s+1,n-s+2,\ldots$. Thus (22) does not hide multiplier derivatives in unrelated choices of $h_s$.

For example, it is enough to retain the full coherent family $H(g)=(\sum_{j=0}^{n+1}\lambda_jg_j)^n$, since these span the source multiplier space. For that family,

$$
L_0=\sum_{j=0}^{n}\lambda_j a_j,\qquad
L_1=\sum_{j=0}^{n}\lambda_{j+1}a_j,
$$

$$
h_s(H)=(-1)^s\binom ns L_0^{n-s}L_1^s.
\tag{24}
$$

The correlations in (23)--(24) are essential. They do not make the terms with $i\ge1$ in (22) vanish. Under all unshifted lifts vanishing, the remaining expression is exactly the sum in (22) over $s\ge1$ and $i\ge1$.

## The remaining faithful source defect

Put $N=n+1$. For a source product $W=QH$ of degree $2n$, let $\alpha^{[N]}$ denote the square map for the degree-N source form, and define

$$
U_W(C)=(\alpha_N^{[N]})^{-1}(g_0^2W),
\qquad
C_r(B,x)=B_r-2xB_{r-1}+x^2B_{r-2}.
$$

The source-defect construction uses

$$
\boxed{E_W(B,x)=U_W(C(B,x))-B_0K_W(B,x).}
\tag{25}
$$

The separate [source-defect argument](source-square-incidence-defect.md) proves that $E_W=0$ is equivalent to membership of W in the degree-$2n$ source image $\alpha_n^{[N]}(S_n)$. Its scalar level pairing then gives a faithful complete family $Q\mapsto(E_{QH})_H$. This source-side result does not identify (25) with (2).

Equations (16)--(24) give the full binomial and product-rule correction needed by that comparison. They expose the exact remaining obligation: eliminate the raised-source terms $\Theta^{(0)}_{\mathsf D_a^j h_s}(\mathsf D_g^iQ)$ with $i\ge1$ in the source defect, while retaining the ordinary two-cycle repairs in (6). The top $x^{2n+1}$ and $x^{2n+2}$ coefficients of the first term in (25) must also be kept; $K_W$ has degree at most $2n$ in x and cannot cancel them by itself.

No identity deriving all $E_{QH}$ from the vanishing unshifted lifts has been proved here. No zero-curvature repair theorem has been proved either. The fixed primitive, the exact finite shifted-row identity, and the full H-derivative correlation are new completed inputs; special-source faithfulness, rectangle injection, and RC remain unresolved.

## Actual Borel covariance

The opposite coefficient derivations are

$$
\mathsf L_a=\sum_{j=1}^{n}(n-j+1)a_{j-1}\partial_{a_j},\qquad
\mathsf L_B=\sum_{r=1}^{2n}(2n-r+1)B_{r-1}\partial_{B_r},
$$

$$
\mathsf L_g=\sum_{j=1}^{n+1}(n-j+2)g_{j-1}\partial_{g_j}.
$$

Directly on the actual incidence coordinates,

$$
\mathsf L_aQ(G)=(\mathsf L_gQ)(G)+\partial_xQ(G),
\qquad
\mathsf L_af_r(Q)=f_r(\mathsf L_gQ)+(r+1)f_{r+1}(Q).
\tag{26}
$$

The square map intertwines $\mathsf L_a$ and $\mathsf L_B$. Also

$$
\mathsf L_B\left(\frac{B_k}{\binom{2n}{k}}\right)
=k\frac{B_{k-1}}{\binom{2n}{k-1}}.
$$

Apply these identities to (15). The explicit B derivative contributes $-(r+s)$ times the preceding shifted coefficient, while the second term in (26), after reindexing, contributes r. Their sum is $-s$. Hence the full opposite identity is

$$
\boxed{
\mathsf L_B\Theta_h^{(s)}(Q)
=\Theta_{\mathsf L_ah}^{(s)}(Q)
+\Theta_h^{(s)}(\mathsf L_gQ)
-s\Theta_h^{(s-1)}(Q),
\qquad0\le s\le n.}
\tag{27}
$$

At $s=0$ the final term is absent. Thus there is no division through a negative-index endpoint.

Let $\mathsf H=[\mathsf L,\mathsf D]$ for each coefficient space. Explicitly,

$$
\mathsf H_a=\sum_{j=0}^{n}(n-2j)a_j\partial_{a_j},\quad
\mathsf H_B=\sum_{r=0}^{2n}(2n-2r)B_r\partial_{B_r},\quad
\mathsf H_g=\sum_{j=0}^{n+1}(n+1-2j)g_j\partial_{g_j}.
$$

The incidence identity is

$$
\mathsf H_aQ(G)=(\mathsf H_gQ)(G)-nQ(G)+2x\partial_xQ(G).
$$

Substitution into (15) therefore gives

$$
\boxed{
\mathsf H_B\Theta_h^{(s)}(Q)
=\Theta_{\mathsf H_ah}^{(s)}(Q)
+\Theta_h^{(s)}(\mathsf H_gQ)
+(n-2s)\Theta_h^{(s)}(Q).}
\tag{28}
$$

In particular, the actual common kernel

$$
\mathcal K_n=\{Q:\Theta_h^{(0)}(Q)=0\text{ for all }h\in R_n\}
$$

is stable under $\mathsf L_g$ and $\mathsf H_g$. If it is nonzero, weight decomposition and nilpotence of $\mathsf L_g$ supply a nonzero weight vector in $\mathcal K_n\cap\ker\mathsf L_g$.

This is the proved Borel covariance of the actual fixed map. It does not give $\mathsf D_g$-stability: (19) shows that the latter requires vanishing of the first shifted family. Treating $\mathcal K_n$ as a full $\mathrm{SL}_2$-subrepresentation would therefore discard precisely an unresolved term in the product-convolution bridge.
