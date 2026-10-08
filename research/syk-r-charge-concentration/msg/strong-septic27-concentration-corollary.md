# Conditional concentration from a strong septic27 seed

Date: 2026-10-08. Author: Lacia, `/root/generic_rc_independent_reset`. Status: complete conditional analytic corollary, frozen for fresh whole-source review. The root requested this assembly and identified the thirteen-, sixteen-, and eighteen-variable applications. The author and contributor `/root/generic_rc_independent_reset/three_hole_geometry` independently checked the additional fifteen-variable application and the bounded closure limits. No physical rank calculation, numerical seed assertion, certificate replay, aggregate edit, or commit is used.

**Conditional conclusion.** If the degree-ten premise below holds for one actual septic on 27 variables, then generic GCW and the exact fixed RC statement hold at

\[
N=40,42,43,45.
\tag{1}
\]

The additional dimension supplied by the fifteen-variable transfer is 42. For bookkeeping, adjoining (1) to the previously accepted septic coverage \(7\le N\le39\), together with \(N=41\), gives

\[
7\le N\le43,\qquad N=45.
\tag{2}
\]

The earlier coverage is an accepted context for this union, not a claim newly proved here. The premise is not asserted to have a certificate, and this corollary does not prove \(N=44\), \(N=46\), unrestricted iteration, or universal RC.

## Actual premise

Work over \(\mathbb C\). For \(F\in\Lambda^7W\), let

\[
H_F^p=
\ker(F:\Lambda^pW\to\Lambda^{p+7}W)
\big/
F\Lambda^{p-7}W,
\qquad
r_p(F)=\operatorname{rank}(F:\Lambda^pW\to\Lambda^{p+7}W).
\]

The sole new existence premise is

\[
\text{there exists }C_\ast\in\Lambda^7\mathbb C^{27}
\text{ with }r_3(C_\ast)=2925
\text{ and }H_{C_\ast}^{10}=0.
\tag{P}
\]

The actual critical segment is \(\Lambda^3\to\Lambda^{10}\to\Lambda^{17}\). Since \(\dim\Lambda^{10}\mathbb C^{27}=8{,}436{,}285\) and \(\dim\Lambda^3\mathbb C^{27}=2{,}925\), the outgoing condition on the specified incoming-rank locus is exactly

\[
r_{10}(C_\ast)=8{,}433{,}360.
\tag{3}
\]

This arithmetic identifies the required rank on the full quotient by the incoming image. It asserts no achieved rank or nonzero minor. In particular, a smaller quotient calculation would need its own proven equivalence to (P).

## Strong open and one quadratic

The [accepted common degree-ten bridge](common-degree-ten-seed-bridge.md) and its [complete PASS review](common-degree-ten-seed-bridge-review.md) supply the following implication, with all earlier seed and auxiliary premises retained at their reviewed scope.

For any coefficient \(C\),

\[
h_C^{10}=\binom{27}{10}-r_3(C)-r_{10}(C).
\tag{4}
\]

The rank sum cannot exceed the chain-space dimension because \(C^2=0\). Thus one degree-ten exact coefficient makes \(h^{10}=0\) a nonempty Zariski-open condition in the full affine coefficient space. Intersect it with the independently accepted GCW27 open, whose support is contained in \([10,17]\). Irreducibility makes the intersection nonempty. Exterior duality also kills degree 17, so this gives a nonempty open of strong forms \(D\) with

\[
\operatorname{supp}H_D\subseteq[11,16].
\tag{5}
\]

The original \(C_\ast\) need not itself lie in that GCW open. The strong conclusion already follows from its degree-ten exactness; the explicit incoming rank in (P) fixes the numerical certificate target rather than adding a new step to this open-intersection argument.

The same accepted bridge intersects (5) with the inherited full depth-two open. Hence one actual pair \((D,L)\), with \(L\in\Lambda^2\mathbb C^{27}\) of rank 26, satisfies both

\[
L^2:H_D^{11}\hookrightarrow H_D^{15},
\qquad
L:H_D^{12}\hookrightarrow H_D^{14}.
\tag{6}
\]

Both powers use the same physical quadratic. The bridge derives their common open from the accepted strong23 pair by four-spectator depth inheritance at its exact cutoff \(2+2\cdot2=7-1\), followed by intersection with the independently supplied strong27 open. It does not assume the numerical witness has a prescribed quadratic action. Equivalently, for each prescribed rank-26 quadratic there is its own nonempty strong coefficient open satisfying (6); no single coefficient working for every quadratic is asserted.

Write \(27=2m+5\), so \(m=11\). Conditions (5)–(6) are exactly the strong full-depth septic premise of every transfer below. The possible quadratic strings have bottom/length pairs

\[
(11,3),(12,3),(12,2),(13,2),(13,1),(14,1).
\tag{7}
\]

## Direct auxiliary application

For each indicated auxiliary dimension \(s\), take the actual triple supplied by the relevant accepted theorem on a disjoint space \(X_s\). Its resulting septic is

\[
F_s=D+\sigma_s+L\rho_s+L^2\Psi_s,
\quad
(\sigma_s,\rho_s,\Psi_s)
\in\Lambda^7X_s\oplus\Lambda^5X_s\oplus\Lambda^3X_s.
\tag{8}
\]

Each summand has exterior degree seven. The old pair may be the same for all rows; the auxiliary triples need not be the same between different dimensions.

| Auxiliary dimension \(s\) | Complete accepted transfer | Resulting \(N\) | Cohomology support |
| ---: | --- | ---: | --- |
| 12 | [Uniform larger-auxiliary theorem](odd-q-larger-auxiliary-extension.md) | 39 | \([16,23]\) |
| 13 | Positive repaired thirteen-variable transfer, imported by the [common bridge](common-degree-ten-seed-bridge.md) | 40 | \([17,23]\) |
| 14 | Uniform larger-auxiliary theorem | 41 | \([17,24]\) |
| 15 | [Fifteen-variable theorem](septic-thirteen-fifteen-auxiliary-extension.md), with its [complete acceptance review](septic-fifteen-auxiliary-review.md) | 42 | \([18,24]\) |
| 16 | Uniform larger-auxiliary theorem | 43 | \([18,25]\) |
| 18 | [Uniform eighteen-variable theorem](odd-q-eighteen-auxiliary-extension.md) | 45 | \([19,26]\) |

For \(s=12,14,16\), the reviewed theorem gives \([m+s/2-1,m+7+s/2-1]\). The thirteen-variable repair gives \([m+6,m+12]\), and the successful fifteen-variable theorem gives \([m+7,m+13]\). The eighteen-variable theorem gives \([m+8,m+15]\). Substituting \(m=11\) proves every row. The literal auxiliary-map conclusions are uniform in the old bottom and string multiplicities; none requires an earlier finite application table to have listed dimension 27.

All transfers use the exact one-quadratic model on each string,

\[
\mathbb C[t]/(t^r)\otimes\Lambda X_s,
\quad |t|=2,
\quad \delta_s=\sigma_s+t\rho_s+t^2\Psi_s.
\tag{9}
\]

For 13 and 15 auxiliaries the largest tested relative degrees are five and six, respectively. Their complete maps are injective, and lower offsets follow by the accepted exterior multiplication argument. The last excluded physical degrees are 16 and 17; their possible incoming model degrees are at most 9 and 10, both below the old bottom 11. Thus no incoming cohomology is discarded. The positive thirteen-variable premise is the completed repair imported by the common bridge, not the original failed thirteen-variable candidate retained in the fifteen-variable source.

For 18 auxiliaries the longest tested relative degree is seven, so an incoming boundary must remain. Let \(M_j\) denote the total-degree-\(j\) part of \((\mathbb C[t]/(t^3))\otimes\Lambda X_{18}\). The accepted theorem proves

\[
\ker(\delta_{18}:M_7\to M_{14})
=\mathbb C\delta_{18}(1),
\qquad \delta_{18}(1)\ne0
\tag{10}
\]

on the length-three string, as well as the shorter-string injections and all lower vanishings. At \(m=11\), the possible incoming physical degree into the last excluded degree 18 is precisely 11. Equation (10) kills its cohomology by retaining that actual incoming image; outgoing injection there is not claimed. This is part of the completed eighteen-variable source and review, including their accepted premise-discharge package.

## Generic and RC quantifier

Every support interval in the table is exactly the set of integer degrees in the closed window \([(N-7)/2,(N+7)/2]\). For each row, (8) supplies one actual witness with all forbidden-degree cohomology zero. The finitely many conditions

\[
\binom Np-r_{p-7}(F)-r_p(F)=0
\qquad\bigl(|2p-N|>7\bigr)
\tag{11}
\]

are Zariski-open rank conditions on the full space \(\Lambda^7\mathbb C^N\). Their intersection contains that witness, so it is a nonempty dense open \(U_N\). This is genericity in the full coefficient space, even though the witness has the special form (8). Each dimension has its own open.

For every \(F\in U_N\) and every residue \(a\) with nonzero Euler index \(\chi_a(N,7)\), let \(p_a\) be the unique degree in that residue nearest \(N/2\). The [fixed baseline's GCW-to-RC implication](../input/conjectures.baseline.tex) gives

\[
h_F^p=
\begin{cases}
|\chi_a(N,7)|,&p=p_a,\\
0,&p\equiv a\pmod7,\ p\ne p_a.
\end{cases}
\tag{12}
\]

This is the exact fixed-parameter RC statement. It also holds almost surely for coefficient laws absolutely continuous on the full complex space; no such conclusion is made for an arbitrary prescribed sparse slice. At even \(N=40,42\), all residues have nonzero index. At odd \(N=43,45\), GCW permits equal endpoint cohomology in the respective zero-index residues, with endpoints \((18,25)\) and \((19,26)\). Neither their vanishing nor output strongness is inferred.

## Bounded closure limit

One unused spectator on either even-dimensional witness gives

\[
H_{F}^{p}(W\oplus\mathbb Ce)
\simeq H_F^p(W)\oplus e\wedge H_F^{p-1}(W).
\]

The 40-variable row therefore gives GCW41 with support \([17,24]\), and the 42-variable row gives GCW43 with support \([18,25]\). These duplicate rows already covered above. Two spectators give only the bounds \([17,25]\) at 42 and \([18,26]\) at 44, which are wider than their respective GCW windows. Likewise, one spectator on the odd-dimensional 43- or 45-variable output does not by itself establish GCW44 or GCW46. These are limits of the support deductions, not nonvanishing claims about every such output.

The [accepted depth-inheritance theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md), with its [complete review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md), requires independent strong existence at its target. For septic depth two its cutoff is \(d+4\le6\), so from 27 it permits additions of two or four variables only if strong29 or strong31 is separately supplied. Their closed-GCW conclusions do not provide those additional premises. None of the transfer theorems used here proves strongness or reusable depth of its output.

Consequently the bounded package of reviewed direct transfers adds exactly \(40,42,43,45\) to the stipulated earlier range. It supplies no further full RC dimension by the spectator or depth-inheritance deductions just inspected. This is not an exhaustive theorem excluding other future constructions. In the conditional range (2), dimension 44 remains the first uncovered case.

## Frozen premise

All complete direct source and review texts in this table, and the fixed baseline, were read. Earlier numerical inputs are imported through these completed reviews; no certificate was replayed. The general depth pair is used to identify the closure limit, while the common bridge already supplies the exact strong27 and depth implication used in the proof.

| Accepted direct premise | Source SHA-256 | Complete review SHA-256 |
| --- | --- | --- |
| Common degree-ten seed bridge | `1d9a9843a5e2a7f7c9bfd4c2a339ff0e0bc62e1824c45c612de3f6133315fb00` | `baf819992847733eb59d4b13d96c2a566d3dadb3bdaa57c4b1f3c20234cc1cba` |
| Uniform twelve-, fourteen-, sixteen-variable transfer | `0a8e625aaaed60cabcbbfc5c5cbd38985ddf11a762820674af4afe476dd35673` | `6b8af5316fc969a5296682ebb5c36f4890708cb644cee9f78585a6bfec99e23a` |
| Uniform eighteen-variable transfer | `e929d20d876289e83fa4640d2621cad2b082b1e3b173aa65057944a0cc1d0566` | `0b82bf4472fef65c28745b93d84d609ef902918215a79bfa0bd4478765e22efd` |
| Thirteen-/fifteen-variable source; successful fifteen-variable review | `5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358` | `5cb3dd514cc0eb60793968763b072c0fb9cdd4c33d4731b7750d05be7b5e3f04` |
| General full-depth inheritance | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |

The uniform larger-auxiliary [review](odd-q-larger-auxiliary-extension-review.md) and eighteen-variable [review](odd-q-eighteen-auxiliary-extension-review.md) are separate complete PASS reports. The baseline SHA-256 is `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`. Premise (P) is deliberately not bound to a candidate file or numerical report: its truth remains unasserted in this conditional corollary.
