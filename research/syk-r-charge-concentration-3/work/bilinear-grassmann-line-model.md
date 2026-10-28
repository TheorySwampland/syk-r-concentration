# Four models for a linear family of Grassmannian lines

Date: 2026-10-28. Status: the pure exterior-geometric classification below is complete. It yields a uniform common-factor or bounded-carrier alternative, with the indicated kernel data. Actual first compatibility, source lifts, and Cartan elimination are separate.

The unit entry was reread in full. The required moving-beta example is one of the classified models. No finite exterior matrix or parameter-instance rank computation is used.

## Setup

Let \(V,K\) be finite-dimensional vector spaces over a characteristic-zero field, let \(p\ge4\), and let

$$
\lambda_0,\lambda_1:K\longrightarrow\Lambda^pV
$$

be linear. Assume

$$
(s\lambda_0+t\lambda_1)(k)
\quad\text{is decomposable or zero for every }(s,t),k,
\tag{1}
$$

and that \(\lambda_0(k),\lambda_1(k)\) are independent for generic \(k\).

Thus every generic column spans a Grassmannian line and has contraction shadow \(2p-1\). Conversely, the completed equality theorem gives (1) whenever that minimum-shadow condition holds for generic \(k\): the Plücker equations extend polynomially to all \(k,s,t\).

A constant change of the two row parameters is allowed. All displayed data are fixed with respect to \(k\) and \([s:t]\); they may depend on the actual base and first-layer coefficient field.

## Complete geometric classification

**Theorem.** The family is contained in at least one of the following four models.

**Fixed alpha factor.** There is a fixed \((p-1)\)-plane \(R\), a nonzero volume \(\rho_R\), and linear maps \(u_i:K\to V/R\) such that

$$
\boxed{\lambda_i(k)=\rho_R\wedge u_i(k).}
\tag{2}
$$

**Fixed beta carrier.** There is a fixed \((p+1)\)-plane \(H\) such that

$$
\boxed{\lambda_i(K)\subseteq\Lambda^pH.}
\tag{3}
$$

Within that space, the two maps are arbitrary subject to the stated generic independence.

**Shared-map factor model.** There is a fixed \((p-2)\)-plane \(I\), a nonzero volume \(\rho_I\), independent \(a_0,a_1\in V/I\), and one linear map \(u:K\to V/I\) such that

$$
\boxed{\lambda_i(k)=\rho_I\wedge a_i\wedge u(k).}
\tag{4}
$$

**Moving beta carrier.** There are fixed spaces \(R\subset S\subset V\), of dimensions \(p,p+2\), vectors \(h_0,h_1\) independent modulo \(R\), a volume \(\nu_R\), and linear maps

$$
\gamma:K\to\Lambda^{p-1}R,\qquad c_0,c_1\in K^*
$$

such that

$$
\boxed{\lambda_i(k)=h_i\wedge\gamma(k)+c_i(k)\nu_R.}
\tag{5}
$$

In the genuine generic-beta-row branch, \(\operatorname{rank}\gamma\ge2\), with the row-rank condition specified below.

The models need not be disjoint at degenerations. Every displayed model satisfies (1), and generic column independence is exactly the corresponding nondegeneracy condition on its linear maps.

In particular:

$$
\boxed{
\text{the total row span either has a fixed }(p-2)\text{-factor,}
\quad\text{or lies in a fixed }(p+2)\text{-carrier}.}
\tag{6}
$$

The factor alternative includes (2) and (4); the carrier alternative includes (3) and (5). Thus the entire geometric family reduces to two-form geometry after either factoring or exterior duality in its bounded carrier. This does not identify those two operations with any actual quotient operation.

## Why the four cases exhaust the family

Let \(r\) be the generic row rank of \(s\lambda_0+t\lambda_1\). Every row image consists of decomposable forms. At rank at least three, its alpha or beta type is unique. The two type loci are closed on the constant-rank Grassmannian, so one type holds on the generic row open.

For generic alpha rows, [bilinear-alpha-carrier.md](bilinear-alpha-carrier.md) proves exactly (2) or (4). It compares two row factors and uses the column adjacency condition. If the factors differ, their intersection has dimension \(p-2\); pointwise proportionality of the two tail maps then produces the one shared map \(u\).

For generic beta rows of rank at least three, [bilinear-beta-carrier.md](bilinear-beta-carrier.md) proves exactly (3) or (5). The carrier extends to a tautological bundle \(\mathcal H\) on the row parameter \(\mathbb P^1\). If

$$
\mathcal H=\bigoplus_{j=1}^{p+1}\mathcal O(-a_j),
\qquad a_j\ge0,\qquad A=\sum a_j,
$$

the columns are global sections of

$$
\Lambda^p\mathcal H(1)
=\bigoplus_j\mathcal O(1-A+a_j).
$$

Three independent row values require three \(a_j\ge A-1\), forcing \(A\le1\). Degree zero gives a fixed carrier. Degree one gives

$$
\mathcal H=R\otimes\mathcal O\oplus\mathcal O(-1),
$$

and its exterior-power sections are exactly (5), with the same \(\gamma\) in both rows. This retains exceptional row-rank drops.

Generic row rank at most two is completely covered in the alpha note. Rank one gives a scalar source functional times one fixed Grassmannian line. At rank two, the only alternatives are (2), (3), or (4) with the two-plane \(u(K)\) disjoint from \(\langle a_0,a_1\rangle\). The last has effective source dimension two and total carrier dimension \(p+2\).

No classification of unrelated row flags is being assumed. The normal forms classify the one bilinear tensor in (1).

## Kernel and flag in the shared-map model

For (4), put

$$
A=\langle a_0,a_1\rangle,\qquad U=u(K),\qquad
a_z=sa_0+ta_1.
$$

Then

$$
\boxed{
\ker\lambda_z=u^{-1}(\mathbf k a_z),\qquad
\ker\lambda_0\cap\ker\lambda_1=\ker u.}
\tag{7}
$$

Its row rank is

$$
\dim U-\dim(U\cap\mathbf k a_z).
$$

For \(u(k)\notin A\), the column equality flag is

$$
\boxed{
R_k=I+\mathbf k u(k),\qquad
H_k=I+A+\mathbf k u(k).}
\tag{8}
$$

The column rank drops to one when \(u(k)\in A\setminus\{0\}\), and to zero when \(u(k)=0\).

If \(U\cap A=0\), row rank is constant. If \(U\cap A\) is one line, there is one exceptional row where it drops by one. If \(A\subset U\), every row has rank \(\dim U-1\).

## Kernel and flag in the moving beta model

Identify \(\Lambda^{p-1}R\) with \(R^*\) using \(\nu_R\), and write \(x(k)\in R^*\) for \(\gamma(k)\). Put

$$
g=\operatorname{rank}x,\qquad
q=\operatorname{rank}\left[
(c_0,c_1):\ker x\longrightarrow\mathbf k^2\right]\le2.
$$

For every row parameter,

$$
\boxed{
\ker\lambda_{s,t}=\ker x\cap\ker(sc_0+tc_1),}
\tag{9}
$$

and

$$
\operatorname{rank}\lambda_{s,t}
=
g+
\begin{cases}
1,&(sc_0+tc_1)|_{\ker x}\ne0,\\
0,&(sc_0+tc_1)|_{\ker x}=0.
\end{cases}
\tag{10}
$$

The common source kernel and effective source dimension are

$$
\boxed{
Z=\ker(x,c_0,c_1),\qquad
\dim(K/Z)=g+q\le p+2.}
\tag{11}
$$

For \(q=2\), every row has rank \(g+1\). For \(q=1\), precisely one row parameter can have the lower rank \(g\). For \(q=0\), all rows have rank \(g\).

The column rank is two when \(x(k)\ne0\), one when \(x(k)=0\) but \((c_0(k),c_1(k))\ne0\), and zero exactly on \(Z\).

Every form in the whole family is divisible by the fixed volume of

$$
R_0=\operatorname{Ann}x(K)\subset R,\qquad \dim R_0=p-g.
\tag{12}
$$

In particular \(g=2\) supplies a fixed \((p-2)\)-factor even though the row carriers move. For \(g=p\), no positive-degree common factor is forced; the bounded carrier \(S\) remains.

For a generic column, the common factor is the hyperplane \(\ker x(k)\subset R\). Its \((p+1)\)-carrier is a hyperplane in the fixed \(S\). Relative to the chosen volume convention, it is the kernel of the linear functional on \(S\) whose restriction to \(R\) is \(x(k)\) and whose values on \(h_i\) are the corresponding signed \(c_i(k)\). Hence the column carrier itself varies through a linear system of hyperplanes of \(S\); it is not an independent arbitrary Grassmannian map.

The required example [shadow-moving-beta-family.md](shadow-moving-beta-family.md) is exactly (5) with \(g=p\), \(q=2\). Its lack of a fixed positive-degree factor is fully consistent with (6).

## Actual-use boundary

The source kernel \(Z\) in (7) or (11) is the kernel of the coefficient response. It is not automatically the first-compatible kernel, because the actual affine constant can act nontrivially on it. Likewise, a dense first-compatible source image does not assert that every compatible source passes the Cartan obstruction.

The separate actual analysis in [global-section-moving-beta-compatibility.md](global-section-moving-beta-compatibility.md) imposes those affine compatibility equations on (5). Its exclusions are additional conclusions, not part of the pure geometric theorem above.

All kernel and carrier statements are intrinsic algebraic constructions and survive arbitrary dependence on the fixed coefficient field. They do not require rationally selecting secant endpoints. No actual source or global section is constructed here, and no RC conclusion is inferred from the four geometric models.
