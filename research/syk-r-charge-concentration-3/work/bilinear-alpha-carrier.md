# Alpha-row geometry of a bilinear Grassmannian family

Date: 2026-10-28. Status: the generic alpha-row branch and every generic row-rank-at-most-two branch are classified below. Generic beta rows of rank at least three are outside this classification. In particular the required moving-beta family is retained.

The unit [entry](../ENTRY.md) was reread in full. This is an abstract exterior-geometric result; it does not exclude an actual pencil or replace its constant first obstruction, shared source lift, or Cartan equation. The proof is elementary and uses neither a monomial classification nor a finite exterior matrix.

## Setup

Let $V,K$ be finite-dimensional vector spaces over an algebraically closed field of characteristic zero, with $p\ge4$. Let

$$
\lambda_0,\lambda_1:K\longrightarrow\Lambda^pV
$$

be linear, and assume

$$
(s\lambda_0+t\lambda_1)(k)
\text{ is decomposable or zero for every }(s,t),k.
\tag{1}
$$

Assume also that $\lambda_0(k),\lambda_1(k)$ are independent for generic $k$. Thus the generic column spans a Grassmannian line. An invertible change of the two row parameters preserves all these hypotheses.

Write $\lambda_z=s\lambda_0+t\lambda_1$ for $z=[s:t]$, and let $r$ be its generic rank. Every row image is a linear space of decomposable forms. A row of alpha type has one common $(p-1)$-plane $R_z$:

$$
\operatorname{im}\lambda_z\subseteq
(\Lambda^{p-1}R_z)\wedge V.
$$

For row rank at least two, this common plane is unique and equals the intersection of the supports in the row. A row of rank two is both alpha and beta, while the two types are distinct at rank at least three.

## The alpha-row theorem

**Theorem.** Suppose $r\ge3$ and the generic row is alpha. After a constant change of the two row parameters, one of the following normal forms holds:

* There is one fixed $(p-1)$-plane $R$ and linear maps $u_0,u_1:K\to V/R$ such that

    $$
    \boxed{\lambda_i(k)=\nu_R\wedge u_i(k),\qquad i=0,1,}
    \tag{2}
    $$

    for $0\ne\nu_R\in\Lambda^{p-1}R$. All row factors are fixed.

* There is one fixed $(p-2)$-plane $I$, independent vectors $a_0,a_1\in V/I$, and one linear map $u:K\to V/I$ such that

    $$
    \boxed{
    \lambda_i(k)=\rho_I\wedge a_i\wedge u(k),
    \qquad i=0,1,}
    \tag{3}
    $$

    where $0\ne\rho_I\in\Lambda^{p-2}I$. The generic row factors are

    $$
    \boxed{R_{[s:t]}=I+\mathbb C(sa_0+ta_1).}
    \tag{4}
    $$

In particular, a nonconstant alpha-factor curve is a Grassmannian line, and the entire bilinear family has one fixed $(p-2)$-factor. No bound on the dimension of $u(K)$ is imposed.

The formulas in (2)--(3) automatically satisfy (1). The stated generic rank and column-independence hypotheses remain as the corresponding rank conditions on the displayed linear maps.

## Comparison of two row factors

Choose two generic rows and call their factors $R_0,R_1$. For a generic $k$, let $E_i(k)$ be the $p$-dimensional support of $\lambda_i(k)$. The column hypothesis gives

$$
\dim(E_0(k)+E_1(k))=p+1.
\tag{5}
$$

Here the elementary Grassmannian-line criterion is being used: two independent decomposable $p$-forms have every linear combination decomposable precisely when their supporting $p$-planes meet in dimension $p-1$. After removing their common factor, a sum of two forms on disjoint supports of degree at least two is not decomposable; this proves the criterion.

Since $R_i\subset E_i(k)$, equation (5) implies

$$
\dim(R_0+R_1)\le p+1,\qquad
\dim(R_0\cap R_1)\ge p-3.
\tag{6}
$$

If $\dim(R_0\cap R_1)=p-3$, put $S=R_0+R_1$, of dimension $p+1$. Then (5) forces $E_0(k)+E_1(k)=S$ generically, so both entire row images lie in $\Lambda^pS$. A row divisible by $\Lambda^{p-1}R_i$ inside this carrier has dimension at most

$$
\dim(S/R_i)=2.
\tag{7}
$$

This is impossible when $r\ge3$.

If $R_0=R_1$, linearity immediately gives (2) for the whole family. In the remaining case,

$$
I=R_0\cap R_1,\qquad\dim I=p-2,
\qquad S=R_0+R_1,\qquad\dim S=p.
\tag{8}
$$

Both original rows, and hence every row, are divisible by $\rho_I$. Choose $a_0,a_1$ so that $R_i=I+\mathbb Ca_i$, and split $V/I=A\oplus Z$, where $A=\langle a_0,a_1\rangle$. The two rows have unique expressions

$$
\begin{aligned}
\lambda_0(k)
&=\rho_I\wedge
\bigl(a_0\wedge u_0(k)+\alpha(k)a_0a_1\bigr),\\
\lambda_1(k)
&=\rho_I\wedge
\bigl(a_1\wedge u_1(k)+\beta(k)a_0a_1\bigr),
\end{aligned}
\tag{9}
$$

with $u_i:K\to Z$ linear and $\alpha,\beta\in K^*$.

Equation (5), modulo $S$, says that $u_0(k),u_1(k)$ are proportional for every $k$. Each $u_i$ has rank at least $r-1\ge2$, because the remaining scalar term in (9) contributes at most one row dimension.

We use the following elementary linear-map fact. If $A_0,A_1:K\to Z$ have pointwise proportional values and one has rank at least two, then $A_1=cA_0$ for one scalar $c$, after interchanging the maps if necessary. Choose two inputs with independent images under the higher-rank map; comparison on their sum makes the two proportionality scalars equal. Comparing any further input to one of them gives the same scalar, and comparison on its kernel makes the other map vanish there.

Thus, after rescaling the second row, $u_0=u_1=u_Z$. Set

$$
u(k)=u_Z(k)-\beta(k)a_0+\alpha(k)a_1.
$$

Then (9) becomes exactly (3). Its common row factor is visibly (4), and uniqueness of the alpha factor at rank at least three proves the claimed factor curve.

## Exact kernel and column flag in the moving case

The normal form (3) retains the complete source-kernel data. Let

$$
A=\langle a_0,a_1\rangle,\qquad U=u(K)\subset V/I,
\qquad a_z=sa_0+ta_1.
$$

For every row parameter,

$$
\boxed{
\ker\lambda_z=u^{-1}(\mathbb Ca_z),\qquad
\operatorname{rank}\lambda_z
=\dim U-\dim(U\cap\mathbb Ca_z).}
\tag{10}
$$

The common source kernel is

$$
\boxed{\ker\lambda_0\cap\ker\lambda_1=\ker u.}
\tag{11}
$$

At a source point with $u(k)\notin A$, the two columns are independent, with equality flag

$$
\boxed{
\begin{aligned}
E_0(k)\cap E_1(k)&=I+\mathbb Cu(k),\\
E_0(k)+E_1(k)&=I+A+\mathbb Cu(k).
\end{aligned}}
\tag{12}
$$

If $u(k)\in A\setminus\{0\}$, the column rank is one; it is zero precisely when $u(k)=0$.

The row-rank behavior also follows exactly. If $U\cap A=0$, the row rank is constant $\dim U$. If $U\cap A$ is one line, there is one possible exceptional row, whose rank drops by one. If $A\subseteq U$, every row has rank $\dim U-1$. Thus a moving alpha family has no higher-degree factor curve or additional hidden row-rank pattern.

## Every low-row-rank family

**Theorem.** Suppose the generic row rank is at most two. Under the generic column-line assumption, the family has one of the following forms:

1. A fixed alpha space as in (2). Its total carrier has dimension at most $p+3$, and its common kernel has codimension at most four.
2. One fixed beta carrier:

    $$
    \boxed{\lambda_i(K)\subseteq\Lambda^pH,\qquad\dim H=p+1.}
    \tag{13}
    $$

    The common kernel again has codimension at most four.
3. A Segre model:

    $$
    \boxed{
    \lambda_i(k)=\rho_I\wedge a_i\wedge u(k),}
    \tag{14}
    $$

    where $\dim I=p-2$, $A=\langle a_0,a_1\rangle$ and $B=u(K)$ are disjoint two-planes in $V/I$, and $u:K\to B$ is surjective. Its total carrier has dimension $p+2$, and its common kernel has codimension exactly two.

These alternatives may overlap at degenerations. Outside a fixed alpha or beta carrier, the third model is the genuine low-rank possibility.

To prove this, first suppose the generic row rank is one. Choose two generic rows and write $\lambda_i(k)=f_i(k)\omega_i$. If the two output lines agree, the generic column has rank at most one, contrary to the hypothesis. Thus $\omega_0,\omega_1$ are independent. A generic row has rank one only if $f_0,f_1$ are proportional. After normalization,

$$
\lambda_i(k)=f(k)\omega_i.
$$

The two $\omega_i$ span a Grassmannian line, giving a fixed $(p-1)$-factor and a fixed $(p+1)$-carrier. Its common source kernel has codimension one.

Now let the generic row rank be two. Each generic row is a Grassmannian line and has its unique alpha factor $R_i$. Equations (6)--(8) still apply. Equal factors give alternative 1. Intersection dimension $p-3$ gives the fixed beta carrier by (7).

In the remaining intersection case $p-2$, use (9). Its outside maps $u_0,u_1$ have pointwise proportional values. If these maps are not scalar multiples, both images are contained in one common line in $Z$. Indeed, the rank-at-least-two case was already proved to force scalar proportionality; two nonzero rank-one maps with different output lines cannot have proportional values on a generic input. The entire exterior family then lies in the $(p+1)$-carrier $I+A+\mathbb Cz$, giving alternative 2.

Otherwise the same scalar absorption used above gives (3). Formula (10) and generic row rank two imply $\dim U=2$ or $3$. If $\dim U=3$, a generic line $\mathbb Ca_z$ must lie in $U$, so $A\subset U$ and $I+U$ is a fixed $(p+1)$-carrier. If $\dim U=2$ and $U\cap A\ne0$, then $I+A+U$ again has dimension at most $p+1$. These are alternative 2. The only remaining case is $\dim U=2$ and $U\cap A=0$, exactly (14).

Finally, in alternative 1 each of the two tail maps has rank at most two, so their total carrier modulo the common factor has dimension at most four; this gives the stated $p+3$ bound. In alternatives 1 and 2, the combined map $(\lambda_0,\lambda_1)$ has rank at most four, proving the common-kernel bound. In the Segre model its common kernel is $\ker u$, of codimension two.

## Degree of the remaining low-rank factor curve

In the fixed-beta alternative with generic row rank two, the alpha factor curve has Pluecker degree at most two.

Choose two fixed source vectors whose images span the generic row. Their exterior product in $\Lambda^2(\Lambda^pH)$ has homogeneous degree two in $[s:t]$. After removing any common scalar factor, these are the Pluecker coordinates of the row two-plane. Volume duality identifies $\Lambda^pH$ with $H^*$ up to a line, and the common $(p-1)$-factor $R_{[s:t]}$ is the annihilator in $H$ of that row two-plane. Grassmannian duality is linear on Pluecker coordinates. Therefore

$$
\boxed{\deg R_{[s:t]}\le2}
\tag{15}
$$

for the fixed-beta rank-two branch. The factor curve may be constant, a line, or a conic. In the fixed-alpha branch it is constant, and in the genuine Segre branch it is exactly the line (4).

This degree bound includes possible exceptional row-rank drops: common polynomial factors are canceled before interpreting the rational Grassmannian map, which extends across the missing points.

## The required moving-beta family remains

The family in [moving equality flags](shadow-moving-beta-family.md) has

$$
\lambda_i(\gamma,c_0,c_1)
=h_i\wedge\gamma+c_i\nu_R,
\qquad
\gamma\in\Lambda^{p-1}R,\quad\dim R=p.
$$

Its generic row is the full beta space

$$
\Lambda^p\bigl(R+\mathbb C(sh_0+th_1)\bigr)
$$

of rank $p+1$. It therefore satisfies neither the generic-alpha hypothesis of the first theorem nor the row-rank-at-most-two hypothesis of the second theorem. Its lack of a fixed $(p-2)$-factor is not contradicted.

Thus no theorem here replaces a general moving beta-support family by a common factor. The complete bilinear classification still requires the separate generic-beta-row branch.

## Use in the actual response problem

The alpha branch now has either a fixed $(p-1)$-factor or the exact shared-map form (3); low row rank has the bounded-carrier and kernel alternatives above. These are pointwise identities of the entire bilinear tensor, rather than independent choices of equality flags for each source point.

They preserve the distinction between an abstract exterior family and an actual response. Any actual application must still impose annihilation of the prescribed $D$ and first-layer coefficients, the injective joint-column lift, the affine compatibility term, and the Cartan equation. No choice of these data producing a global survivor is constructed or excluded here.
