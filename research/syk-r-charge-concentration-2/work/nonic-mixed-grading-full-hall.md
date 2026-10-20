# Mixed-grading full degree gate

Status: complete exact support calculation for the selected relation
\[
v=(1,1,0,0,1).
\]
All eighteen character orbits, covering all \(1{,}024\) quotient characters, have zero Hall deficit when cells retain the old character sector and the exterior degree in every one of the five original regions. The calculation took \(0.2594\) seconds and used \(62{,}947{,}328\) bytes of peak resident memory, within the requested sixty-second and one-GiB limits.

No physical wall matrix or wall rank was computed. The combined incoming/parity lower bound remains raw kernel \(479\), or degree-eleven cohomology \(14\). This support gate does not exclude the selected family.

## Family and cell

Let
\[
H=\mathbb F_2^3\oplus\mathbb F_2^3
\oplus\mathbb F_2^2\oplus\mathbb F_2^2\oplus\mathbb F_2.
\]
The new character group is \(H/\langle v\rangle\). Thus each new character has two old representatives \(x,x+v\), and every invariant nine-form belongs to
\[
(\Lambda^9V)_0\oplus(\Lambda^9V)_v.
\]

For one quotient character, each degree-eleven cell records:

* Its old sector \(x\) or \(x+v\).
* Its five local exterior degrees \(d_1,\ldots,d_5\), whose sum is eleven.

The cell dimension is the product of the five local character multiplicities. The coordinate charges are exactly
\[
\begin{aligned}
&(1,2,3,4,5,6,7),\qquad (1,2,3,4,5,6,7),\\
&(1,2,3,0,1,2,3),\qquad (1,2,3,0,1,2,3),\\
&(1,1,0).
\end{aligned}
\]
The first two lists use \(\mathbb F_2^3\) labels, the next two use \(\mathbb F_2^2\), and the last uses \(\mathbb F_2\).

## Exact cell adjacency

The total coordinate character in each original region is zero. Exterior duality therefore identifies the wall target with another copy of the degree-eleven source in the same quotient character. Its bilinear matrix is
\[
B_C(u,w)=\operatorname{top}(Cuw).
\]

Two degree cells have a possible nonzero pairing exactly when, in each of the five regions, there exist disjoint physical exterior subsets with the prescribed old characters and degrees. The constructor enumerates these local subset pairs explicitly. Their complements then have total degree nine and old character zero when the two source sectors agree, or \(v\) when they differ. Every resulting complement is an allowed coefficient monomial.

The bipartite graph has one source and one target vertex per degree cell, with capacity equal to the cell dimension. A permitted cell pairing receives capacity larger than the entire character-space dimension. Integer maximum flow yields the strongest Hall deficit visible to this partition.

This adjacency is exact for the degree cells. A permitted cell block can still be sparse internally, and its entries can reuse coefficient variables. Consequently a full supported flow is not a rank certificate.

## Result

The representative labels below are the five old character components, written consecutively. Every row has maximum supported matching equal to its source dimension and Hall deficit zero.

| Representative | Quotient character count | Source dimension | Cells per side | Permitted cell pairings |
| --- | ---: | ---: | ---: | ---: |
| \(00000\) | \(1\) | \(76{,}968\) | \(477\) | \(18{,}913\) |
| \(00001\) | \(1\) | \(79{,}641\) | \(620\) | \(24{,}482\) |
| \(00010\) | \(6\) | \(78{,}330\) | \(357\) | \(13{,}819\) |
| \(00011\) | \(6\) | \(78{,}306\) | \(464\) | \(17{,}758\) |
| \(00110\) | \(9\) | \(80{,}824\) | \(263\) | \(10{,}179\) |
| \(00111\) | \(9\) | \(79{,}676\) | \(340\) | \(13{,}194\) |
| \(01000\) | \(2\) | \(75{,}969\) | \(506\) | \(20{,}728\) |
| \(01010\) | \(12\) | \(78{,}012\) | \(381\) | \(15{,}308\) |
| \(01110\) | \(18\) | \(80{,}472\) | \(284\) | \(11{,}162\) |
| \(02000\) | \(12\) | \(78{,}171\) | \(592\) | \(26{,}467\) |
| \(02001\) | \(12\) | \(78{,}159\) | \(678\) | \(29{,}920\) |
| \(02010\) | \(72\) | \(80{,}648\) | \(443\) | \(19{,}585\) |
| \(02011\) | \(72\) | \(80{,}074\) | \(506\) | \(22{,}208\) |
| \(02110\) | \(108\) | \(82{,}992\) | \(326\) | \(14{,}579\) |
| \(02111\) | \(108\) | \(82{,}428\) | \(369\) | \(16{,}444\) |
| \(22000\) | \(36\) | \(80{,}361\) | \(764\) | \(38{,}381\) |
| \(22010\) | \(216\) | \(82{,}710\) | \(568\) | \(28{,}781\) |
| \(22110\) | \(324\) | \(84{,}948\) | \(411\) | \(21{,}821\) |

The weighted source dimensions sum to
\[
84{,}672{,}315=\binom{31}{11}.
\]
The incoming rank-\(465\) witness from the original rank-eleven invariant family remains available in this larger coefficient space. Combining incoming rank and character-wise alternating parity gives the existing universal raw lower bound \(479\); the stronger degree-cell gate adds no further forced kernel.

## Artifact and resource

The [constructor](nonic-mixed-grading-full-hall.py) reads the eighteen representatives from the [mixed-grading census](nonic-mixed-grading-census.json), recomputes every five-region degree cell, constructs exact disjoint-subset adjacency, and stores the [complete record](nonic-mixed-grading-full-hall.json).

Run:

```sh
uv run --no-project --with numpy --with scipy python research/syk-r-charge-concentration-2/work/nonic-mixed-grading-full-hall.py
```

The script imposes a sixty-second wall-clock alarm. The current macOS runtime rejects lowering the process address-space limit, so the one-GiB memory policy uses a conservative preallocation guard and a resident-memory watchdog. The observed peak was about sixty MiB. No further checks or actual rank calculations are part of this artifact.
