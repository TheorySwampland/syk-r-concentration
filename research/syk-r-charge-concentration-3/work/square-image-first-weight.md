# The first missing weight of the square image

Date: 2026-10-28. Status: frozen. The low-weight surjectivity, explicit preimages, first quotient functional, and unique first square-equation kernel below are proved for every $n\ge2$. The proof is constructive and uses no finite enumeration, numerical rank computation, or dimension-only comparison. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. This note concerns the actual coefficient map in [rectangle-image-conductor.md](rectangle-image-conductor.md). It does not replace primitive placement by a degree count and makes no assertion about ordinary second-cycle corrections.

## Map and grading

Work over $\mathbb C$ and fix $n\ge2$. Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

Each coefficient variable has ordinary degree one in its own ring. Give $a_i$ and $B_i$ jet weight i. The map $\alpha$ doubles ordinary degree and preserves jet weight. Put

$$
D=2n-2,\qquad A_{n-1}=\alpha(S_{n-1})\subseteq R_D.
\tag{1}
$$

The subscript w after a comma denotes jet weight w; for example $R_{D,w}$ and $S_{n-1,w}$. The full source has coordinates through $B_{2n}$, but a component of weight $w\le n$ can involve only $B_0,\ldots,B_w$.

## A finite square-root preimage

For $i\ge1$, define the finite polynomial

$$
q_i(X)=[z^i]\left(1+\sum_{r\ge1}X_r z^r\right)^{1/2}
=\sum_{k=1}^{i}\binom{1/2}{k}
\sum_{\substack{r_1+\cdots+r_k=i\\r_\nu\ge1}}
X_{r_1}\cdots X_{r_k}.
\tag{2}
$$

It is weighted homogeneous of weight i, and every monomial in it has ordinary degree at most i. In $R[a_0^{-1}]$, the formal square root with constant coefficient one gives the exact identity

$$
q_i(b_1/b_0,\ldots,b_i/b_0)=a_i/a_0
\qquad(1\le i\le n).
\tag{3}
$$

Indeed the square of $\sum_{i=0}^n(a_i/a_0)z^i$ is $1+\sum_{r=1}^{2n}(b_r/b_0)z^r$. Only the first i square coefficients enter its i-th square-root coefficient.

Write a monomial in $R_{D,w}$ as

$$
f_{\boldsymbol m}
=a_0^{D-\ell}\prod_{i=1}^n a_i^{m_i},
\qquad
\ell=\sum_i m_i,\qquad
w=\sum_i i m_i,
$$

and put

$$
P_{\boldsymbol m}(X)=\prod_{i=1}^n q_i(X)^{m_i}
=\sum_{k=0}^{w}P_{\boldsymbol m}^{[k]}(X),
\tag{4}
$$

where the bracketed superscript denotes ordinary degree k. The powers in (4) are taken after each coefficient extraction in (2). The polynomial has jet weight w and ordinary degree at most w. Empty products are one, so this convention includes $w=0$.

Equations (3)--(4) give, initially on $a_0\ne0$,

$$
f_{\boldsymbol m}
=b_0^{n-1}P_{\boldsymbol m}(b_1/b_0,\ldots,b_w/b_0).
\tag{5}
$$

If $w\le n-1$, every denominator clears. The explicit polynomial preimage is

$$
\boxed{
\sigma_w(f_{\boldsymbol m})
=\sum_{k=0}^{w}B_0^{n-1-k}
P_{\boldsymbol m}^{[k]}(B_1,\ldots,B_w)
\in S_{n-1,w}.}
\tag{6}
$$

Applying $\alpha$ gives (5), hence gives $f_{\boldsymbol m}$ as a polynomial identity in R. Extending (6) linearly proves the actual surjectivity statement

$$
\boxed{
\alpha:S_{n-1,w}\twoheadrightarrow R_{2n-2,w}
\quad\text{for every }0\le w\le n-1,
\qquad \alpha\sigma_w=\operatorname{id}.}
\tag{7}
$$

This constructs a preimage of each coefficient, rather than inferring one from matching dimensions.

## The single remaining pole at weight n

Now let $w=n$. The only possible term of ordinary degree n in (4) is a multiple of $X_1^n$, because its jet weight is also n. Specializing all $X_r$ with $r\ge2$ to zero shows that its coefficient is

$$
P_{\boldsymbol m}^{[n]}(X)=c_{\boldsymbol m}X_1^n,
\qquad
c_{\boldsymbol m}=\prod_{i=1}^n\binom{1/2}{i}^{m_i}.
\tag{8}
$$

Define the regular part of the preimage by

$$
\sigma_n(f_{\boldsymbol m})
=\sum_{k=0}^{n-1}B_0^{n-1-k}
P_{\boldsymbol m}^{[k]}(B_1,\ldots,B_n).
\tag{9}
$$

The only excluded Laurent term is $c_{\boldsymbol m}B_1^n/B_0$. Since $b_1=2a_0a_1$, its square substitution is polynomial for $n\ge2$. Thus

$$
\boxed{
f_{\boldsymbol m}
=\alpha\bigl(\sigma_n(f_{\boldsymbol m})\bigr)
+2^n c_{\boldsymbol m}\,g_n,
\qquad
g_n=a_0^{n-2}a_1^n.}
\tag{10}
$$

The identity follows first after inverting $a_0$ and then in R, which is a domain. Both terms on the right have ordinary degree $2n-2$ and jet weight n.

## An explicit first-quotient functional

Set

$$
\eta_0=1,\qquad \eta_i=\binom{1/2}{i}\quad(1\le i\le n),
\qquad
\boxed{\lambda_n(f)=2^n f(\eta_0,\ldots,\eta_n),
\quad f\in R_{2n-2,n}.}
\tag{11}
$$

This functional is defined on the indicated homogeneous jet-weight component. Its monomial formula is $\lambda_n(f_{\boldsymbol m})=2^n c_{\boldsymbol m}$, and $\lambda_n(g_n)=1$.

It annihilates the actual square image in that weight. To see this directly, the truncated square-root coefficients satisfy

$$
b_0(\boldsymbol\eta)=b_1(\boldsymbol\eta)=1,
\qquad b_r(\boldsymbol\eta)=0\quad(2\le r\le n).
\tag{12}
$$

A source polynomial in $S_{n-1,n}$ can have nonzero value at these coordinates only through a monomial in $B_0,B_1$. Weight n would require $B_1^n$, which has degree n and therefore cannot occur in degree $n-1$. Source coordinates above $B_n$ cannot occur by weight. Hence $\lambda_n\alpha=0$ on $S_{n-1,n}$.

Conversely, extend (9) linearly. Equation (10) gives

$$
\boxed{f-\lambda_n(f)g_n=\alpha\bigl(\sigma_n(f)\bigr)
\qquad(f\in R_{2n-2,n}).}
\tag{13}
$$

It follows that the actual first image quotient is

$$
\boxed{
(A_{n-1})_n=\ker\lambda_n,
\qquad
R_{2n-2,n}/(A_{n-1})_n
\xrightarrow[\ \lambda_n\ ]{\ \sim\ }\mathbb C,
\qquad [g_n]\longmapsto1.}
\tag{14}
$$

In particular $\sigma_n$ is an explicit right inverse on $\ker\lambda_n$. The quotient is one-dimensional because of the explicit decomposition and the normalized nonzero functional, without a dimension calculation. Every individual monomial in this weight has nonzero functional value; the binomial coefficients in (8) are nonzero. Membership of a linear combination is determined by the resulting scalar cancellation.

## Agreement with the canonical residue

The accepted isomorphism $\alpha_n:S_n\to R_{2n}$ defines the canonical residue $\pi_n(f)=\alpha_n^{-1}(b_0f)|_{B_0=0}$. For $f\in R_{2n-2,n}$, equations (10)--(13) explicitly identify its unique inverse as

$$
\alpha_n^{-1}(b_0f)
=B_0\sigma_n(f)+2^{-n}\lambda_n(f)B_1^n.
$$

Therefore

$$
\boxed{\pi_n(f)=2^{-n}\lambda_n(f)B_1^n
\quad\text{at jet weight }n,}
\tag{15}
$$

whereas $\pi_n(f)=0$ in every weight at most $n-1$ by (6). Thus the functional above is the actual first residue coordinate of the full normalization-image map.

For the previously established excluded coefficient, (13) gives the precise nonzero class

$$
\boxed{
[a_0^{2n-3}a_n]
=2^n\binom{1/2}{n}[g_n],
\qquad
\lambda_n(a_0^{2n-3}a_n)
=2^n\binom{1/2}{n}\ne0.}
\tag{16}
$$

The preimage of its difference from the displayed multiple of $g_n$ is (9) with $P_{\boldsymbol m}=q_n$. Equations (6), (9), and (11) thus provide the complete coefficient map needed at every weight through the first defect. Applying this functional to an exterior primitive still requires retaining all ordinary second-cycle corrections; no assertion about that separate quotient is made here.

## The unique first square equation

There is a matching explicit kernel statement in the next source degree. Put $p=n+1$, and define

$$
\boxed{
\mathcal R_p
=B_0^p[z^p]\left(1+\sum_{r=1}^{p}\frac{B_r}{B_0}z^r\right)^{1/2}
=\sum_{k=1}^{p}\binom{1/2}{k}B_0^{p-k}
\sum_{\substack{r_1+\cdots+r_k=p\\r_\nu\ge1}}
B_{r_1}\cdots B_{r_k}.}
\tag{17}
$$

This is a polynomial of source degree p and jet weight p. Since $p\le2n$ for $n\ge2$, its coordinate $B_p$ is present in the full square map. Its two distinguished coefficients are

$$
[B_0^{p-1}B_p]\mathcal R_p=\frac12,
\qquad
\mathcal R_p|_{B_0=0}=\binom{1/2}{p}B_1^p.
\tag{18}
$$

After square substitution and inversion of $a_0$, (17) is $a_0^{2p}$ times the p-th coefficient of $A(z)/a_0$. That coefficient is zero because $\deg A=n=p-1$. Therefore $\alpha(\mathcal R_p)=0$ as an actual polynomial identity.

The restriction of $\alpha$ to $\mathbb C[B_0,\ldots,B_n]$ is injective, as follows from an explicit triangular inverse. Introduce an independent invertible variable $\tau$. In $\mathbb C[\tau,\tau^{-1},B_1,\ldots,B_n]$, assign

$$
a_0\longmapsto\tau,\qquad
a_i\longmapsto\tau q_i(B_1/\tau^2,\ldots,B_i/\tau^2)
\quad(1\le i\le n).
\tag{19}
$$

The composite with square substitution sends $B_0$ to $\tau^2$ and every $B_i$, $1\le i\le n$, to itself. This composite is injective on the polynomial ring in those B coordinates, so the original restriction is injective. This is an explicit inverse construction and does not use a dimension count.

Now let $F\in S_{p,p}$ satisfy $\alpha(F)=0$. Its only possible term involving $B_p$ is $\lambda B_0^{p-1}B_p$; higher-index B coordinates cannot occur by weight. Subtract $2\lambda\mathcal R_p$ to remove that term. The remaining relation is a polynomial in $B_0,\ldots,B_n$, so (19) makes it zero. Thus

$$
\boxed{
\ker\bigl(\alpha:S_{n+1,n+1}\to R_{2n+2,n+1}\bigr)
=\mathbb C\mathcal R_{n+1}.}
\tag{20}
$$

The image in (20) is also described constructively. Every target monomial uses only $a_0,\ldots,a_n$, and its preimage $B_0^p\prod_iq_i(B/B_0)^{m_i}$ is polynomial because the weight is p. It uses no $B_p$. Thus removing the $B_p$ direction by (17) leaves the exact square-root preimages of all target coefficients.

Finally, a kernel element's scalar is read from one actual coefficient. If $\Theta\in S_{p,p}$ and $\alpha(\Theta)=0$, write

$$
\Theta|_{B_0=0}=\nu(\Theta)B_1^p.
$$

Equation (18) gives

$$
\boxed{
\Theta=\frac{\nu(\Theta)}{\binom{1/2}{p}}\mathcal R_p.}
\tag{21}
$$

The same statement holds coefficientwise with additional polynomial parameters. In particular, once an actual descended source calculation gives $\nu(\Theta)=-Q(s,0)$, its forced square-equation component is

$$
\Theta=-\frac{Q(s,0)}{\binom{1/2}{p}}\mathcal R_p.
\tag{22}
$$

Formula (22) is the exact interface to that source calculation. The source's weight, its membership in the kernel, and its scalar $-Q(s,0)$ must be established for the actual source; they are not inferred from the one-dimensional kernel alone.
