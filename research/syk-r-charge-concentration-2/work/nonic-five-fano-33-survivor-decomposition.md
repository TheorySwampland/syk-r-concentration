# Decomposition of the surviving nonic family

Date: 2026-10-20. Status: analytic decomposition and universal parity bounds, with a bounded degree-flow plan. No physical basis, coefficient sample, multiplication matrix, or numerical rank is used here.

The two surviving extensions obey

\[
h^{12}(C)\ge88\quad(w584),\qquad
h^{12}(C)\ge96\quad(w576).
\tag{1}
\]

Their corresponding universal raw-kernel bounds are \(5544\) and \(5552\). These do not exclude the target \(5561\), or equivalently the full-incoming cohomology target \(105\). The lower bounds leave \(17\) and \(9\) cohomology dimensions of slack.

## Full-block quotient

Keep the four full Fano blocks, partial labels \(\{3,4,5,6,7\}\), and \(b=(0,0,0,0,3)\) from the [accepted character obstruction](nonic-five-fano-33-character-obstruction.md). The two allowed charge spaces have the forms

\[
\begin{aligned}
H_{584}&=\langle(1,0,0,0,0),(0,1,1,1,0),b\rangle,\\
H_{576}&=\langle(1,1,0,0,0),(0,0,1,1,0),b\rangle.
\end{aligned}
\]

Thus their full blocks split into independent diagonal-charge regions of sizes \(1+3\) and \(2+2\). Write \(H_{\mathrm f}\) for the two-dimensional allowed charge space on the four full blocks, and \(\eta\in(\mathbf F_2^3)^4/H_{\mathrm f}\) for a full quotient character.

For a region of \(r\) full blocks, a character type is \((n_0,n_1,n_O)\), where \(n_0+n_1+n_O=r\) and \(n_0\le n_1\). The six labels outside \(\{0,1\}\) form type \(O\). Adding the region's diagonal charge exchanges \(n_0,n_1\). Its character multiplicity is

\[
m_r(n_0,n_1,n_O)=
\frac{r!\,6^{n_O}}{n_0!n_1!n_O!}
\begin{cases}
1,&n_0<n_1,\\
\tfrac12,&n_0=n_1.
\end{cases}
\tag{2}
\]

| Region size | Type and multiplicity |
| --- | --- |
| \(1\) | \((0,1,0):1;\ (0,0,1):3\) |
| \(2\) | \((0,2,0):1;\ (1,1,0):1;\ (0,1,1):12;\ (0,0,2):18\) |
| \(3\) | \((0,3,0):1;\ (1,2,0):3;\ (0,2,1):18;\ (1,1,1):18;\ (0,1,2):108;\ (0,0,3):108\) |

The character totals are \(4,32,256\), respectively. For \(1+3\), multiply the two regional multiplicities. For \(2+2\), the two equal-size regions may be exchanged: equal types have multiplicity \(m^2\), and unequal types have multiplicity \(2m_1m_2\).

There are consequently \(12\) full quotient types for `w584` and \(10\) for `w576`, each accounting for \(1024\) full quotient characters. The partial quotient has three normalizer types of multiplicities \(1,1,2\), yielding exactly \(36\) and \(30\) full wall types. These are exact orbits for the stated block coordinate normalizer: local maps fix label \(1\), unequal-size regions cannot be exchanged, and equal-size regions can.

These orbit counts justify universal dimension and support calculations. They do not identify actual matrices for a fixed coefficient lacking that coordinate symmetry.

## Partial-block algebra

Set

\[
z=e_3,\quad E=\langle e_4,e_7\rangle,\quad
F=\langle e_5,e_6\rangle,\quad
\alpha=e_4\wedge e_7,\quad\beta=e_5\wedge e_6,
\]

and let \(R=V_{\mathrm{full}}\oplus\langle z\rangle\), of dimension \(29\). Modulo \(b=3\), the coordinate \(z\) is neutral, the two coordinates in \(E\) have the same nonzero charge, and the two in \(F\) have a different nonzero charge. Therefore every allowed coefficient has exactly the form

\[
C=C_{00}+\alpha C_{10}+\beta C_{01}+\alpha\beta C_{11},
\qquad
C_{ij}\in(\Lambda^{9-2i-2j}R)_0,
\tag{3}
\]

where the subscript zero means neutral full quotient charge. The four coefficient components are independent parameters in these spaces; the same \(C_{00}\) is shared by every sector below.

| Partial quotient sector | Underlying module | Differential after removing copy factors | Copy count | Reduced wall degree |
| --- | --- | --- | ---: | ---: |
| Neutral | \(\Lambda R\otimes\langle1,\alpha,\beta,\alpha\beta\rangle\) | Full expression (3) | \(1\) | \(12\) |
| Odd in \(E\), even in \(F\) | \(E\otimes\Lambda R\otimes\langle1,\beta\rangle\) | \(C_{00}+\beta C_{01}\) | \(2\) | \(11\) |
| Even in \(E\), odd in \(F\) | \(F\otimes\Lambda R\otimes\langle1,\alpha\rangle\) | \(C_{00}+\alpha C_{10}\) | \(2\) | \(11\) |
| Odd in both | \(E\otimes F\otimes\Lambda R\) | \(C_{00}\) | \(4\) | \(10\) |

The reduced odd-one complex retains the even sector of its remaining two-coordinate pair. It is not an unrestricted \(31\)-variable coefficient family. The reduced odd-both complex is a \(29\)-variable problem, but its coefficient is shared with both odd-one sectors and the neutral sector. These decompositions do not license independent coefficient choices for the separate blocks.

For the pairing signs, choose the displayed ordered bases of \(E,F\) and a fixed global coordinate order. The odd-both copy pairing is, up to the resulting global sign, the tensor product of the two alternating two-dimensional volume pairings. It is a symmetric four-dimensional factor. The differential itself consists of four identical \(C_{00}\)-multiplication maps.

Let

\[
Q_\eta(t)=\sum_d\dim(\Lambda^dV_{\mathrm{full}})_\eta\,t^d.
\]

The wall dimensions per displayed copy are

\[
\begin{aligned}
D_{00,\eta}&=[t^{12}](1+t)(1+t^2)^2Q_\eta,\\
D_{10,\eta}&=[t^{11}](1+t)(1+t^2)Q_\eta,\\
D_{11,\eta}&=[t^{10}](1+t)Q_\eta.
\end{aligned}
\tag{4}
\]

Their incoming dimensions use degrees \(3,2,1\) in the same three polynomials. As a consistency identity,

\[
D_{00,\eta}+4D_{10,\eta}+4D_{11,\eta}
=[t^{12}](1+t)^5Q_\eta.
\]

No coordinate equivalence with a previously certified \(31\)-variable architecture is asserted.

## Alternating parity

The two reduced odd-one wall forms are alternating: their source degree is \(11\), and their ambient top degree is \(31=11+9+11\). Exterior duality preserves each full quotient sector because the total full charge is zero and the remaining partial pair is even.

Put

\[
K(t)=(1+t)(1+t^2),\qquad
d_\eta=[t^{11}]KQ_\eta,\qquad
e_\eta=[t^2]KQ_\eta,\qquad
\delta_\eta=(d_\eta-e_\eta)\bmod2.
\tag{5}
\]

The explicit charge-zero incoming witness in the [accepted note](nonic-five-fano-33-character-obstruction.md#incoming-witness) belongs to both families. Hence their incoming maps are injective on a common nonempty open subset. On that subset, each reduced odd-one block has

\[
h_{\mathrm{red},\eta}
=d_\eta-e_\eta-\operatorname{rank}B_{\mathrm{red},\eta}
\ge\delta_\eta,
\qquad
h_{\mathrm{red},\eta}\equiv\delta_\eta\pmod2,
\]

because an alternating matrix has even rank. The outgoing rank inequality is determinantal and closed, so it extends to the entire coefficient family. Incoming rank can only decrease away from the open set; therefore the same lower bound on reduced cohomology holds everywhere.

The two odd-one sectors and two copies in each give

\[
h^{12}(C)\ge4\sum_\eta\delta_\eta.
\tag{6}
\]

For a finite base field, the open-density argument is over its algebraic closure and is then restricted to base-field coefficients.

## Parity calculation

The retained full-block charge polynomials are

\[
A=1+7t^3+7t^4+t^7,\qquad
M=t+3t^2+4t^3+4t^4+3t^5+t^6.
\]

A regional type has polynomial

\[
R_{n_0,n_1,n_O}
=A^{n_0}M^{n_1+n_O}+A^{n_1}M^{n_0+n_O},
\tag{7}
\]

and \(Q_\eta\) is the product for the two regions.

The following polynomial identities are in \(\mathbf F_2[t]\), used only to compute parity of integer dimensions:

\[
\begin{aligned}
A&=(1+t^3)(1+t^4),&
M&=t(1+t)(1+t^4),\\
S=A+M&=(1+t)(1+t^2)(1+t^4),&
Z=S^2&=\sum_{j=0}^7t^{2j},\\
T=MS&=t+t^5+t^9+t^{13}.&&
\end{aligned}
\]

For \(\ell(Q)=[t^{11}]KQ+[t^2]KQ\pmod2\), direct multiplication gives

| \(Q\) | \([t^{11}]KQ\bmod2\) | \([t^2]KQ\bmod2\) | \(\ell(Q)\) |
| --- | ---: | ---: | ---: |
| \(Z^2\) | \(1\) | \(1\) | \(0\) |
| \(ZT\) | \(0\) | \(1\) | \(1\) |
| \(T^2\) | \(1\) | \(1\) | \(0\) |

For `w576`, the four size-two regional types in the earlier table reduce to \(Z,0,T,0\). Thus \(\delta_\eta=1\) exactly when one region has the multiplicity-one \(Z\) type and the other the multiplicity-twelve \(T\) type. Consequently

\[
\sum_\eta\delta_\eta=2\cdot1\cdot12=24.
\]

For `w584`, only the size-one type \(S\), of multiplicity one, survives modulo two. Multiplying it by the six size-three types in their displayed order gives

\[
Z^2+ZT+T^2,\quad ZT+T^2,\quad ZT,\quad0,\quad T^2,\quad0.
\]

The first three have \(\ell=1\), so

\[
\sum_\eta\delta_\eta=1+3+18=22.
\]

This proves (1). On the full-incoming open set, raw nullity is \(5456+h^{12}\). Applying the accepted determinantal-closedness argument gives the universal raw bounds \(5544\) and \(5552\).

## Bounded degree-flow gate

For a full \(G/H_3\) quotient character \(\chi\) and a union \(J\) of the five coordinate blocks, let \(m_J\) be its coordinate count and

\[
a_{\chi,J}(r)=
\#\{S:|S|=12,\ [\operatorname{char}S]=\chi,\ |S\cap J|=r\}.
\]

All these weights come from the eight allowed character shifts and the retained local polynomials. No exterior basis is needed. Let \(D_J\subseteq\{0,\ldots,9\}\) be a safe superset of the possible \(J\)-degrees of allowed degree-nine coefficient monomials. If source and partner have \(J\)-degrees \(r,s\), a nonzero physical pairing requires

\[
m_J-r-s\in D_J.
\tag{8}
\]

Use \(13\) left and \(13\) right degree vertices, each with capacity \(a_{\chi,J}(r)\), and join \(r\) to \(s\) whenever (8) holds. Every matching in the physical support graph pushes to a feasible capacitated flow here. Thus, if the maximum flow is \(f_{\chi,J}\),

\[
\dim\ker B_{C,\chi}\ge
\Delta_\chi:=\max_J\bigl(d_\chi-f_{\chi,J}\bigr)
\quad\text{for every }C.
\tag{9}
\]

The graph is an upper approximation to physical support. A positive deficiency is a valid obstruction; zero deficiency is not a physical rank certificate. Taking a maximum over \(J\) avoids adding overlapping kernel lower bounds.

The simple threshold cut is the special case

\[
\dim\ker B_{C,\chi}\ge
\sum_{r\ge k}a_{\chi,J}(r)
-\sum_{s\le m_J-k}a_{\chi,J}(s).
\]

The coefficient-degree restriction adds useful missing edges. On the three-full-block region of `w584`, possible coefficient degrees at most nine are \(\{0,3,4,5,6,7,8,9\}\). On either two-full-block region of `w576`, they are \(\{0,2,3,4,5,6,7,8,9\}\).

Subtract the incoming dimension \(E_\chi\) from (9) and take the nonnegative part. On the full-incoming open set, sharpen this bound by:

* Rounding upward to \(2\delta_\eta\pmod4\) in an odd-one sector, because it consists of two identical alternating reductions.
* Rounding upward to a multiple of four in an odd-both sector, because it consists of four identical complexes.
* Leaving the neutral sector unrounded.

The resulting outgoing-rank bound extends to all coefficients by determinantal closedness. It therefore gives the same rounded cohomology lower bound everywhere.

The authorized fixed batch consists of both survivors, their \(36+30=66\) character types, and the \(31\) nonempty block unions. Each network has at most \(169\) internal edges. Local polynomial products can be cached as \(A^aM^b\), with \(a+b\le4\), optionally times one of four partial charge polynomials; at most \(75\) short polynomials suffice. Record exact capacities, flow values and minimum cuts for deficient cases, multiplicities, and the resulting raw and rounded cohomology bounds. Each stage has a \(30\)-second and \(256\)-MiB limit, and every artifact must remain below \(10\) MiB. This analytic note does not contain or anticipate the batch result.

## Physical continuation

The [retained \(H_2\) metadata](nonic-five-fano-33-h2-kernel-census.json) has maximum old wall dimension \(47766\). Both surviving \(H_3\) families have an actual merged character of dimension \(95532\): the representative \((2,2,2,2,0)\) and its extra-charge translate both remain in the old all-\(O\), partial-neutral type of dimension \(47766\). No merged block can be larger than twice that old maximum.

The partial decomposition reduces the two odd-one sectors to alternating blocks of maximum dimension \(44564\) per copy. The odd-both sectors reduce to symmetric blocks of maximum dimension \(20192\) per copy. These maxima follow by pairing the retained old partial-type dimensions; they are attained in the all-\(O\) type. For the odd-both maximum, the only larger individual old partial-type-one value is \(42480\); its partner is \(36096\) for `w584` and \(35112\) for `w576`, and both sums are below \(2\cdot40384\).

The neutral sector still has the \(95532\)-dimensional block. A full float32 square of that size would require \(36505452096\) bytes. Retaining \(H_2\) and treating the extra charge perturbatively keeps old wall widths at most \(47766\); one raw coordinate-star cross array then has the dimension-only upper bound \(47766^2=2281590756\) bytes. This bound excludes factors and workspace and is not a numerical resource authorization.

The economical next actual-coefficient architecture is therefore an old-\(H_2\) coefficient plus its extra-charge perturbation, with the partial copy decomposition used where applicable. It must preserve a single shared coefficient across all character blocks. The independently established [common/common vanishing](nonic-five-fano-33-common-pair-gate-result.md) means that actual old kernels and higher Schur terms remain necessary; common-space dimensions alone cannot certify a perturbative gain.
