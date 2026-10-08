# Strong septic degree-ten feasibility

Date: 2026-10-08. Status: bounded character and static-capacity check, not a coefficient selection, execution proposal, or witness proof. The unit entry, input guide, and fixed conjecture were read. The Markdown style skill is applied. Only small integer character dynamic programs and static reads of the [quintic proof](strong-quintic25-sl2-degree-ten.md), [generator](strong-quintic25-sl2-degree-ten.cpp), [projector](strong-quintic25-sl2-degree-ten-projector.hpp), [backend](strong-quintic25-sl2-degree-ten-backend.hpp), and [counting plan](strong-quintic25-sl2-degree-ten-plan.md) were used. No physical exterior basis, candidate parameter, rank, or old certificate was evaluated.

The adapted full-bank algorithm has a count-derived live payload bound of **15.99 GiB**, below the reported 24 GiB installed RAM, before allocator/runtime/OS overhead. Its degree-ten Gram contraction is about **12.09 times** the quintic count. The inherited retention scheme needs one uint32 highest-vector archive plus its Gram and mask sets, totaling **53.45 GiB**, which fits the reported 99 GiB free disk. A second complete bank copy, if separately requested, would exceed that capacity. The invariant-character and symmetry checks reveal no forced rank obstruction, but supply no nonsingular coefficient.

## Conditional target

Let $V=\operatorname{Sym}^{26}(\mathbb Q^2)$, with $e_i=x^{26-i}y^i$, $Ee_i=ie_{i-1}$, $Fe_i=(26-i)e_{i+1}$. Seek an invariant $C\in\Lambda^7V$. Its invariant coefficient space has dimension 35, inside a weight-zero space of dimension 19,138.

For the **same actual $C$**, the incoming condition needed here is injectivity of

$$
T_C=C\wedge-:\Lambda^3V\longrightarrow\Lambda^{10}V.
$$

Only conditional on that condition, put

$$
b_j=m_{3,j},\qquad n_j=m_{10,j}-b_j,
\qquad w_j=\dim(\Lambda^{10}V)_j.
$$

The desired symmetric Gram order at spin $j$ is $n_j$. Simultaneous nonzero determinants, with rational invariant $C$ and valid rational highest-weight lifts, would prove

$$
\operatorname{rank}(C\wedge-:\Lambda^{10}V\to\Lambda^{17}V)
=8,433,360=\binom{27}{10}-\binom{27}{3},
\qquad H_C^{10}=0.
$$

No such coefficient or incoming certificate is supplied. Intersecting a resulting full-space degree-ten vanishing open with accepted full-space GCW27 would give strong support $[11,16]$ existentially; this does not require the original invariant coefficient itself to satisfy every earlier vanishing.

## Exact character

Define

$$
d_{k,s}=[z^kx^s]\prod_{i=0}^{26}(1+zx^i),\qquad
w_{k,j}=d_{k,13k-j},\qquad
m_{k,j}=w_{k,j}-w_{k,j+1}.
$$

These integers were computed by successively adjoining each factor, updating descending $k,s$; no subsets were enumerated. In particular $w_{7,0}=19138$, $w_{7,1}=19103$, and $m_{7,0}=35$.

The following two vectors specify the entire required character data. Entries are indexed from $j=0$; $b_j=0$ after the displayed index 36. Recover $m_{10,j}=n_j+b_j$ and $w_j=\sum_{t\ge j}m_{10,t}$.

```text
b[0..36] =
1,0,1,1,2,1,3,2,3,3,4,3,5,4,4,4,4,3,4,3,3,3,3,2,3,2,2,2,2,1,2,1,1,1,1,0,1

n[0..85] =
159,615,927,1372,1670,2096,2368,2763,3005,3361,
3564,3876,4034,4298,4408,4619,4682,4839,4851,4956,
4923,4976,4899,4906,4789,4757,4606,4536,4361,4262,
4065,3945,3735,3598,3382,3236,3018,2870,2656,2507,
2305,2161,1969,1836,1659,1537,1378,1267,1126,1030,
906,823,718,648,558,502,427,381,321,284,
236,209,170,149,120,105,82,72,55,48,
36,31,22,20,13,12,8,7,4,4,
2,2,1,1,0,1
```

The checks and totals are

$$
\sum_jb_j=85,\quad \sum_j(2j+1)b_j=2925,\quad
\sum_jn_j=165736,\quad \sum_j(2j+1)n_j=8433360.
$$

There are 85 active spins $0,\ldots,83,85$; spin 84 still has a one-dimensional raw weight space used by the projector. The maximum $n_j$ is 4,976 at $j=21$. Also $w_0=165821$, $\sum_{j\ge0}w_j=4301053$, and $\binom{27}{10}=8436285$. The largest bank has $w_{15}n_{15}=127268\cdot4619=587850892$ entries.

## Symmetry check

All irreducibles are $\operatorname{Sym}^{2j}$, whose invariant bilinear forms are symmetric. The physical top pairing

$$
A_C(x,y)=[Cxy]_{\mathrm{top}},\qquad x,y\in\Lambda^{10}V,
$$

is symmetric, and its radical contains the actual incoming image by $C^2=0$. Thus its multiplicity-space forms are symmetric, including the odd-dimensional order-159 spin-zero target. No alternating multiplicity-form parity obstruction follows.

For $We_i=(-1)^ie_{26-i}$, one has $W^2=1$, $\det W=1$, and $WC=C$. Hence $[CxWy]_{\mathrm{top}}$ is symmetric on each highest-weight space. On a weight-$j$ ten-tuple, $\sum J=130-j$ and $We_J=(-1)^{j+1}e_{\rho(J)}$. If $I\cap\rho(J)=\varnothing$ and $S$ is its seven-element complement, the sorting exponent is $\operatorname{inv}(S,I)+85-j$. The two extra signs cancel, giving the same literal formula as the quintic code:

$$
M_j(I,J)=(-1)^{\operatorname{inv}(S,I)}C_S.
$$

An invariant seven-form has $\sum S=91$ and $C_{\rho(S)}=C_S$. Pure index reversal sends $C$ to $-C$, so it is not an orientation-reversing involution fixing $C$. The characteristic-two full pairing is alternating, but the proposed quotient dimension $8,433,360$ is even; the earlier odd-quotient endpoint obstruction does not apply. These are checks of the stated representation and involutions, not a classification of every possible algebraic obstruction within the 35-dimensional invariant family.

## Operation count

A row of $M_j$ corresponds to seven-subsets of a 17-element complement with fixed sum 91. Each six-subset extends to at most one such seven-subset, so its support is at most

$$
R=\binom{17}{6}/7=1768,\qquad
\operatorname{nnz}M_j\le\min(Rw_j,w_j^2).
$$

Let $e_j$ count the actual nonzero entries of $E:(\Lambda^{10}V)_j\to(\Lambda^{10}V)_{j+1}$. A second small character DP gives these counts without building the operator:

$$
e_j=\sum_{i=1}^{26}[z^9x^{130-j-i}]
\prod_{a\notin\{i-1,i\}}(1+zx^a),\qquad e_{85}=0.
$$

There are $2\sum_je_j=53,117,350$ entries in the raising/lowering caches. With the original projector recursion and final $EH=0$ check, the exact sparse-update count is $\sum_jn_j(2\sum_{t\ge j}e_t+e_j)$; its scalar-combination count is $\sum_jn_j\sum_{t\ge j}w_t$.

| Work | Count or bound |
| --- | ---: |
| Projector and complete $EH$ sparse updates | 2,575,388,972,848 |
| Projector scalar-combination entries | 213,989,699,751 |
| Kernel coefficient/support intersection checks, support bound 19,138 | 82,313,533,176 |
| Sparse action $M_jH_j$, upper bound | 8,797,220,496,064 MACs |
| Full Gram $\sum_jw_jn_j^2$ | 55,359,631,080,295 MACs |
| Actual scalar FMAs including the existing $4\times8$ tile padding | 55,430,218,337,504 |
| Triangle-only Gram, different implementation | 27,686,836,324,059 MACs |
| Forward determinant trailing-entry updates, upper bound | 829,038,502,609 |

For the sparse-action bound, the total potential entries over all signed weights is $19138\binom{20}{10}=3535860328$. Complementation gives $A_j=A_{-j}$. Since $n_j\le4976$ and $n_0=159\le4976/2$, $\sum_{j\ge0}n_jA_j\le(4976/2)3535860328$. This avoids using the substantially weaker sum of per-row bounds. Actual modular support can be smaller.

The determinant bound is $\sum_jn_j(n_j-1)(2n_j-1)/6$; the code skips updates when a factor is zero. Pivot search, inversion, swaps, projector validation loops, hashing, sorting, and symmetry verification are additional work. Gram work is 12.0879 times the quintic count and determinant trailing work 11.1772 times its bound. These ratios are not runtime forecasts.

## Memory and archive

The following bound the named dominant owned arrays for sequential spins, not measured RSS or every small allocation. The original uint32 mask index grows to $4\cdot2^{27}=536870912$ bytes. Keeping the existing 52-byte `SmallRow` layout, all raw masks and raising/lowering row arrays, weight arrays, and vector metadata totals 992,768,772 bytes. The largest CSR reserve is 2,346,035,512 bytes, at spin zero.

In the literal adapted `run_block`, uint32 $H,F$, binary64 $H,F$, and binary64/uint32 Gram arrays overlap. For one spin their large-array term is

$$
24w_jn_j+12n_j^2+\operatorname{CSR}_j,
\qquad
\operatorname{CSR}_j=4(w_j+1)+8\min(1768w_j,w_j^2).
$$

Adding the global basis/cache, 2,097,152-byte Gram packing workspace, and four 256-byte tail tiles gives a maximum **17,167,229,200 bytes = 15.9882 GiB**, at spin 13 ($w=135982,n=4298$). The batch-16 projector has a separate maximum workspace of 296,494,888 bytes and runs before the large Gram buffers coexist; it does not raise this peak. The small coefficient-support and bookkeeping allocations, allocator capacity beyond requested sizes, runtime stacks, library and OS memory are excluded.

Static inspection shows that `Fu` is not subsequently consumed and `Hu` is no longer needed after the archived bank has been converted to `Hd`. An implementation that explicitly avoids/frees these two uint32 banks, with all checks retained, would lower the corresponding payload bound to **12,491,624,112 bytes = 11.6337 GiB**. That would be a code change requiring its own checked memory/arithmetic contract; no change was made here.

| Retained data | Bytes | GiB |
| --- | ---: | ---: |
| One complete uint32 $H$ bank set, $4\sum_jw_jn_j$ | 56,166,271,292 | 52.3089 |
| One upper Gram triangle set | 1,211,584,932 | 1.1284 |
| One active-spin mask set | 17,204,208 | 0.0160 |
| One $H$, one Gram, one mask set | 57,395,060,432 | 53.4533 |
| Two $H$, one Gram, one mask set | 113,561,331,724 | 105.7622 |

The existing generator archives $H$ and the Gram triangle, not $F$. Thus **56,166,271,292 bytes is one retained uint32 bank set**, even though two uint32 banks coexist within a working spin. An independent reconstruction can read the same immutable $H$ archive; copying all $H$ bytes is not intrinsic to that certificate method. With one authoritative bank archive, the stated 99 GiB disk capacity is sufficient for these payloads and a second Gram set. Two full uint32 bank archives do not fit. A different uint16 archive encoding would halve bank storage at prime 65521, but is not the inherited format.

For comparison, a dense weight-zero matrix alone needs 109,986,416,164 bytes as uint32, and its quotient minor needs 109,873,686,784 bytes. That dense alternative exceeds the stated RAM and available disk; sparse fill has not been bounded. Preparing the 35-dimensional invariant coefficient chart and proving the same-coefficient degree-three injection are additional tasks outside the operation table. A dense $19103\times19138$ uint32 raising chart alone occupies 1,462,372,856 bytes.

## Arithmetic boundary

The rational extremal projector now ends at spin 85, and every denominator factor is at most 170. At prime 65521 these factors are units. The small-row sum bound becomes $10\cdot26\cdot65520=17035200<2^{25}$, still safely uint32; the old comment claiming a bound below $2^{24}$ must change. The maximum nonnegative Gram dot is

$$
165821\cdot65520^2=711848062598400<2^{50}<2^{53},
$$

and the sparse row bound is $1768\cdot65520^2=7589794867200$. Therefore the inherited ordinary binary64 FMA exact-integer argument still works after updating its frozen limits and assertions. All mask and within-block CSR indices still fit uint32; aggregate counts need uint64.

An explicit rational coefficient can avoid the large raising-chart solve. First fix one integer weight-zero vector $v$ by a specified byte recipe, then define

$$
C_{\mathbb Q}=P^{(7)}_0v,
\qquad
P^{(7)}_0=\sum_{k=0}^{70}\frac{(-1)^kF^kE^k}{k!(k+1)!}.
$$

This is a rational invariant by the same extremal-projector identity. For this spin-zero projector its denominator factors are at most 71, hence units at 65521; 140 is a valid coarser bound for all degree-seven spin projectors. Checking $EC=FC=0$ and $C\ne0$ modulo the fixed prime would check the generated coefficient without solving a $19103\times19138$ kernel chart. No integer vector, byte seed, or coefficient was selected or generated here.

The same-coefficient incoming injection has only 85 highest-weight candidates in total, with multiplicity at most five (attained at spin 12). Their actual images under this $C$ can be certified separately; these small source multiplicities do not themselves prove injection. A degree-ten Gram certificate remains conditional until that incoming image is established for the same coefficient.

The old executable is hardcoded for 25 variables, five-form input, 76 weight levels, its accepted coefficient, and smaller memory/arithmetic limits. These counts do not make it directly executable for the septic problem. A rational invariant coefficient, its denominator binding, the same-coefficient incoming certificate, updated implementation, and every required nonsingular Gram remain missing. The bounded feasibility check ends without selecting or testing any of them.
