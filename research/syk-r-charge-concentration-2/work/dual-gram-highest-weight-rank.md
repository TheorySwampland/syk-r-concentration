# Dual Gram highest-weight rank

Date: 2026-10-25. Author: Lacia research team. Status: an exact highest-weight rank formula and its uniform consequence, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The even-source Gram in [source-factor even-block barrier](source-factor-even-block-barrier.md) has a second Gram form obtained by fixing the source and varying the actual even coefficient. This note computes its rank at every source highest-weight vector and proves that it never vanishes at a nonzero source. The resulting uniform rank is polynomial in the degree. It does not by itself absorb the exponentially large source parameter space.

## Statement

Let $q=2p+5\ge11$ be odd and let $U$ be a symplectic vector space with

$$
\dim U=6p+10=3q-5,\qquad L\in\Lambda^2U.
\tag{1}
$$

Put

$$
\mathcal A=\Lambda^{2p}U/\mathbb CL^p,
\qquad
\mathcal C=\Lambda^{2p+4}U,
\qquad
\mathcal P=P_U^{2p+6}.
\tag{2}
$$

The quotient in (2) is identified with its invariant Lefschetz complement. Let $\Pi$ be the projection of $\Lambda^{4p+4}U$ onto $L^{p-1}\mathcal P$. Define

$$
L^{p-1}T_a(\delta)=\Pi(a\delta),
\qquad
Q(z,z')=\int_U L^{p-1}zz',
\qquad
D_a=T_a^*QT_a.
\tag{3}
$$

Here $D_a$ is a symmetric bilinear form on the full actual coefficient space $\mathcal C$. The term $L^p$ has zero projected product with every coefficient, so (3) is well defined on $\mathcal A$.

**Theorem.** For every nonzero $a\in\mathcal A$,

$$
\boxed{\operatorname{rank}D_a\ge\binom{2p+10}{4}=\binom{q+5}{4}.}
\tag{4}
$$

The bound is attained by an isotropic decomposable source of degree $2p$. More precisely, choose a Darboux basis $e_i,f_i$ and put

$$
a_t=L^{p-t}e_1\cdots e_{2t},\qquad
1\le t\le p,\qquad r=p-t.
\tag{5}
$$

Then, with the convention $\binom nk=0$ for $k<0$,

$$
\boxed{
\operatorname{rank}D_{a_t}
=\binom{2p+4r+10}{2r+4}
-\binom{2p+4r+10}{2r+4-2t}.
}
\tag{6}
$$

Thus the minimum over all nonzero sources is exactly the value in (4), and the generic source rank is at least this value. No general formula for the generic rank is asserted.

## Coefficient restriction

Let $I=\{1,\ldots,2t\}$ and split

$$
U=H\oplus V,
\qquad H=\langle e_i,f_i:i\in I\rangle,
\qquad \dim V=2p+4r+10.
\tag{7}
$$

Use the diagonal symplectic torus acting on these $2t$ pairs. The source $a_t$ has weight $+1$ in each such coordinate. Each exterior coefficient has coordinate weight in $\{-1,0,1\}$. Since $Q$ pairs opposite weights, a nonzero value

$$
D_{a_t}(\delta,\delta')=Q(T_{a_t}\delta,T_{a_t}\delta')
$$

requires both coefficient weights to be $-1$ in every coordinate in $I$. Consequently every other coefficient weight space lies in the radical of $D_{a_t}$, and the whole form is supported on

$$
\mathcal C_I
=f_1\cdots f_{2t}\,\Lambda^{2r+4}V.
\tag{8}
$$

Write $\delta=f_1\cdots f_{2t}\theta$. Up to a fixed nonzero real scalar and sign,

$$
a_t\delta=L_H^{2t}L_V^r\theta.
\tag{9}
$$

There is no implication from $a_t^2=0$ to $D_{a_t}=0$: the projection in (3) need not preserve the factor of $a_t$.

The compact symplectic real structure $J$ is defined by $Je_i=f_i$ and $Jf_i=-e_i$, extended antilinearly to the exterior algebra. It fixes $L$, commutes with the Lefschetz projection, and squares to the identity in every degree used in (9). On the irreducible even primitive representation $\mathcal P$, the invariant Hermitian form $Q(z,Jz')$ is a nonzero real scalar multiple of the standard positive Hermitian form. This follows from invariance and irreducibility; its scalar is nonzero because both $Q$ and $J$ are nondegenerate. Normalize the common sign so that it is positive.

The expression in (9) is $J$-real whenever $\theta$ is $J$-real. Therefore the projected image of (8) is $J$-stable and the restriction of $Q$ to that image is nondegenerate. It follows that

$$
\operatorname{rank}D_{a_t}
=\operatorname{rank}\bigl(T_{a_t}|_{\mathcal C_I}\bigr).
\tag{10}
$$

## Lefschetz coupling

Decompose the remaining coefficient by its $V$-Lefschetz component,

$$
\theta=L_V^j\theta_0,
\qquad
\theta_0\in P_V^{h},
\qquad
h=2r+4-2j,
\qquad 0\le j\le r+2.
\tag{11}
$$

For a fixed primitive vector $\theta_0$, the $H$ and $V$ Lefschetz strings have lengths

$$
A=2t,\qquad B=p+1+2j.
\tag{12}
$$

Their tensor product can be represented by the monomials $x^iy^\ell\theta_0$ with $0\le i\le A$ and $0\le\ell\le B$, where $x=L_H$ and $y=L_V$. A total primitive vector of exterior degree $2p+6$ would start at level

$$
k=t+1+j.
\tag{13}
$$

Such a string occurs exactly when $k\le\min(A,B)$. In the present range, $k\le B$ always, while $k\le A$ is equivalent to $j\le t-1$.

For completeness, this component is nonzero in the particular product (9), rather than merely being allowed by the tensor-product decomposition. When $k\le\min(A,B)$, its primitive generator is

$$
v_k=\sum_{i=0}^k c_i x^iy^{k-i}\theta_0,
\tag{14}
$$

with $c_0\ne0$ and contraction recurrence

$$
c_{i+1}(i+1)(A-i)
=-c_i(k-i)(B-k+i+1).
\tag{15}
$$

Every factor in (15) is nonzero for $0\le i<k$, so in particular $c_k\ne0$. The coefficient of $x^A\theta_0$ in $(x+y)^{A-k}v_k$ is exactly $c_k$. The compact Hermitian product makes distinct monomials orthogonal and the Lefschetz decomposition orthogonal, so $x^A\theta_0$ has nonzero projection to this string.

Now multiply by $(x+y)^{r+j}$. Since $x^{A+1}=0$,

$$
(x+y)^{r+j}x^A\theta_0
=x^Ay^{r+j}\theta_0,
\tag{16}
$$

which is the product in (9). The selected component reaches exponent

$$
A-k+r+j=p-1.
\tag{17}
$$

Its string length is also $A+B-2k=p-1$, so the component reaches the top and remains nonzero. This is precisely the $L^{p-1}\mathcal P$ component in (3). When $j\ge t$, (13) exceeds $A$ and that component is absent.

The map is equivariant for the symplectic group of $V$. Each primitive summand in (11) is irreducible; the nonzero restrictions are injective. Distinct values of $j$ are nonisomorphic $V$-representations, so their images are independent. Equations (10)–(17) prove

$$
\operatorname{rank}D_{a_t}
=\sum_{j=0}^{\min(t-1,r+2)}\dim P_V^{2r+4-2j}.
\tag{18}
$$

Using $\dim P_V^d=\binom{\dim V}{d}-\binom{\dim V}{d-2}$ telescopes (18) to (6).

## Minimum and arbitrary source

At $t=p$, one has $r=0$ and $p\ge3$, so all three components of $\Lambda^4V$ survive. Equation (6) gives

$$
\operatorname{rank}D_{a_p}=\binom{2p+10}{4}.
\tag{19}
$$

For $r\ge1$, set $m=2p+4r+10$ and $d=2r+4$. Since $r\le p-1$,

$$
\frac{\binom m{d-2}}{\binom md}
=\frac{d(d-1)}{(m-d+2)(m-d+1)}<\frac14.
\tag{20}
$$

Also $6\le d\le m/2$ and $m\ge2p+14$. Already the $j=0$ summand in (18) is therefore larger than

$$
\frac34\binom{2p+14}{6}>
\binom{2p+10}{4}.
\tag{21}
$$

For the final scalar inequality, put $v=2p+10\ge16$ and note

$$
\frac{\binom{v+4}{6}}{\binom v4}
=\frac{(v+4)(v+3)(v+2)(v+1)}{30(v-2)(v-3)}
>\frac{(v+4)(v+3)}{30}>\frac43.
\tag{22}
$$

Thus (19) is the minimum among the highest-weight sources.

Finally, the source representation is the multiplicity-free sum

$$
\mathcal A=\bigoplus_{t=1}^p L^{p-t}P_U^{2t}.
\tag{23}
$$

The projective closure of the symplectic orbit of every nonzero source contains one of the highest-weight lines (5). One elementary way to see this is to use a torus one-parameter limit to obtain a weight vector, then repeatedly take a limit along a positive-root orbit whenever a raising operator acts nontrivially. The finite set of weights makes this process terminate at a vector killed by all raising operators. Because the highest weights of the summands in (23) are distinct, that final weight vector lies on one of the lines (5).

The matrix $D_a$ depends quadratically on $a$, and its rank is invariant under the symplectic group. Matrix rank cannot increase under specialization. Every nonzero source therefore has rank at least the minimum in (19). This proves (4).

## Actual critical equation

Let $z=T_a\delta$ and let $F_a(\delta)=Q(z,z)$. For every actual coefficient direction $\gamma$,

$$
\frac12\,\partial_\gamma F_a(\delta)
=Q(T_a\gamma,z)
=\int_U\gamma\,a z.
\tag{24}
$$

The last equality follows from the defining Lefschetz projection: the unwanted strings pair trivially with the primitive vector $z$. The exterior pairing between $\Lambda^{2p+4}U$ and $\Lambda^{4p+6}U$ is perfect. Hence

$$
D_a\delta=0\quad\Longleftrightarrow\quad aT_a\delta=0.
\tag{25}
$$

For each fixed nonzero source, this critical equation imposes at least $\binom{q+5}{4}$ independent linear conditions on the actual even coefficient. Its origin in the actual product is essential; no arbitrary-matrix replacement is used.

The number of possible sources is exponential in $q$. Consequently (4) alone does not prove generic absence of a source satisfying (25), nor does it bound the collective conormal span on a high-corank even-source locus. A rank-stratum estimate for $a\mapsto D_a$, or an additional restriction on the sources that occur in that locus, remains necessary for those conclusions.
