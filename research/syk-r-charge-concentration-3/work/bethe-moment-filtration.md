# The high Bethe row symbol along the moment filtration

Date: 2026-10-28. Status: complete symbolic derivations, with independent review pending. The generating identity below retains the full degree-$p$ symbol after the earlier single-$W_2$ expression ceases to apply. It gives an exact high-moment recurrence and a terminal contraction identity. Full row-space injectivity and RC remain unresolved.

The unit entry was reread in full. Work takes place on the common generic coefficient open of [gaudin-row-closure.md](gaudin-row-closure.md), with $N=3p-1$, $h=\pi_p(W^p)$, and

$$
R=\operatorname{gr}\mathcal A=T_N/(L,W,(T_N)_{\ge p+1}).
$$

Write $u_i$ for the Boolean variables in $R$, $W_m=\sum_i a_i^m u_i$, and $F_m=\sum_i a_i^m f_i$ on the original Boolean algebra. Thus $W_0=W_1=0$ in $R$, and $F_m$ is transpose to multiplication by $W_m$.

## A commutative generating formula

For $|I|=r\le p-1$, retain the normalized row

$$
\mathcal R_I=\frac{\langle\pi_p f_I L^r h,v(t)\rangle}{c},
\qquad c=(-1)^p(2p)!.
$$

Its actual source is $L^{p-1-r}z_I$, up to the nonzero scalar in [bethe-row-symbol.md](bethe-row-symbol.md). Define formal series

$$
\Pi(z)=\prod_{i=1}^N(1+a_i z),\qquad
b_i(z)=\frac{a_i}{1+a_i z},\qquad
\mathcal B(z)=\sum_i b_i(z)u_i
=-zW_2+z^2W_3-z^3W_4+\cdots.
\tag{1}
$$

For $A\subseteq I$, the alphabet $b_I\sqcup b_A$ repeats the entries indexed by $A$. The complete degree-$p$ symbol is

$$
\boxed{
\begin{aligned}
\operatorname{in}_p\mathcal R_I
={}&\frac{(-1)^p p!}{(2p)!}
\sum_{j=0}^r\frac{(-1)^j(r+j)!}{(p+1)_j}[z^j]\Pi(z)\\
&\quad\cdot\sum_{\substack{A\subseteq I\\|A|\ge j}}
\frac{(-1)^{|A|}u_A\mathcal B(z)^{p-|A|}}{(p-|A|)!}
e_{|A|-j}(b_I(z)\sqcup b_A(z)).
\end{aligned}}
\tag{2}
$$

This identity is in $R_p$. A zero right side means that the row has smaller filtration degree. All coefficient extractions are finite.

To derive it, take the degree-$p$ part of the exact normal-order expression in the preceding note, replacing its partial Bethe vector by $\sum_{|K|=p}u_Kz_K$. Introduce a variable $v$ to sum the $j$ copies of $L+yH_1-y^2F_2$. At one site this is the matrix

$$
I+v\begin{pmatrix}ya_i&-y^2a_i^2\\1&-ya_i\end{pmatrix}.
$$

Outside $I$, its vacuum-row evaluation on $1+u_iz_i$ is $1+vya_i-vy^2a_i^2u_i$. At a site in $I$, multiply additionally by the conjugated creation matrix with parameter $x+ya_i$; the result is

$$
(x+ya_i+vxya_i)(1-(x+ya_i)u_i).
$$

Set $z=vy$. Factoring the complete product and using $u_i^2=0$, $\sum_i u_i=\sum_i a_i u_i=0$, gives

$$
\Pi(z)e^{y\mathcal B(z)}
\prod_{i\in I}(x+yb_i(z))(1-(x+yb_i(z))u_i).
\tag{3}
$$

The former coefficient $[v^jx^{r+j}y^p]$ becomes $[z^jx^{r+j}y^{p-j}]$. Expanding by the subset $A$ of sites contributing a Boolean variable, the Boolean degree $p$ forces exponential power $p-|A|$. The remaining coefficient is the elementary symmetric function in (2). The factorial from the exponential generating function for $L^j$ cancels the $j!$ in the primitive projector and leaves exactly the displayed scalar.

Thus (2) retains every local spin correction. It is a commutative expression for the whole high-row symbol.

## The first high symbol

For odd $p=2s+1\ge3$, the first row degree above the earlier stable band is $r=s+1$. Only $A=I$ and $j=s,s+1$ survive in (2), giving

$$
\boxed{
\begin{aligned}
\operatorname{in}_p\mathcal R_I
={}&\frac{(-1)^s p!(p+1)!}
{s!(2p)!(p+1)_{s+1}}\,
u_IW_2^{s-1}\\
&\quad\cdot\left[
sW_3+\left(\frac{3s+2}{s+1}\sum_{i\in I}a_i-\sum_i a_i\right)W_2
\right].
\end{aligned}}
\tag{4}
$$

Indeed $[z^s]\mathcal B^s=(-1)^sW_2^s$ and

$$
[z^{s+1}]\Pi(z)\mathcal B(z)^s
=(-1)^s(S_1W_2^s-sW_2^{s-1}W_3).
$$

The cubic moment has a nonzero coefficient. When $s>1$, this particular layer still has a $W_2$ factor; it does not detect the entire joint kernel of earlier moments.

For even $p=2s\ge4$, $r=s+1$, the surviving terms are $A=I$, $j=s-1,s,s+1$, and $A=I\setminus\{i\}$, $j=s$. Consequently (2) retains $W_4$, $W_3^2$, and $W_2^s\sum_{i\in I}u_{I\setminus\{i\}}$, as well as their lower-moment companions. No replacement by a single $W_2$ power is made.

## A moment filtration of the actual image

For $2\le\ell\le p$, put

$$
K^{(\ell)}_p=\bigcap_{m=0}^{\ell-1}
\ker(F_m:(T_N)_p\to(T_N)_{p-1}).
$$

The degree-$p$ dual of $R/(W_2,\ldots,W_{\ell-1})$ is $K^{(\ell)}_p$. In that quotient, $\mathcal B(z)$ has order at least $\ell-1$. A summand in (2) can survive only if

$$
(\ell-1)(p-|A|)\le j\le|A|\le r.
$$

Therefore all rows with $r<p-\lfloor p/\ell\rfloor$ vanish on this common kernel. Equivalently,

$$
\boxed{
\star M_h(K^{(\ell)}_p)
\subseteq
\bigoplus_{j=p-\lfloor p/\ell\rfloor}^{p-1}
L^{p-1-j}P_j.}
\tag{5}
$$

The reason is that the test space $L^{p-1-r}(T_N)_r$ is precisely the sum of target Lefschetz types with primitive index at most $r$. Coefficient duality converts its vanishing into (5).

In particular,

$$
\boxed{\star M_h(K^{(\ell)}_p)\subseteq P_{p-1}
\qquad(2\ell>p).}
\tag{6}
$$

These are identities on the whole stated common kernels, not conclusions from one test vector.

## The terminal moment

At $\ell=p$, only $r=p-1$, $A=I$, $j=p-1$ can survive in (2). Since $\mathcal B(z)\equiv(-1)^{p-1}z^{p-1}W_p$ to the relevant order, the raw actual row satisfies

$$
\boxed{
[\star(hz_I)]
\equiv-\frac{p!p}{2p-1}u_IW_p
\pmod{(L,W,W_2,\ldots,W_{p-1})}.}
\tag{7}
$$

The scalar is restored using $A_h(z_I)=(-1)^p\pi_pf_IL^{p-1}h/(p-1)!$ and the overlap normalization $c$. Duality therefore gives

$$
\boxed{\star(hk)=-\frac{p!p}{2p-1}F_pk
\qquad(k\in K^{(p)}_p).}
\tag{8}
$$

The inherited rational-Vandermonde vector belongs to this common kernel and satisfies $F_pR_p=R_{p-1}$ by Lagrange interpolation, recovering its established image formula. Equation (8) itself holds on the entire common kernel. It does not assert that $F_p$ is injective there.

## An exact linear high-moment recurrence

Assume $2\ell>p$. For a full row $|I|=p-1$, only $A=I$ contributes: two factors of $\mathcal B$ would already have order too large. Thus

$$
\boxed{
[\star(hk)]_I=\sum_{m=\ell}^p c_{p,m}(I)(F_mk)_I,
\qquad k\in K^{(\ell)}_p,}
\tag{9}
$$

where

$$
\boxed{
c_{p,m}(I)=-p(-1)^{m-1}
\sum_{j=m-1}^{p-1}
\frac{(-1)^j(p-1+j)!}{(p+1)_j}
[z^{j-m+1}]\Pi(z)
e_{p-1-j}(b_I(z)\sqcup b_I(z)).}
\tag{10}
$$

This is a diagonal coefficient homogeneous of degree $p-m$ in the sites, symmetric in the sites indexed by $I$. The terminal coefficient is the constant $c_{p,p}=-p!p/(2p-1)$. All earlier diagonal corrections are retained.

The same formula gives the stronger image condition

$$
\boxed{
\star M_h(K^{(\ell)}_p)
\subseteq K^{(2\ell-p)}_{p-1}
\qquad(2\ell>p).}
\tag{11}
$$

To prove this, express $c_{p,m}(I)$ as a polynomial in the output-site power sums $\sum_{i\in I}a_i^s$ and global site symmetric functions. Its diagonal operator is a polynomial in the number operators $\sum_i a_i^sN_i$, of total weighted degree $p-m$. Commuting $F_j$ through such a coefficient raises its contraction index by at most $p-m$. Every resulting contraction index is at most $j+p-m\le j+p-\ell$. When $j<2\ell-p$, this remains below $\ell$, so it annihilates $k$ and $F_mk$. This proves (11).

## An independent proof of quadratic rectangle injection

The theorem in this section is inherited from [the complete quadratic-width restriction in rectangle-cartan.md](rectangle-cartan.md#complete-quadratic-width-restriction), also recorded in [RESULT-2.md](../output/RESULT-2.md). The argument below is an independent direct proof of that same theorem; it supplies no additional rank gain. For every $p\ge3$, let

$$
V_{p,2}=\mathbb C[x_1,\ldots,x_p]^{S_p}_{\deg_{x_i}\le2}.
$$

The actual rectangle operator from [dirichlet-structure.md](dirichlet-structure.md) is, with $n=p-1$ and $Y$ an $n$-variable alphabet,

$$
\Psi_pP(Y)=\sum_{j=0}^{p-1}
\frac{e_j(Y\sqcup Y)}{\binom{2p-2}{j}}[x^j]P(Y,x).
$$

On $V_{p,2}$ only $j=0,1,2$ occur.

**Quadratic source theorem.** For every $p\ge3$,

$$
\boxed{\Psi_p|_{V_{p,2}}\text{ is injective},\qquad
\dim V_{p,2}=\binom{p+2}{2}.}
\tag{12}
$$

This is injection of the whole bounded source, including its high total degrees. It transfers to the inherited rational-Vandermonde primitive source at every distinct ambient-weight configuration.

To prove it, use the usual bounded-polynomial $\mathfrak{sl}_2$ structure with separate degree two. Its total center is degree $p$. In degrees at most $p$, the source dimension is $\lfloor d/2\rfloor+1$, by counting partitions with parts at most two. Subtracting adjacent dimensions shows that the highest space is one-dimensional in degrees $2r$, $0\le r\le\lfloor p/2\rfloor$, and zero in odd degrees.

Let $P_r^{(p)}$ be the sum over all matchings of $r$ disjoint pairs among the $p$ variables of the products

$$
\prod_{\{i,j\}\text{ in the matching}}(x_i-x_j)^2.
$$

This is symmetric, translation invariant, separately of degree at most two, and nonzero. Hence it spans the highest space in degree $2r$. A matching either leaves the final variable unmatched or pairs it with one of the others, so

$$
P_r^{(p)}(Y,x)=P_r^{(p-1)}(Y)
+\sum_{i=1}^{p-1}(x-y_i)^2
P_{r-1}^{(p-2)}(Y\setminus\{y_i\}).
\tag{13}
$$

Evaluate $Y$ at $a$ copies of one and $b$ copies of zero, with $a+b=n$. The normalized moments are

$$
\mu_1=\frac an,\qquad
\mu_2=\frac{a(2a-1)}{n(2n-1)},\qquad
1-2\mu_1+\mu_2=\frac{b(2b-1)}{n(2n-1)}.
$$

Also

$$
P_r^{(n)}(1^a,0^b)=r!\binom ar\binom br.
$$

If $r\le\min(a,b)$, applying $\Psi_p$ to (13) yields

$$
\frac{\Psi_pP_r^{(p)}(1^a,0^b)}
{r!\binom ar\binom br}
=1+\frac{r(1-2\mu_1+\mu_2)}{b-r+1}
+\frac{r\mu_2}{a-r+1}>0.
\tag{14}
$$

For odd $p$, choosing $a=b=(p-1)/2$ covers every highest degree. For even $p=2s$, choose $a=s-1$, $b=s$. Equation (14) covers $r<s$. At the final degree $r=s$, the only surviving matching term in (13) gives

$$
\Psi_pP_s^{(2s)}(1^{s-1},0^s)=s!\mu_2>0
\qquad(s\ge2).
\tag{15}
$$

The degree-zero vector maps to one. Thus every highest vector has nonzero image. The actual $\Psi_p$ commutes with total differentiation, so a nonzero kernel would contain a nonzero highest vector. It is homogeneous, and each highest degree has multiplicity one, contradicting (14)--(15). This proves (12).

The two-valued evaluations here are one symbolic positivity argument for arbitrary $p,r$; they are not a finite list of parameter ranks. They test the fixed polynomial operator. The inherited exact rectangle identification then applies at distinct ambient sites.

## Continuation boundary

The new recurrence is the full commutative top-symbol formula (2), together with its high-moment reduction (9). It records exactly where higher moments first enter and supplies the terminal identity (8) with a nonzero scalar. It avoids the false extrapolation that every high symbol factors through $W_2$.

A full induction must still establish injectivity after the lower moment images and their overlaps are removed. The individual moment maps have strong rank theorems in [higher-moment-direction.md](higher-moment-direction.md), but the simultaneous diagonal combination (9) is an additional actual condition. Its coefficients cannot be replaced by independent generic scalars. Likewise the image restrictions (5) and (11) do not determine the kernel of that combination.

No full projected-power determinant, new RC range, or counterexample is claimed. The derivation uses symbolic coefficient extraction and local two-dimensional spin identities, with no finite-instance computation.
