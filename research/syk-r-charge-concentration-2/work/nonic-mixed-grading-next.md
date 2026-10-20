# Remaining mixed orbit plan

Status: ten orbits and \(769\) characters currently have generic \(H^{11}=0\). The newest two-kernel certificate closes \(01,b=2\), in addition to the previously completed nine orbits. This note retains the fourteen-orbit plan made after the first pilot, with six planned rows now marked complete. Eight orbits remain. The next literal character \(1346\), proposed for \(1O,b=2\), is still uncomputed; this note launches no rank computation.

## Global ledger

The objective is the weighted bound

$$
\sum_{\mathcal O}|\mathcal O|\,h_{\mathcal O}^{11}\le454,
\qquad
\dim\ker L_C^{11}\le465+454=919
$$

on a common generic open. Optimal rank in each orbit is unnecessary. Each finite orbit certificate gives a nonempty open in the selected coefficient family; their intersection is nonempty. The witnesses and their perturbation charges can differ before their whole-family transports.

The [machine-readable ledger](nonic-mixed-grading-ledger.json) records an actual generic upper bound only when an existing certificate supports it. Missing bounds are `null`; an uncomputed old block is not assumed to attain its incoming or parity minimum. The [star record](nonic-mixed-grading-star.json) gives the supporting old and new evidence.

The completed old-\(020\), character-\(91\), old-\(111\), and \(0O,b=2\) stages retain their earlier conclusions. The actual character-\(344\) and character-\(1345\) kernels now close \(01,b=2\): the [first-order pairing](nonic-mixed-two-kernel-344-residual.json) has rank \(1128\), leaving dimension \(696\), and the [second-order residual form](nonic-mixed-two-kernel-344-coupling.json) has rank \(696\). The full physical rank lower bound is \(40784+36736+2256+696=80472\). Only the old fallback \(h^{11}\le1128\) for \(1O,b=2\) remains nonzero among the bounded sectors, contributing \(121824\). Together with the ten zero orbits, these cover \(877\) characters with partial upper sum \(121824\). Seven orbit bounds are still missing, so this is not a global upper bound.

Ordinary parity forces only fourteen total cohomology dimensions, leaving \(440\) dimensions of weighted allowance above that floor. Every increase above an orbit's parity minimum is even. Thus two extra cohomology dimensions cost \(2|\mathcal O|\), not two globally. Examples of valid stopping budgets, conditional on the other orbits attaining their stated bounds, are:

* Before \(OO,b=1\) was closed, leaving \(h=2\) there would have cost \(432\), giving total at most \(14+432=446\). That allowance is now unnecessary because its certified bound is zero.
* The original plan allowed \(h=2\) on each of \(0O,b=2\) and \(1O,b=2\), costing \(432\). The first is now closed, so its reserved \(216\) is unnecessary.
* Leaving \(h=77\) on \(01,b=0\) costs \(152\) above its parity floor. The original plan reserved the remaining \(288\) for \(h=2\) on each of \(0O,b=1\) and \(1O,b=1\); the latter is now closed, so its reserved \(144\) is unnecessary.

These are budget examples, not established ranks. After every production result, insert the actual remaining upper bound into the ledger before deciding whether another order or another orbit needs work.

## Literal pair

All character integers below refer to the unchanged original coordinate basis and the same stored physical \(C_0\). The perturbation has old charge \(\eta=\chi_A+\chi_D\). Each \(\eta\) has nonzero components in both full Fano regions and spectator component one, so one common coordinate permutation transports the entire construction into the selected \(1033\) family.

The last column is the orbit's incoming-plus-parity minimum, included for orientation. It is not a mandatory per-orbit target.

| Priority | Mixed orbit | Weight | Literal \(\chi_A\) | Literal \(\chi_D\) | \(\eta\) | Incoming | Minimum raw |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complete | \(00,b=2\) | 9 | 320, old \(020\) | 1353, old \(221\) | 1033 | 4 | 4 |
| Complete | \(OO,b=1\) | 216 | 91, old \(210\) | 1097, old \(211\) | 1042 | 0 | 0 |
| Complete | \(11,b=1\) | 6 | 91, old \(210\) | 1088, old \(011\) | 1051 | 4 | 4 |
| Complete | \(1O,b=1\) | 72 | 91, old \(210\) | 1089, old \(111\) | 1050 | 0 | 0 |
| Complete | \(0O,b=2\) | 108 | 344, old \(120\) | 1353, old \(221\) | 1041 | 0 | 0 |
| 4 | \(1O,b=2\) | 108 | 329, old \(220\) | 1346, old \(121\) | 1035 | 0 | 0 |
| 5 | \(0O,b=1\) | 72 | 88, old \(110\) | 1097, old \(211\) | 1041 | 2 | 2 |
| Complete | \(01,b=2\) | 18 | 344, old \(120\) | 1345, old \(121\) | 1049 | 0 | 0 |
| 6 | \(01,b=1\) | 12 | 88, old \(110\) | 1089, old \(111\) | 1049 | 2 | 2 |
| 7 | \(OO,b=0\) | 36 | 27, old \(200\) | 1033, old \(201\) | 1042 | 1 | 1 |
| 7 | \(11,b=0\) | 1 | 27, old \(200\) | 1024, old \(001\) | 1051 | 7 | 7 |
| 7 | \(1O,b=0\) | 12 | 27, old \(200\) | 1025, old \(101\) | 1050 | 3 | 3 |
| 8 | \(0O,b=0\) | 12 | 24, old \(100\) | 1033, old \(201\) | 1041 | 6 | 7 |
| 8 | \(01,b=0\) | 2 | 24, old \(100\) | 1025, old \(101\) | 1049 | 8 | 9 |

The [exact partner record](nonic-mixed-grading-next.json) includes source dimensions, component characters, all thirty-one coordinate images of the common transport, its top-orientation sign, and the resulting canonical \(1033\) pair. The [executable](nonic-mixed-grading-next.py) performs only character and dimension arithmetic.

The raw nullities of the saved canonical spectator-one partners are \(6,4,0,714,312,1128,0,0,0\) for \(001,011,021,101,111,121,201,211,221\), respectively. These are facts about their literal stored coefficients. In particular, the new character \(1346\) in the \(1O,b=2\) row is not the saved old \(121\) representative \(1345\); its actual kernel must be constructed. The generic old \(121\) upper bound can be transported, but its literal basis or factor cannot be silently substituted.

## Shared old block

The shared old block selected after \(00,b=2\) is now complete:

$$
\chi_A=91=(3,3,1,0,0),
\qquad \dim A=43586,\quad \dim E^2_{\chi_A}=0.
$$

The [new physical factorization](nonic-mixed-chi91-schur.json) at this literal character has full rank \(43586\), with residual rank \(11430\), and supports \(294\) characters across \(OO,b=1\), \(1O,b=1\), and \(11,b=1\). Its star is zero-based coordinate \(21\), of old charge \(256\), with sizes

$$
B:\ 16078\times27508,\qquad
\dim S=11430,\qquad
4\dim B=1769094496\text{ bytes}.
$$

The coordinate stays fixed when the full-region character labels are changed, so these are the exact star counts at literal character \(91\). The preparation uses the original charge list, degree \(11\), character \(91\), and the split at bit \(1\ll21\), with the saved \(C_0\) coefficient binary unchanged. The canonical old `210` character \(73\) was not substituted or rerun.

Its raw nullity zero closes \(OO,b=1\) with the full old \(211\) partner, and closes \(11,b=1\) with old \(011\), whose raw nullity four equals the new incoming dimension. The completed \(1O,b=1\) coupling uses a second-order form on the literal old \(111\) kernel, of dimension \(312\), against this invertible \(210\) block. The general old star/Schur inverse gives rank \(312/312\), so all \(294\) characters served by this shared block are now closed. Its actual charge-\(1050\) perturbation and the entire witness are transported back to the selected family with the common permutation recorded below.

The subsequent reuse groups are:

* Literal \(120\) at \(344\) has rank \(40784\) and kernel dimension \(1824\). Its \(0O,b=2\) coupling is complete, and its \(01,b=2\) two-kernel stage is now complete with first-order rank \(1128\) and residual second-order rank \(696\). Both served orbits are closed.
* The next proposed \(1O,b=2\) stage reuses the actual full old \(220\) block at \(329\) and still requires the uncomputed literal old \(121\) partner at \(1346\). The completed character-\(1345\) kernel is not interchangeable with it. This stage requires a general old star/Schur inverse, rather than the simpler spectator cross inverse.
* Construct literal \(110\) at \(88\) once. It serves \(0O,b=1\) with the already retained \(211\) solve factor and \(01,b=1\) with old \(111\).
* Construct literal \(200\) at \(27\) once when the remaining global allowance requires it. It serves \(49\) characters. If its raw nullity equals incoming dimension one, \(OO,b=0\) and \(11,b=0\) close without perturbation; \(1O,b=0\) still needs coupling through its regular part.
* Construct literal \(100\) at \(24\) last among these groups. It serves only fourteen characters, and \(01,b=0\) may be allowed to retain a substantial certified defect.

The old-type preferred float32 B sizes for \(100,110,120,200,210\) are \(1509627744,1605606912,1697762560,1681082000,1769094496\) bytes. These old stars fit the existing per-array cap. Literal \(210\) is certified full rank, and literal \(120\) has actual kernel dimension \(1824\). Full row rank and a small kernel remain unproved for the other three proposed literal blocks until their production results exist. Each memory decision must use the observed kernel size.

## One common transport

Define linear permutations of the seven full-region labels by

$$
\begin{aligned}
T&:\ (1,2,3,4,5,6,7)\mapsto(3,1,2,4,7,5,6),\\
U=T^{-1}&:\ (1,2,3,4,5,6,7)\mapsto(2,3,1,4,6,7,5).
\end{aligned}
$$

Both are even coordinate permutations. The remaining seventeen coordinates are fixed unless the two entire full regions are exchanged.

* For \(\eta=1041=(1,2,0,0,1)\), apply \(I\) to the first full region and \(T\) to the second. The literal pairs \(24\leftrightarrow1033\), \(88\leftrightarrow1097\), \(344\leftrightarrow1353\) become canonical \(0O\) pairs \(16\leftrightarrow1049\), \(80\leftrightarrow1113\), \(336\leftrightarrow1369\).
* For \(\eta=1042=(2,2,0,0,1)\), apply \((T,T)\). This realizes \(OO\) from the new \(200/210\) blocks.
* For \(\eta=1050=(2,3,0,0,1)\), apply \((T,U)\), then exchange the full regions. This realizes \(1O\).
* For \(\eta=1051=(3,3,0,0,1)\), apply \((U,U)\). This realizes \(11\).
* For \(\eta=1049=(1,3,0,0,1)\), apply \((I,U)\). This realizes \(01\) using the same literal \(100/110/120\) blocks as the \(0O\) rows.
* For \(\eta=1035=(3,1,0,0,1)\), apply \((U,I)\), then exchange the full regions. This realizes \(1O,b=2\) while retaining literal old \(220\) character \(329\).

Every listed map sends its perturbation charge to \(1033\). It must be applied to the **whole** \(C_0+\gamma\), both physical bases, and all exterior monomial signs. The full-region exchange has top-orientation sign \(-1\); this is harmless for rank but must be accounted for in any literal matrix identity. Separate transports chosen independently for the two old blocks are invalid.

## First-order limitation

Write \(r_{1b0}\) for an actual old spectator-zero raw kernel dimension. For the zero-character full Fano region, let

$$
A(t)=1+7t^3+7t^4+t^7,
\qquad
R_b(t)=M(t)P_1(t)^bP_0(t)^{2-b}(1+t+t^2+t^3),
$$

using the earlier full and projected character polynomials. The local isotropic subspace \(A^3\oplus A^7\) gives

$$
r_{1b0}\ge7[t^8]R_b+[t^4]R_b-[t^{11}]R_b-7[t^7]R_b.
$$

The resulting new counts are:

| \(b\) | Old \(1b0\) raw lower bound | Its incoming dimension | Saved old \(1b1\) raw nullity | Its incoming dimension | Best possible generic \(H\) remaining after first order alone |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 795 | 6 | 714 | 2 | At least 77 |
| 1 | 1396 | 2 | 312 | 0 | At least 1082 |
| 2 | 1824 | 0 | 1128 | 0 | At least 696 |

The literal character-\(344\) block attains the listed \(b=2\) raw lower bound \(1824\). Its now-completed first-order pairing with the old \(121\) kernel has rank \(1128\) and leaves exactly the listed \(696\) dimensions. The full-rank second-order residual form removes those \(696\) dimensions, so the table describes the first-order limitation rather than a remaining defect.

Indeed, on the incoming-injection open, let \(h_A,h_D\) be the two old cohomology dimensions. The first induced pairing has rank at most \(\min(h_A,h_D)\), leaving at least \(|h_A-h_D|\). The \(101\) number \(712=714-2\) is a generic upper bound supplied by the stored specialization, not a proved exact generic cohomology dimension. Literal use of the first row requires checking the actual incoming ranks at the chosen \(C_0\). The \(b=1,2\) first-order residual lower bounds contribute at least \(12984\) and \(12528\) after orbit weighting. Thus higher-order reduction is essential for those two \(01\) orbits with these old-kernel inputs.

First-order cohomology coupling can occur in \(01,b=0,1,2\), and conditionally in \(1O,b=0\) if the proposed \(200\) block has excess cohomology. The new \(210\) block is full, and \(1O,b=1\) has now been closed by its second-order step. The \(0O\) route has an invertible spectator-one partner, so its first-order kernel pairing is zero and the second-order form is the first useful one. The same holds for \(OO\) with its invertible partner. The \(11,b=0,1\) opposite kernels are incoming-only on the relevant open.

After the actual first-order rank is known, use the compatible regular-part solves and higher-order kernel certificate developed in the structural route. A first-order rank shortfall is not a failed mixed family. Conversely, a higher-order remainder should be charged to the global ledger before deciding whether further elimination is needed. In particular, a certified \(h=77\) on the two-character \(01,b=0\) orbit can be retained when the other bounds leave the required allowance.
