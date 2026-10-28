# Complete critical second Tor of the spin body

Date: 2026-10-28. Status: the full critical multiplicity formula, GL2 twist, and Koszul highest-cycle template below are proved. Independent review pending. No incidence or eta conclusion is asserted.

Let $r\ge2$, $h=r-1$, $S=\operatorname{Sym}(\operatorname{Sym}^2H)$, and $A_h=S/I_h$. Retain the actual body $Z=E_{2r}\otimes H$ and every channel of [the full body decomposition](spin-body-decomposition.md). The [derived tensor identification](spin-body-derived-tensor.md) and [all-channel Kostant table](spin-body-tor.md) are inputs.

## Exact critical module

For $a,j\ge0$ with $a+2j\le r$, set

$$
k_{\min}=\max(0,a+j-2),\qquad
k_{\max}=r-2-j,\qquad
m_k=2-a+2k.
$$

An empty integer interval contributes zero. Then the complete critical group is

$$
\boxed{
\operatorname{Tor}_2^S(A_h,\Lambda Z)_{4r}
=
\bigoplus_{\substack{a,j\ge0\\a+2j\le r}}
V_{\operatorname{Sp}(E)}(2^a,1^{2j})
\otimes
\bigoplus_{k=k_{\min}}^{k_{\max}}
\det^{\,2r-1-m_k}H\otimes\operatorname{Sym}^{2m_k+2}H.}
\tag{1}
$$

Every displayed Sp(E) times GL2 constituent has multiplicity one. There are no odd-b body channels and no additional critical constituents. The bounds imply $m_k\ge0$ and $m_k\le2r-2$, so all determinant exponents are positive. Each GL2 summand has physical degree $2(2r-1-m_k)+(2m_k+2)=4r$.

For the full body $W=Z\oplus\mathbb Cz$,

$$
\boxed{
\operatorname{Tor}_2^S(A_h,\Lambda W)_{4r}
=\operatorname{Tor}_2^S(A_h,\Lambda Z)_{4r}.}
\tag{2}
$$

The spectator contribution is the degree-$4r-1$ body group, which vanishes by the accepted all-channel Tor gap.

## Two harmonic factors

Write $\mathcal H_\ell$ for the SO5 harmonic symmetric tensor of degree $\ell$, with highest partition $(\ell,0)$. The uniform rule is

$$
\boxed{
\mathcal H_\ell\otimes\mathcal H_m
=
\bigoplus_{\substack{j,k\ge0\\j+k\le\min(\ell,m)}}
V_{\mathrm{SO}_5}(\ell+m-j-2k,j).}
\tag{3}
$$

The primary source is Okada, [Corollary 3.4(1)](https://arxiv.org/pdf/1606.02375). Here the one-row first factor has length below the SO5 rank, so the exceptional strip-size-minus-one case is absent. A contributing intermediate partition is a single row $(t)$. For target $(A,j)$ the conditions are $j\le t\le\ell$, $t\le A$, and $\ell+A+j-2t=m$. Put $k=\ell-t$. This gives $A=\ell+m-j-2k$ and $j+k\le\min(\ell,m)$. The intermediate row is unique, proving multiplicity one. This derives (3) without a finite parameter calculation.

## Translation to the body channel

For the body label $(a,b)$ put $s=r-a-b$. Its Sp4 representation is $V_{(s+b,s)}$, while the scalar factor is $V_{(r-2,r-2)}$. Under $\operatorname{Sp}_4\cong\operatorname{Spin}_5$,

$$
V_{(m,m)}=\mathcal H_m,\qquad
V_{(s+b,s)}\leftrightarrow
V_{\operatorname{Spin}_5}(s+b/2,b/2).
\tag{4}
$$

Thus an odd b gives a spinorial body representation, which cannot occur in a product of the two tensorial harmonic factors. For $b=2j$, the body SO5 shape is $(s+j,j)$.

All finite-dimensional representations here are self-dual. Hence the multiplicity of $V_{(m,m)}$ in
$V_{(r-2,r-2)}\otimes V_{(s+2j,s)}$
equals the multiplicity of $V_{(s+2j,s)}$ in
$\mathcal H_{r-2}\otimes\mathcal H_m$.
Equation (3) therefore requires

$$
s+j=r-2+m-j-2k.
$$

Since $s=r-a-2j$, this gives $m=2-a+2k$. The two inequalities $j+k\le r-2$ and $j+k\le m$ become exactly

$$
\max(0,a+j-2)\le k\le r-2-j.
\tag{5}
$$

For fixed $(a,j,m)$, k is determined, so the multiplicity is at most one.

The accepted tensor-Kostant table has second Tor degree $4r+m-n$ for a diagonal tensor constituent $V_{(m,n)}$, with $m\ge n$. Therefore physical degree $4r$ requires $m=n$, with no other possibility. Its natural GL2 contribution is

$$
\det^{2r-1-m}H\otimes\operatorname{Sym}^{2m+2}H.
$$

Combining this with (4)–(5) proves (1), including its grading and all primitive channels.

## Actual Koszul highest cycles

Use the actual tensor-Koszul model on $A_h\otimes\Lambda Z$. Its three commuting operators are the body wedge actions minus the scalar actions. The scalar sign is obtained by the fixed Levi conjugation described in the derived tensor note. Thus the decomposition into diagonal Sp4 constituents is a decomposition into subcomplexes for this Koszul differential.

For a displayed constituent in (1), let $v_{\mathrm{high}}$ be a nonzero highest vector of its unique actual diagonal $V_{(m,m)}$ inside the corresponding tensor coefficient module. Let $\mathsf F_{2\epsilon_2}$ be the diagonal negative long-root operator and set

$$
v_{\mathrm{ext}}=\mathsf F_{2\epsilon_2}^{\,m}v_{\mathrm{high}}.
\tag{6}
$$

It is nonzero by the root-string relation and has Sp4 weight $(m,-m)$. Let $e_+,e_0,e_-$ be the actual Koszul basis corresponding to the three quadratic variables, with weights $(2,0),(1,1),(0,2)$. Then

$$
\boxed{c_{a,j,k}=v_{\mathrm{ext}}\otimes(e_+\wedge e_0)}
\tag{7}
$$

is a highest cycle representing the indicated irreducible second-Tor constituent.

Indeed the two differential terms apply the positive roots $2\epsilon_1$ and $\epsilon_1+\epsilon_2$ to $v_{\mathrm{ext}}$. Each would increase its first coordinate above m, outside the weight diagram of $V_{(m,m)}$, so both vanish. The Levi raising operator also kills (7). A boundary with its total weight $(m+3,1-m)$ would require a coefficient vector of weight $(m,-m-2)$, after subtracting the weight $(3,3)$ of $\Lambda^3(\operatorname{Sym}^2H)$. That coefficient weight is absent. Thus the cycle is not a boundary.

The coefficient vector in (6) has physical degree $4r-4$ after the common determinant twist $\det^{2r-2}$. The two Koszul generators add four, giving the required degree $4r$. The SL2 orbit of (7) has highest weight $2m+2$ and supplies all $2m+3$ vectors of the summand in (1).

This is a cycle formula in the actual tensor-Koszul complex. Choosing the unique tensor-product highest vector fixes its nonzero scalar normalization; it does not choose an independent generic coefficient or assume any later incidence map.

## A harmonic construction of the tensor embedding

If a polynomial description of that tensor-product highest line is needed, equation (3) supplies one uniformly. In two copies X,Y of the five-dimensional quadratic space, choose isotropic highest coordinates $x_1,x_2,y_1,y_2$. For the allowed $(j,k)$ put

$$
P_{j,k}(X,Y)=
\operatorname{Harm}_X\operatorname{Harm}_Y
\left[
(X,Y)^k(x_1y_2-x_2y_1)^j
x_1^{\ell-j-k}y_1^{m-j-k}
\right],
\qquad \ell=r-2.
\tag{8}
$$

The exponents are nonnegative by (3). This is a nonzero highest vector of weight $(\ell+m-j-2k,j)$ in $\mathcal H_\ell\otimes\mathcal H_m$. Nonvanishing follows by passing to the two quadratic cones: the unprojected polynomial is nonzero there, and separate harmonic projection preserves its class modulo the two quadratic ideals. The determinant factor gives the second row j, while the mixed pairing is invariant.

The equivariant inclusion generated by (8), transposed through the nondegenerate invariant bilinear forms, is the unique reciprocity map
$\mathcal H_m\to\mathcal H_\ell\otimes V_{\mathrm{SO}_5}(s+j,j)$.
Transport it through the actual body Howe identification to choose $v_{\mathrm{high}}$ in (6). Thus (8) and (6)–(7) provide a uniform representation-theoretic construction of actual Koszul representatives. No positivity assumption is required.

The additional compound or incidence differential acting on these representatives remains outside this note. No conclusion about that map, the full candidate cohomology, or RC is asserted.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
