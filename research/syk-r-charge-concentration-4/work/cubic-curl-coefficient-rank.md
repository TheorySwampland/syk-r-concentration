# Coefficient rank of a two- or three-source curl equation

Date: 2026-11-01. Status: the fixed-source rank theorem and its actual cubic application below have complete derivations; independent review is pending. The theorem retains all three shared multiplier evaluations. It excludes additional source strata under stated endpoint-size bounds, but does not bound the unrestricted endpoint dimension.

The [entry](../ENTRY.md) was reread in full during this exploration. The [actual cubic endpoint action floor](cubic-endpoint-action.md) and the [full quotient-plane transfer](all-dimension-plane.md) are inputs. No finite physical parameter instance or numerical matrix rank is used.

## A bilinear curl with three coefficient directions

Let \(\mu:\mathcal B\otimes A\to T\) be a fixed bilinear map. For each \(a\in A\), write \(\phi_a:\mathcal B\to T\) for evaluation at a. Assume, on a specified source subspace S, that

\[
\operatorname{rank}\phi_a\ge m
\qquad(0\ne a\in S).
\tag{1}
\]

For a fixed source triple \(a=(a_1,a_2,a_3)\), its coefficient equation is the linear map

\[
\mathscr C_a:\mathcal B^{\oplus3}\longrightarrow T^{\oplus3},
\quad
(B_1,B_2,B_3)\longmapsto
(B_1a_2-B_2a_1,\ B_1a_3-B_3a_1,\ B_2a_3-B_3a_2).
\tag{2}
\]

Changing the basis of the three positions changes source and target by the corresponding invertible exterior-coordinate maps. Thus its rank depends on the full source tensor, not a preferred list of its coefficients.

**Fixed-source theorem.** Let \(t=\dim\langle a_1,a_2,a_3\rangle\), and suppose (1) holds on that span. Then

\[
\boxed{
\begin{array}{ll}
t=2:&\operatorname{rank}\mathscr C_a\ge2m+1,\\[2pt]
t=3,\ m\ge2:&\operatorname{rank}\mathscr C_a\ge2m+2.
\end{array}}
\tag{3}
\]

These are bounds on the coefficient equations for the fixed tensor. They do not count the source tensor as fixed in the later incidence.

## Two independent source coefficients

For t=2, change coordinates so that \(a_3=0\) and \(a_1,a_2\) are independent. Put

\[
r_0=\operatorname{rank}
\begin{pmatrix}\phi_{a_1}\\\phi_{a_2}\end{pmatrix},
\qquad
t_0=\dim(\operatorname{im}\phi_{a_1}+\operatorname{im}\phi_{a_2}).
\]

The first output of (2) depends only on \(B_1,B_2\) and has rank \(t_0\). The last two depend only on \(B_3\) and have rank \(r_0\). Hence

\[
\operatorname{rank}\mathscr C_a=r_0+t_0.
\tag{4}
\]

Both integers are at least m. If both were m, every \(\phi_{u a_1+v a_2}\) would factor from one fixed m-dimensional coefficient quotient to one fixed m-dimensional output space and would have rank m for every \((u,v)\ne0\). The determinant of this square pencil is a homogeneous polynomial of positive degree m, so it has a projective zero over \(\mathbb C\), a contradiction. Thus at least one integer exceeds m, proving the first line of (3).

## Three independent source coefficients

Set \(\phi_i=\phi_{a_i}\) and let r be the maximum rank in their three-dimensional linear span. The two output blocks containing \(\phi_3\), after choosing a rank-r third slice, give an immediate \(2r\)-rank submatrix of (2). If \(r\ge m+1\), the required \(2m+2\) bound follows.

The remaining case has r=m, so every nonzero linear combination of the three slices has rank exactly m. Normalize the third slice by decomposing coefficient and output spaces as

\[
\mathcal B=E\oplus K_0,\qquad T=F\oplus Q_0,
\qquad \dim E=\dim F=m,
\]

and writing

\[
\phi_3=\begin{pmatrix}I&0\\0&0\end{pmatrix},\qquad
\phi_i=\begin{pmatrix}A_i&B_i\\C_i&0\end{pmatrix},\quad i=1,2.
\tag{5}
\]

The zero lower-right blocks follow by differentiating the constant-rank condition at \(\phi_3\): a tangent maps its kernel into its image. This is a statement about the same slice plane.

Eliminate the two identity blocks contributed by \(\phi_3\) in (2). The remaining matrix has, among its entries, the following independent input/output portions:

* The first two \(K_0\) input copies map to the first F-output by \(B_2\) and \(-B_1\).
* The remaining E-input maps to the two later \(Q_0\) outputs by \(-C_1\) and \(-C_2\).

Consequently the residual rank is at least

\[
\dim(\operatorname{im}B_1+\operatorname{im}B_2)
+\operatorname{rank}\begin{pmatrix}C_1\\C_2\end{pmatrix}.
\tag{6}
\]

If both quantities are nonzero, they add at least two to the eliminated rank 2m.

If \(B_1=B_2=0\), the whole slice plane has common kernel \(K_0\). Quotient it out. Every nonzero slice is then an injection \(E\to T\), with \(\dim E=m\). A nonzero tensor in the kernel of the reduced curl map cannot have coefficient rank at most two: after changing the three-position basis, its third coefficient would be zero, and the third slice would kill each of the first two coefficients. Injectivity of that slice forces both to be zero.

Thus the reduced curl kernel is a linear subspace of \(E\otimes\mathbb C^3\) avoiding every nonzero tensor of rank at most two. The projective determinantal locus of rank at most two has codimension m−2 for m at least three. Projective intersection dimension therefore bounds the kernel dimension by m−2. For m=2 the same conclusion says the kernel is zero, since every tensor already has rank at most two. In either case

\[
\operatorname{rank}\mathscr C_a
\ge3m-(m-2)=2m+2.
\tag{7}
\]

If \(C_1=C_2=0\), the slice plane instead has a common m-dimensional image. Transpose the slices. The curl coefficient matrix is, up to fixed row and column conventions, the skew three-by-three block matrix of the slices; its transpose is the corresponding matrix for the transposed family. Its rank is unchanged. The preceding common-kernel argument therefore applies. This exhausts (6), proving the second line of (3).

The qualification m at least two is necessary: a three-dimensional family of scalar-valued nonzero functionals can have curl rank three, so a universal bound four at m=1 would be false.

## Application to the actual cubic endpoint

In the cubic first-failure setup, let the odd predecessor have dimension \(2p+1\), and put

\[
A=H_C^{p-1},\qquad T=H_C^{p+1},\qquad
\mathcal B=\Lambda^2W,\qquad r_A=\dim A.
\]

The multiplication is the actual shared exterior action. The endpoint theorem gives m=p+1 in (1), for every nonzero a, whenever the even predecessor has its known concentration. For p at least seven it gives m=p+4 on the stated generic open.

The projective source-tensor strata in \(A\otimes\mathbb C^3\) have dimensions

\[
\begin{array}{c|c}
t&\text{dimension}\\ \hline
1&r_A+1,\\
2&2r_A+1,\\
3&3r_A-1.
\end{array}
\tag{8}
\]

For t=1 the coefficient codimension at a fixed tensor is 2m. For t=2,3 use (3). Since m is at least five here, the single sufficient condition

\[
r_A\le\left\lfloor\frac{2m+2}{3}\right\rfloor
\tag{9}
\]

makes every dimension in (8) strictly less than its corresponding coefficient rank. Indeed it also implies \(r_A\le m-1\) and \(r_A\le2m-2\), which treat the lower-rank strata.

The incidence over each moving source-tensor stratum therefore has smaller dimension than the full three-multiplier parameter space. There are only three strata, and the full projective kernel incidence is closed. Hence (9) gives a nonempty generic coefficient open where the entire actual curl kernel vanishes.

Combining with the independent scalar third coefficient in the full plane transfer yields the following uniform cubic first-failure criteria:

\[
\boxed{
\begin{array}{ll}
p\ge4:&r_A\le\left\lfloor(2p+4)/3\right\rfloor
\quad\Longrightarrow\quad\text{no first failure},\\[3pt]
p\ge7:&r_A\le\left\lfloor(2p+10)/3\right\rfloor
\quad\Longrightarrow\quad\text{no first failure}.
\end{array}}
\tag{10}
\]

Here \(r_A\) is the endpoint dimension in dimension N−3, not the endpoint rank of the one-line quotient in dimension N−1. The full third correction remains present: after curl vanishing, projection of plane sections to the U component is injective, and its independent scalar coefficient gives the leading nonzero minor. No primitive term is set to zero.

## Remaining actual rank problem

The new structural input is the rank gain (3), including the constant-rank plane exceptions. Together with the actual endpoint action floor, it controls coefficient-rank-two and coefficient-rank-three curl tensors by full moving-source incidence.

The sufficient size bound (10) is not proved for every generic odd endpoint. Larger endpoint spaces can still support a nonempty source incidence, and dimension equality or excess does not establish its dominance. Thus this branch supplies a growing cubic propagation criterion but no universal cubic theorem or generic counterexample.
