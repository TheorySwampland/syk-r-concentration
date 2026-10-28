# A uniform raw exterior rank gap

Date: 2026-10-28. Status: the orbit-closure theorem, raw second-minimum rank, and the stated projected corollary below have complete algebraic proofs; independent review is pending. The general projected rank gap is not proved. No finite exterior-matrix instance, enumeration, or numerical rank certificate is used.

The unit [entry](../ENTRY.md) was read in full. This note is the raw/global branch of the remaining two-carrier problem. It does not replace the actual Lefschetz quotient by an ordinary exterior algebra. The projection loss is retained explicitly when the raw theorem is applied.

## Statement

Let \(V\) be an \(N\)-dimensional complex vector space, let \(2\le d\le N-2\), and let \(z\in\Lambda^dV\) be nondecomposable. For \(a\ge0\), define

$$
r_a(z)=\operatorname{rank}\left(
z\wedge-:\Lambda^aV\longrightarrow\Lambda^{a+d}V
\right).
$$

Binomial coefficients outside their usual range are zero. Put \(M=N-d-2\).

**Theorem.** Every such \(z\) satisfies

$$
\boxed{
r_a(z)\ge
\binom Ma+4\binom M{a-1}+\binom M{a-2}
=
\binom{N-d}a+2\binom{N-d-2}{a-1}.}
\tag{1}
$$

Equality is attained by

$$
z_{\mathrm{min}}
=e_1\cdots e_{d-2}
\left(e_{d-1}e_d+e_{d+1}e_{d+2}\right).
\tag{2}
$$

Thus (1) is the minimum raw multiplication rank among all nondecomposable \(d\)-forms, for each input degree \(a\). For \(1\le a\le N-d-1\), it is strictly greater than the decomposable rank \(\binom{N-d}a\). At the endpoint input degrees the two numerical ranks can agree.

No classification of every equality case in (1) is asserted. In particular, equality in one exterior degree should not be confused with a classification by tensor rank or secant rank.

## A small quotient detects every nondecomposable form

**Lemma.** For every nondecomposable \(z\in\Lambda^dV\), there is a linear projection \(P:V\to Q\), with \(\dim Q=d+2\), such that \((\Lambda^dP)z\) is nondecomposable. More precisely, it has the form

$$
e_1\cdots e_d+\eta f_1f_2,
\qquad
0\ne\eta\in\Lambda^{d-2}A,
\qquad
Q=A\oplus\langle f_1,f_2\rangle,
\quad \dim A=d.
\tag{3}
$$

**Proof.** Choose a nonzero exterior coordinate of \(z\), rescale it to one, and write \(V=A\oplus B\) so that

$$
z=e_1\cdots e_d+z_1+z_2+\cdots,
\qquad
z_j\in\Lambda^{d-j}A\otimes\Lambda^jB.
$$

The component \(z_1\) can be removed by a linear shear. Explicitly, it uniquely determines vectors \(b_i\in B\) such that the first-order term in

$$
(e_1+b_1)\cdots(e_d+b_d)
$$

equals \(z_1\). Apply the inverse shear fixing \(B\). The coefficient of \(e_1\cdots e_d\) stays one, and the new one-normal component is zero. Since an invertible shear preserves decomposability and \(z\) is not decomposable, the normalized form has some first nonzero component \(z_k\), with \(k\ge2\).

Choose a nonzero coordinate \(c_{I,J}\) of \(z_k\), where \(|I|=d-k\) and \(J\) is a \(k\)-element subset of a basis of \(B\). Choose \(k-2\) distinct basis vectors of \(A\) outside \(I\), and call their set \(T\). Define \(P\) as follows:

* \(P\) fixes \(A\).
* Two selected vectors in \(J\) are fixed and renamed \(f_1,f_2\).
* The other \(k-2\) vectors of \(J\) are sent bijectively to the vectors in \(T\).
* Every remaining basis vector of \(B\) is sent to zero.

This is a projection onto \(Q=A\oplus\langle f_1,f_2\rangle\). Its restriction to \(B\) has rank \(k\). Therefore all \(z_j\) with \(j>k\) vanish after projection. The components \(z_1,\ldots,z_{k-1}\) were already zero. The surviving \(z_k\) has exactly the form \(\eta f_1f_2\).

The coefficient of the \(A\)-monomial indexed by \(I\cup T\) in \(\eta\) is, up to sign, \(c_{I,J}\). No other \(A\)-index can contribute to that same coefficient: once the fixed \(T\) is removed from \(I\cup T\), the remaining set is exactly \(I\). Thus \(\eta\ne0\).

Finally, a decomposable \(d\)-form on \(A\oplus\langle f_1,f_2\rangle\) whose \(A\)-volume coordinate is nonzero represents the graph of a linear map \(A\to\langle f_1,f_2\rangle\). Its component with exactly one \(f\) factor determines that map. In (3) this component is zero, so a decomposable form would have to be the \(A\)-volume itself, contradicting \(\eta\ne0\). This proves the lemma. \(\square\)

The projection is allowed to mix the original complementary directions with \(A\). Coordinate projections alone would not suffice; for example, two disjoint volume monomials can have decomposable images in every coordinate quotient of the indicated dimension.

## Exact degeneration to the rank-four model

**Lemma.** The projective orbit closure of every nondecomposable \(z\in\Lambda^dV\) contains the model (2).

**Proof.** A linear projection is a limit of invertible linear maps. For the projection in the preceding lemma,

$$
g(t)=P+t(1-P)
$$

is invertible for \(t\ne0\), and \((\Lambda^dg(t))z\) tends to the nonzero form (3).

Choose a nonzero monomial coefficient \(\eta_I\) of \(\eta\), with \(|I|=d-2\). On \(A\), assign weight zero to the basis vectors indexed by \(I\), and weight one to the two remaining basis vectors. Assign weight one to each of \(f_1,f_2\).

The \(A\)-volume has weight two, and \(\eta_I f_1f_2\) also has weight two. Every other monomial of \(\eta f_1f_2\) has strictly larger weight, since it uses at least one of the two \(A\)-vectors outside \(I\). Consequently the projective weighted limit is

$$
\eta_I\left(e_{d-1}e_d+c f_1f_2\right),
\qquad c\ne0,
$$

after renaming the two missing \(A\)-vectors. Rescale one \(f\) vector to make \(c=1\).

If an affine one-parameter limit is preferred, replace the weight parameter by \(t^d\) and multiply the linear transformation on \(Q\) by \(t^{-2}\). On \(\Lambda^dQ\), the common lowest weight becomes zero and all higher weights remain positive. Thus the same nonzero limit is obtained through actual invertible maps for every \(t\ne0\).

The limit has the form (2), proving the lemma. \(\square\)

This argument is uniform in \(N,d\). It does not classify orbit closures, assume a bound on the number of decomposable summands of \(z\), or infer a secant-rank statement from a flattening rank.

## Raw rank and sharpness

For any fixed exterior degree \(a\), the matrix of multiplication by \(z\) depends linearly on the coordinates of \(z\). A nonzero minor at a limit point remains nonzero nearby. Hence multiplication rank cannot increase under the degenerations just constructed. Since invertible changes of basis preserve the raw rank,

$$
r_a(z)\ge r_a(z_{\mathrm{min}}).
$$

To compute the latter, factor the \(d-2\) common vectors in (2). Input monomials using one of those vectors are killed. On the remaining space, multiplication is by the rank-four two-form

$$
\omega_4=e_{d-1}e_d+e_{d+1}e_{d+2}
$$

on a four-dimensional summand, tensored with the exterior algebra of an \(M=N-d-2\) dimensional complement.

The three nonzero ranks of \(\omega_4\wedge-\) in its four-dimensional support are \(1,4,1\), in input degrees zero, one, and two. Thus

$$
r_a(z_{\mathrm{min}})
=\binom Ma+4\binom M{a-1}+\binom M{a-2}.
$$

Pascal's identity yields (1). The model (2) is nondecomposable: its common factor can be removed, and its residual two-form has rank four. This also proves sharpness.

## Consequence in the current source degree

Return to the actual carrier setup

$$
p=2s\ge4,\qquad N=3p+2,\qquad
z\in\Lambda^{p-1}W,
\qquad H_p=\binom{2p+2}{p}.
$$

Apply (1) with \(d=p-1\) and \(a=p+1\). Every nondecomposable \(z\), with no restriction on its linear annihilator, satisfies

$$
\boxed{
\dim(zE_{p+1})
\ge
\binom{2p+1}{p+1}
+4\binom{2p+1}{p}
+\binom{2p+1}{p-1}
=
\left(3+\frac2{p+1}\right)H_p.}
\tag{4}
$$

This extends the raw rank-four calculation previously used only after factoring the maximal possible linear annihilator.

The actual quotient rank is different. Let \(D=\omega^{p/2}\), let

$$
a_z=\dim\{v:vz=0\},
\qquad
r_D(z)=\dim\bigl((zE_{p+1}+DE_p)/DE_p\bigr).
$$

The accepted [projection-loss theorem](first-source-rank-gap.md) gives

$$
r_D(z)\ge
\dim(zE_{p+1})-\binom{3p+2-a_z}{p-a_z}.
\tag{5}
$$

The raw degeneration does not preserve \(D\). Equation (5), rather than invariance under the raw change of basis, is the justified passage to the actual quotient.

## A growing projected exclusion

**Corollary.** For every even \(p\ge6\), every nondecomposable \(z\in E_{p-1}\) with

$$
a_z\ge p/2
$$

satisfies

$$
\boxed{
r_D(z)\ge
\left(\frac{94}{35}+\frac2{p+1}\right)H_p
>\frac{66}{25}H_p.}
\tag{6}
$$

It therefore cannot belong to the remaining two-carrier rank band in [low-overlap-carrier.md](low-overlap-carrier.md).

**Proof.** Put \(p=2s\), and let \(b=p-a_z\le s\). The binomial term in (5) is \(\binom{2p+b+2}{b}\), which increases with \(b\). It is therefore at most \(\binom{5s+2}{s}\).

Set

$$
R_s=\frac{\binom{5s+2}{s}}{\binom{4s+2}{2s}}.
$$

For every \(s\ge2\),

$$
\boxed{R_s\le R_2=\frac{11}{35}<\frac9{25}.}
\tag{7}
$$

Here is a uniform ratio proof. Direct factorial cancellation gives

$$
\frac{R_{s+1}}{R_s}
=
\frac{
2(2s+1)(2s+3)(2s+4)
\prod_{j=3}^{7}(5s+j)}
{\prod_{j=3}^{6}(4s+j)^2}.
$$

Pair \((5s+7)(2s+4)\) with \((4s+5)(4s+6)\). Their ratio is at most \(3/4\) for \(s\ge2\), because

$$
3(4s+5)(4s+6)-4(5s+7)(2s+4)
=8(s-2)^2+28(s-2)+2>0.
$$

The factors \((2s+1)/(4s+3)\) and \((2s+3)/(4s+6)\) are at most \(1/2\). Each of the four remaining factors, paired in order with \(4s+3,4s+4,4s+4,4s+5\), is at most \(5/4\). Hence

$$
\frac{R_{s+1}}{R_s}
\le
2\cdot\frac34\cdot\frac12\cdot\frac12
\left(\frac54\right)^4
=\frac{1875}{2048}<1.
$$

This proves (7); its endpoint value is a scalar binomial identity, not an exterior rank instance.

Now combine (4), (5), and (7). The coefficient left after subtracting \(11/35\) is \(94/35+2/(p+1)\). Finally,

$$
\frac{94}{35}-\frac{66}{25}=\frac8{175}>0,
$$

which proves (6). \(\square\)

Thus, for \(p\ge6\), any remaining nondecomposable projected source must have

$$
\boxed{\dim\operatorname{Ann}_1(z)<p/2.}
\tag{8}
$$

The conclusion controls a linearly growing annihilator range, rather than only the maximal-annihilator residual two-form family.

## Literature boundary and remaining projected gap

The checked primary paper by Khaneja–Singh, [Theorems 4.1 and 4.3](https://arxiv.org/html/2609.04916v1#S4), classifies the same rank-four common-factor model for the second minimum **Hamming weight** of finite-field Grassmann codes. That metric counts evaluations at rational Grassmannian points; it is not the complex linear rank of the wedge map in (1). No rank inequality or equality classification here is imported from that coding theorem. The orbit-closure and multiplication-rank proofs above are self-contained.

The actual remaining source may have a smaller linear annihilator. Then the loss term in (5) is larger, and the raw theorem alone may not exceed the required projected threshold. Nothing in this note implies that every low projected-rank form has a large common exterior factor, a bounded secant representation, or a prescribed Lefschetz component. In particular the raw orbit degeneration must not be applied while holding \(D\) fixed.

The full projected next-rank gap, and hence elimination of all remaining two-carrier sources, remains unproved.

## Subsequent result

The full projected gap left open here, in the research range $p=2s\ge4$, $N=3p+2$, and $D=\omega^s$, is subsequently established in [grassmannian-normal-gap.md](grassmannian-normal-gap.md). Together with the actual carrier incidence, that theorem injects the full source after each fixed two-carrier quotient. A common base open for finitely many carrier tests then gives vanishing of the coefficient-linear universal response. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the universal-response conclusion without using the new rank-gap theorem. Both new derivations await separate independent review. The argument above is unchanged; general pencil/global-section descent and universal RC remain open.
