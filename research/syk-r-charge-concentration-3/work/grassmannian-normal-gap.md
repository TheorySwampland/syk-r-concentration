# Grassmannian normal detection in the actual Lefschetz quotient

Date: 2026-10-28. Status: this note gives an all-parameter projected rank gap and its consequence for the full universal coefficient response. The proof is new and has not received a separate independent review. The conclusion does not by itself prove universal RC: its use in the remaining global-section problem must retain the distinction between a universal coefficient-linear map and a general pencil kernel.

The argument uses the actual quotient by \(D\), the tangent space to the full decomposable Grassmannian, and the first transverse coefficient of an arbitrary formal arc. No finite exterior matrix or parameter-instance rank is used.

## Statement

Put

$$
p=2s\ge4,\qquad N=3p+2,\qquad E=\Lambda W,\qquad
D=\omega^s,
$$

where \(\omega\) is symplectic. For \(z\in E_{p-1}\), let

$$
M_z:E_{p+1}\longrightarrow T=E_{2p}/DE_p,
\qquad a\longmapsto[az],
$$

and put

$$
H=\binom{2p+2}{p},\qquad
R_{\min}=\binom{2p+3}{p+1}-(2p+3).
$$

**Theorem.** Every nonzero decomposable \(z\) has rank \(R_{\min}\). Every nondecomposable \(z\) satisfies

$$
\boxed{\operatorname{rank}M_z>\frac{66}{25}H.}
\tag{1}
$$

The proof reduces every possible small-rank component to the isotropic decomposable point, but it uses the normal space to the full Grassmannian there. Nonisotropic decomposable directions are not classified as transverse directions.

## Constant rank on the full Grassmannian

Let \(z=y_1\cdots y_{p-1}\) be any nonzero decomposable form, without an isotropy assumption. If \(za=Db\), then

$$
D(y_i b)=0\qquad(1\le i\le p-1).
$$

The central Lefschetz map

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
$$

is an isomorphism. Hence \(y_i b=0\) for every \(i\), so \(b=z\ell\) for a one-form \(\ell\). Conversely \(D(z\ell)=z(D\ell)\). Therefore

$$
\boxed{zE_{p+1}\cap DE_p=D(zW).}
\tag{2}
$$

Multiplication by \(D\) on \(E_p\) is injective, and \(\dim zW=N-p+1=2p+3\). The raw image \(zE_{p+1}\) has dimension \(\binom{2p+3}{p+1}\), proving the first assertion of the theorem.

This is the level-zero case of the exact colon theorem in [first-source-colon.md](first-source-colon.md). It also explains why an additional allowance for changing rank along the Grassmannian is unnecessary.

## The actual first normal map

Fix an isotropic decomposable point

$$
z_0=e_1\cdots e_k,\qquad k=p-1,
$$

and put \(Y=\langle e_1,\ldots,e_k\rangle\). Let

$$
K=\ker M_{z_0},\qquad I=\operatorname{im}M_{z_0}.
$$

The first normal map in direction \(h\in E_k\) is

$$
B_h:K\longrightarrow T/I,\qquad a\longmapsto[ah].
\tag{3}
$$

By (2),

$$
K=YE_p+DW.
\tag{4}
$$

The summand \(DW\) is killed by every \(B_h\). By constant rank on the Grassmannian, (3) is zero for every vector in its affine tangent space

$$
\mathcal T=\Lambda^kY+\Lambda^{k-1}Y\,(W/Y).
$$

Thus \(h\mapsto B_h\) descends to the full Grassmannian normal space

$$
\mathcal N=E_k/\mathcal T.
\tag{5}
$$

Let \(P\) be the symplectic parabolic stabilizing \(Y\), and let \(B\subset P\) be a Borel subgroup. The family (3) is \(P\)-equivariant, up to the harmless scalar by which \(P\) acts on \(z_0\). In particular its rank strata in \(\mathbb P(\mathcal N)\) are closed and \(B\)-invariant.

## Classification of the possible lowest normal direction

Choose the symplectic decomposition

$$
W=Y\oplus H_0\oplus Y^*,
\qquad \dim H_0=p+4,
$$

and write

$$
\omega=\Omega_Y+\Omega_H,\qquad
\Omega_Y=\sum_{i=1}^k e_i f_i.
$$

Choose a standard positive basis \(u_1,\ldots\) for the isotropic half of \(H_0\).

**Normal lemma.** The \(B\)-fixed lines of \(\mathbb P(\mathcal N)\) are exactly the classes of

$$
h_{\mathrm{pr}}=e_1\cdots e_{k-2}u_1u_2
\tag{6}
$$

and

$$
h_j=\omega^j e_1\cdots e_{k-2j},
\qquad 1\le j\le s-1.
\tag{7}
$$

Here \(h_1\) may equivalently be represented by \(e_1\cdots e_{k-2}\Omega_H\); their difference is tangent to the full Grassmannian.

To prove the lemma, use the Levi subgroup \(\mathrm{GL}(Y)\times\mathrm{Sp}(H_0)\). Since it is reductive, a Levi-highest class in the quotient (5) has a Levi-highest lift. The standard exterior tensor decomposition gives such a lift as a linear combination, for fixed \(a,b,d\), of

$$
E_aF_b\,\Omega_M^t\Omega_H^{r-t}U_d,
\tag{8}
$$

where

$$
E_a=e_1\cdots e_a,\quad
F_b=f_{k-b+1}\cdots f_k,\quad
U_d=u_1\cdots u_d,
$$

$$
a+b\le k,\qquad
M=\langle e_{a+1},\ldots,e_{k-b}\rangle,
\qquad
2r=k-a-b-d.
$$

The allowed \(t\) are those for which the displayed exterior powers are nonzero. Formula (8) is also obtained directly by decomposing
\(\Lambda(Y\oplus Y^*)\) by its \(\mathrm{GL}(Y)\)-highest weights \((1^a,0,-1^b)\); the invariant insertions are powers of \(\Omega_M\). The \(H_0\) factor is its usual primitive Lefschetz decomposition.

Each term in (8) has \(Y\)-degree \(a+t\). A term survives in (5) exactly when

$$
k-a-t=b+t+2(r-t)+d\ge2.
\tag{9}
$$

Suppose first that \(b>0\). The positive root operator taking \(f_k\) to \(e_k\) has nonzero, mutually independent images on the terms in (8). For its image to be tangent, every surviving term must have equality in (9). This leaves only

$$
(b,t,r-t,d)=(1,0,0,1),\quad(1,1,0,0),\quad(2,0,0,0).
$$

In each case a positive cross-root taking \(f_k\) to a fresh positive vector of \(H_0\) has a nonzero image with \(Y\)-degree \(k-2\). The image is not tangent. Thus no \(B\)-fixed normal line has \(b>0\).

Now let \(b=0\), so \(k-a=2r+d\). If \(r+d\ge3\), every cross-root derivative of (8) still has \(Y\)-degree at most \(k-2\). Hence being killed modulo \(\mathcal T\) means being killed literally. The lift is then a highest vector for the entire symplectic group. Its exterior highest-weight classification is exactly \(d=0\) and the line (7).

The remaining possibilities are explicit. For \(r+d=2\), the case \((r,d)=(0,2)\) gives (6). The case \((2,0)\) again has all cross-root derivatives outside \(\mathcal T\), so gives \(h_2\). In the case \((1,1)\), a lift is

$$
E_{k-3}(c_0\Omega_H+c_1\Omega_M)u_1.
$$

Cross-roots paired trivially with \(u_1\) force \(c_0=c_1\). A cross-root paired nontrivially with \(u_1\) then leaves the nonzero normal term \(E_{k-3}e_i\Omega_H\), forcing both coefficients to vanish. For \(r+d=1\), the case \((0,1)\) is tangent, while \((1,0)\) gives \(h_1\). The case \(r+d=0\) is tangent. This proves the lemma.

By the Borel fixed-point theorem, the closure of the \(B\)-orbit of every nonzero normal class contains one of (6)--(7). Upper semicontinuity of rank therefore gives

$$
\operatorname{rank}B_h\ge
\min\left\{\operatorname{rank}B_{h_{\mathrm{pr}}},
\operatorname{rank}B_{h_j}:1\le j\le s-1\right\}
\quad(h\ne0\text{ in }\mathcal N).
\tag{10}
$$

The classification concerns the full quotient (5). In particular it does not omit directions tangent to the nonisotropic part of the Grassmannian.

## Exact rank of the primitive normal direction

Write

$$
\sigma=e_1\cdots e_{p-3},\qquad
z_0=\sigma ab,\qquad h_{\mathrm{pr}}=\sigma uv,
$$

where \(a,b,u,v\) are four independent isotropic vectors modulo \(\operatorname{supp}\sigma\). Then

$$
\boxed{
\operatorname{rank}B_{h_{\mathrm{pr}}}
=
2\binom{2p+1}{p}
-\frac{(p+1)(p+2)(p+6)}6.}
\tag{11}
$$

Here is an actual-quotient derivation. After extracting \(\sigma\), the raw first-normal image modulo the old image is

$$
\frac{uv(a,b)E_p+abE_{p+1}}{abE_{p+1}},
$$

of dimension \(2\binom{2p+1}{p}\): retain exactly one of \(a,b\), retain both \(u,v\), and choose the remaining \(p\) factors from \(2p+1\) directions.

Any \(D\)-preimage of an element of this common-\(\sigma\) image is divisible by \(\sigma\), by the same central argument as (2). Put \(V=W/\operatorname{supp}\sigma\), of dimension \(2p+5\). The remaining preimage has degree three. Let

$$
J=(ab,auv,buv)\subset\Lambda V.
$$

The required preimage space is the degree-three kernel of multiplication by the induced \(\omega^s\) modulo \(J\), together with \(J_3\). Its dimension is

$$
\dim J_3+\dim\ker\left(\omega^s:(\Lambda V/J)_3
\longrightarrow(\Lambda V/J)_{p+3}\right).
\tag{12}
$$

One has \(\dim J_3=2p+5\). The old image alone has a \(D\)-preimage of dimension \(2p+3\). Thus the extra loss in the raw first-normal image is two plus the kernel dimension in (12).

For completeness, that latter kernel is computed uniformly as

$$
\boxed{\binom p3+4\binom p2+5p.}
\tag{13}
$$

The quotient symplectic form on \(V\) has a null space of dimension \(p-3\). Split its symplectic part into the four pairs containing \(a,b,u,v\), and a symplectic space \(R\) of dimension \(p=2s\). On the four-pair algebra modulo \(J\), decompose by fixed exterior singletons. The active paired variables are commuting square-zero variables. Their allowed supports are the faces of the graph with vertices \(a,b,u,v\) and all edges except \(ab\), with no faces of size three.

For the multiplication operator given by the sum of the four paired variables, the Jordan strings of center two are exactly

| Multiplicity | Exterior bottom degree | Exterior top degree |
| --- | --- | --- |
| \(1\) | \(0\) | \(4\) |
| \(4\) | \(1\) | \(3\) |
| \(5\) | \(2\) | \(2\) |

Every other string has center at least three. The first row follows from the face dimensions \(1,4,5\): the vertex-to-edge incidence matrix has rank four because the graph is connected and has an odd cycle. The second row is the one bottom string in the link of each vertex, and the third row consists of the five maximal allowed edges. A fixed negative singleton gives center at least three: with one such singleton the remaining three-vertex graph has minimum center two before the degree shift; with two or more, the claim follows directly from the remaining vertex or edge string. Thus no lower-center string has been omitted.

Tensor with \(\Lambda R\), whose Lefschetz center is \(s\). In total degree three, the three displayed types contribute respectively

$$
\binom p3,\qquad \binom p2,\qquad p
$$

to the kernel of the \(s\)-th power. This follows from the elementary tensor rule for two Lefschetz strings: the length-two type contributes \(P^1R\oplus P^3R\), the length-one type contributes \(P^0R\oplus P^2R\), and the length-zero type contributes \(P^1R\). Their dimensions are the three displayed binomial quantities. At \(s=2\), \(P^3R=0\) and the same formula holds. Strings of center at least three are injective from degree three under the \(s\)-th power. A positive degree from the null space reduces the active source degree to at most two and therefore also contributes no kernel. This proves (13).

Combining (12)--(13), the extra loss is

$$
2+\binom p3+4\binom p2+5p
=\frac{(p+1)(p+2)(p+6)}6,
$$

proving (11).

The exact formula gives the required strict normal margin for every \(p\ge4\):

$$
\boxed{
R_{\min}+\operatorname{rank}B_{h_{\mathrm{pr}}}
>\frac{66}{25}H.}
\tag{14}
$$

Indeed the difference is

$$
\left(\frac9{25}+\frac2{p+1}\right)H
-\frac{p^3+9p^2+32p+30}{6}.
$$

Using \(H\ge\binom{2p+2}{4}\), multiply by \(150\) to obtain the lower-bound numerator

$$
36p^4+211p^3-234p^2-859p-750.
$$

After \(p=t+4\), this is

$$
36t^4+787t^3+5754t^2+16613t+14790>0.
$$

## The Lefschetz normal direction

The companion note [lefschetz-normal-rank.md](lefschetz-normal-rank.md) proves

$$
\boxed{
R_{\min}+\operatorname{rank}B_{h_j}>
\frac{66}{25}H
\quad(1\le j\le s-1,\ s\ge2).}
\tag{15}
$$

Its uniform \(s\ge3\) argument combines the exact highest-vector rank \(R_j\), its monotonicity in \(j\), and

$$
\operatorname{rank}B_{h_j}\ge R_j-2R_{\min}.
$$

It proves the strict scalar estimate \(R_1>R_{\min}+66H/25\) directly from the extraction formula. The remaining endpoint is handled by a uniform isolated three-dimensional Lefschetz block, giving

$$
\operatorname{rank}B_{h_1}
\ge3\left[\binom{p+4}{3}-(p+4)\right].
$$

The block is formed by the degree-two complement to \(af_a+bf_b\) in \(\Lambda(a,b,f_a,f_b)/(ab)\); its \(D\)-preimages are retained. Thus (15) is an actual normal rank statement, not a raw wedge-rank estimate.

Together, (10), (14), and (15) prove that every nonzero full-Grassmannian normal class satisfies

$$
\boxed{R_{\min}+\operatorname{rank}B_h>\frac{66}{25}H.}
\tag{16}
$$

## Passage from an arbitrary arc to its first normal coefficient

Let \(X\) be the projective determinantal locus where \(\operatorname{rank}M_z\le66H/25\). The notation means the corresponding integer rank bound. It is closed and \(\mathrm{Sp}(W)\)-invariant.

Every irreducible component is stable under the connected symplectic group. By Borel fixed-point, it contains a highest-vector line

$$
[\omega^j e_1\cdots e_{p-1-2j}],\qquad0\le j\le s-1.
$$

All positive-\(j\) lines are outside \(X\), by [first-source-colon.md](first-source-colon.md), or directly by the stronger rank estimates used in (15). Therefore any component of \(X\) contains the isotropic decomposable point \([z_0]\).

Suppose a component is not contained in the decomposable Grassmannian. Choose a formal arc \(z(t)\) on that component through \(z_0\) whose generic point is not decomposable. Because the Grassmannian is smooth, local coordinates split into its tangent coordinates and its normal coordinates. Set the latter coordinates to zero to obtain a formal Grassmannian arc \(g(t)\). There is a finite first transverse order \(m\) with

$$
z(t)-g(t)=t^m h+O(t^{m+1}),
\qquad h\ne0\text{ in }\mathcal N.
\tag{17}
$$

This construction retains all lower tangent coefficients and all higher-order corrections. It does not move \(D\) by a general linear coordinate change.

Choose an invertible \(R_{\min}\)-minor of \(M_{z_0}\), and form the local Schur complement \(S(z)\). Then

$$
\operatorname{rank}M_z=R_{\min}+\operatorname{rank}S(z)
$$

near \(z_0\). By (2), \(S\) vanishes identically on the entire Grassmannian. Its derivative at \(z_0\) is exactly (3). Equation (17) therefore yields

$$
S(z(t))=t^m B_h+O(t^{m+1})
$$

after fixed source and target identifications. Hence

$$
\operatorname{rank}_{\mathbb C((t))}M_{z(t)}
\ge R_{\min}+\operatorname{rank}B_h
>\frac{66}{25}H
$$

by (16), contradicting \(z(t)\in X\). Thus \(X\) is contained in the decomposable Grassmannian, proving (1).

## Consequence for the actual two-carrier response

The saved actual incidence theorem in [low-overlap-carrier.md](low-overlap-carrier.md) says that, on a nonempty base open for each fixed pair of decomposable coefficient carriers, a surviving kernel of the projected full base map must have only its first source component \(z\) nonzero. It must be nondecomposable and satisfy

$$
\operatorname{rank}M_z<\frac{33}{25}v\le\frac{66}{25}H,
$$

where \(v\) is the actual dimension of that two-carrier sum. This contradicts (1). Consequently the full actual base map is injective after every fixed two-carrier quotient on a nonempty actual base open.

Choose finite decomposable spanning sets for all coefficient slots and intersect the resulting finitely many opens. Every coefficient of the full polarized universal response \(\Psi(L)\) that lies in the actual base image must then vanish modulo \(D\). The accepted full modulo-\(D\) faithfulness theorem in [global-obstruction-closure.md](global-obstruction-closure.md) gives

$$
\boxed{
\operatorname{im}\Psi\cap
\bigl(\operatorname{Sym}^2\mathcal A^*\otimes CZ\bigr)=0
}
\tag{18}
$$

on that actual generic base open. In particular the pure critical principal-image kernel remaining in [mixed-response-reduction.md](mixed-response-reduction.md) is zero.

Equation (18) settles the full coefficient-linear universal-\(L\) obstruction, without a degree, transfer-rank, or operator-order cutoff. A separate global argument is still required wherever a nonzero pencil kernel has not been shown to produce such a universal coefficient-linear map. No conclusion about those unresolved descent steps, or about universal RC itself, is silently added.
