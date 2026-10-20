# Partial five-Fano obstruction at the next nonic wall

Date: 2026-10-20. Author: Lacia research team.

Status: exact combinatorial exclusion of the proposed coefficient family. This is a new family viability calculation, not a numerical rank witness or an independent review of the existing nonic proof. The unit entry was read in full.

The proposed \(q=9,n=33,p=12\) family cannot meet the conditional raw wall target \(5561\) for full RC at \(N=34\). Its most favorable quotient choice has a fixed degree-twelve kernel of dimension **\(3\,415\,980\)**. The obstruction holds for every coefficient in the family. It says nothing adverse about generic unrestricted nonic coefficients.

## Family

Use four complete Fano blocks, each with coordinate labels \(1,\ldots,7\in\mathbb F_2^3\), followed by a five-coordinate block with labels

\[
\{3,4,5,6,7\};
\]

thus the deleted labels are \(1,2\), and the total top character is

\[
\tau=(0,0,0,0,3).
\]

Write \(v=(1,1,1,1,w)\), with \(w\ne0\), and allow the full physical coefficient space

\[
\mathcal C_w=(\Lambda^9V)_\tau\oplus(\Lambda^9V)_{\tau+v}.
\tag{1}
\]

The partial-block stabilizer has three nonzero character orbits, represented by \(w=3,1,4\): the sum of the two deleted labels, either deleted label, and a label outside their plane. Consequently these three cases exhaust the quotient choices up to the available coordinate symmetry.

If \(w\ne3\), both allowed coefficient charges are nonzero on the partial block. Every coefficient monomial therefore meets that block. Its five-dimensional volume times \(\Lambda^7\) of the remaining \(28\) variables lies in the common wall kernel, giving the immediate lower bound

\[
\binom{28}{7}=1\,184\,040>5561.
\tag{2}
\]

Only \(w=3\) evades this first obstruction, and the exact count below excludes it too.

## Character census

The full-block character polynomials are

\[
A=1+7t^3+7t^4+t^7,\qquad
M=t+3t^2+4t^3+4t^4+3t^5+t^6.
\]

For the partial block they are

\[
\begin{aligned}
P_0&=1+2t^3+t^4,\\
P_3&=t+2t^2+t^5,\\
P_1=P_2&=2t^2+2t^3,\\
P_4=P_5=P_6=P_7&=t+t^2+t^3+t^4.
\end{aligned}
\tag{3}
\]

Thus \(\dim(\Lambda^9V)_\tau=[t^9]A^4P_3=1506\), and the exact coefficient dimensions are:

| Last component \(w\) | Dimension at \(\tau\) | Dimension at \(\tau+v\) | Total |
| ---: | ---: | ---: | ---: |
| \(3\) | 1506 | 1896 | **3402** |
| \(1\) | 1506 | 676 | 2182 |
| \(4\) | 1506 | 1115 | 2621 |

For the only candidate \(w=3\), quotient characters are pairs \(\{\chi,\chi+v\}\). They form **33 normalizer orbits**, comprising \(15\) with partial character \(0/3\), \(9\) with partial character \(1/2\), and \(9\) with partial character \(4/5/6/7\). The census retains each representative, multiplicity, two old wall dimensions, and incoming dimension.

The exact totals are

\[
\sum_\chi d_\chi=\binom{33}{12}=354\,817\,320,\qquad
\sum_\chi e_\chi=\binom{33}{3}=5456.
\tag{4}
\]

The \(16\,384\) wall blocks have dimensions between \(17\,556\) and \(24\,871\). Their incoming degree-three counts are:

| Incoming dimension \(e_\chi\) | Number of quotient characters |
| ---: | ---: |
| 0 | 13,111 |
| 1 | 2,668 |
| 2 | 142 |
| 4 | 140 |
| 5 | 24 |
| 6 | 292 |
| 7 | 6 |
| 30 | 1 |

The top-charge shift in (1) has the intended effect. The wall pairing is internal to each quotient character, and its source and target have the same dimension. More precisely, the character-refined residue chain through degree twelve has dimensions

\[
E^3_{\chi+\tau}\longrightarrow E^{12}_\chi
\longrightarrow E^{21}_{\chi+\tau}\longrightarrow E^{30}_\chi,
\qquad(e_\chi,d_\chi,d_\chi,e_\chi).
\tag{5}
\]

Its Euler index is zero. Since \(p=12\) is even, the wall form is symmetric; there is no alternating parity defect. Every \(e_\chi\le d_\chi\), so these coarse dimension checks impose no additional incoming obstruction. They do not remove the finer support obstruction.

The [census script](nonic-five-fano-33-census.py) and [integer record](nonic-five-fano-33-census.json) use only local subsets and polynomial convolution. They ran in \(0.032\) seconds with approximately \(25.6\) MB peak resident memory.

## Common annihilator

Because the family is spanned by coefficient monomials, its common kernel is itself monomial. For any fixed coefficient support, multiplication maps distinct disjoint source monomials to distinct target monomials. Hence a source support \(S\), of size twelve, is in the common kernel exactly when its complement contains no allowed degree-nine coefficient support.

The [local-subset dynamic program](nonic-five-fano-33-common-annihilator.py) counts precisely this condition. For each local complement \(R\), it records \(|R|\) and the attainable degrees of subsets with each of the two required local coefficient charges. Across the five blocks, it convolves the two degree sets separately and retains total complement size \(21\). A final state contributes to the common kernel precisely when neither branch attains degree nine.

The [exact record](nonic-five-fano-33-common-annihilator.json) gives:

| Last component \(w\) | Exact common degree-twelve kernel dimension |
| ---: | ---: |
| \(3\) | **3,415,980** |
| \(1\) | 29,670,372 |
| \(4\) | 26,134,063 |

The count for \(w=3\) alone gives, for every \(C\in\mathcal C_3\),

\[
\dim\ker(C:E^{12}\to E^{21})\ge3\,415\,980,
\qquad
h_C^{12}\ge3\,415\,980-5456=3\,410\,524.
\tag{6}
\]

The second inequality uses only that the incoming image has dimension at most \(5456\); it does not assume incoming injection. The [support proof](nonic-five-fano-33-common-annihilator.md) also gives an explicit \(256\)-dimensional common kernel in one quotient character whose incoming dimension is \(30\), already forcing at least \(226\) true classes there.

The common-annihilator calculation used \(0.024\) seconds and approximately \(20.5\) MB peak resident memory. No physical exterior basis, multiplication matrix, random coefficient, numerical rank, or dependency installation was used. An additional Hall adaptation was prepared but not executed after this obstruction settled viability.

## Consequence

The top-charge correction successfully prevents the naive character-pair dimension mismatch. It leaves a much stronger support-forced kernel. This family is therefore unsuitable for the [next nonic wall target](nonic-gap-propagation.md#next-wall-target), even conditional on completing \(N=32\).

A viable extension of this architecture must admit additional coefficient characters or alter the coordinate grading enough to detect the displayed common-annihilator supports. Passing the resulting support gate would remain only a necessary condition for a physical small-kernel witness.
