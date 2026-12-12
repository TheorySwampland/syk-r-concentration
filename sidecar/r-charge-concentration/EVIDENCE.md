# Claim and evidence · 结论与证据

The article is a partial solution of Theoretical Physics Research Atlas problem 39. The evidence is a mathematical proof. The two languages use the same theorem, equation and bibliography numbering. The notes below identify the earlier material and the specific parts that are established here.

本文局部解答 Theoretical Physics Research Atlas 第 39 题。结论依据为论文中的数学证明。中英文使用相同的定理号、公式号及参考文献编号。下列版本号标识可供追溯的固定文本，阅读与重现不需要取得这些未刊文本。

## Parameter range · 参数范围

* For each **odd** $q\ge300$, (1.4) defines $s_0(q)$ as the largest integer $0\le s\le\lfloor q/100\rfloor$ with $s\le1$ or $A_q(s)<e^{0.16q}$. The proof of monotonicity is in Section 7.1. Theorem 1.1 applies to every $q\le N\le3q+2s_0(q)+2$.
* The **extra** dimensions begin at $3q+3$. They extend at least through $3q+4$, and through $3q+2\lfloor q/100\rfloor+2$ for odd $q\ge1250$. Neither lower threshold asserts an even-$q$ concentration result.
* For $q=5$ the self-contained range is $40\le N\le63$ together with odd $65\le N\le75$. Relative to [11] this adds every even $N$ from $42$ through $62$ and every odd $N$ from $57$ through $75$. The range $5\le N<40$ is quoted only as historical context. No claim is made here for even $64\le N\le74$.
* Each fixed $(q,N)$ in Theorem 1.1 has **one** nonempty dense principal open in $\Lambda^q\mathbb C^N$. On it, simultaneously for every $0\le a<q$ with $\chi_a\ne0$, every degree $0\le p\le N$ in that residue has the multiplicity in (1.7). The closed-window vanishing (1.6) also applies to the zero-index class when present. At odd $N$ the endpoint pair has equal multiplicities. The theorem does not prescribe their common value.
* For odd $q\ge300$ beyond the interval, Theorem 1.2 gives generic vanishing at $j$ and $N-j$ for all $0\le j\le q+s_0(q)$ with $2j+q+1\le N$. The result leaves the universal question open, including $(q,N)=(11,36)$.

奇数 $q\ge300$ 的精确充分条件见[判据](tex/criterion.tex)。从 $3q+3$ 开始计入增量，旧界 $3q+2$ 已有报告。每对 $(q,N)$ 在全复系数空间中只选一个非空稠密主开集，同时覆盖每个非零指标类及其全部次数。在奇数 $q\ge300$ 时超过所证区间后，保留定理 1.2 的低次消失及其对偶结论。五次情形独立覆盖 $40\le N\le63$ 及从 $65$ 至 $75$ 的奇数维。较旧表新增 $42$ 至 $62$ 的偶维与 $57$ 至 $75$ 的奇维。奇数 $N$ 时两端点重数相等，定理未给出共同取值。

## Mathematical correspondence · 数学对应

| Paper / 论文 | Input and verification / 依据与核对 |
| --- | --- |
| [§1](tex/introduction.tex), (1.1)–(1.3), [Lemma 2.1](tex/index.tex) | Problem 39 and the two manuscripts in [3]. The walk recurrence proves the exact sign and tie criterion. 题面、Hodge 对应和指标符号均为已有材料。 |
| [§2.2](tex/index.tex), (2.3)–(2.4) | At $N=3q+3$, residue $1$ has positive index and center $2q+1$. The needed kernel equals $CV_N$. This explains the first new degree. 新增的 $q+1$ 次消失直接影响非零指标类。 |
| [Lemma 3.1](tex/descent.tex), [Lemma 6.3](tex/incidence.tex) | Extension by a mode and the previously reported injectivity below $q$ in [10]. Both proofs are included. 增维和低次单射完整重述，不计为新定理。 |
| [Lemma 3.2](tex/descent.tex), (3.3)–(3.8) | `range.md`. A regular family at fixed $\beta$ produces $K$. The quotient by a linear factor retains $\binom n{s-1}$ in the error. Subtracting a boundary gives an actual cycle with rank (3.4). 这里的 $k$ 包含全部入射边界。 |
| [Theorem 4.1](tex/division.tex) | `division.md`. Graph coordinates, balancing two copies and extracting coefficients give a single multiplier with rank error at most $2n^2\binom ns\delta$. 不能为不同方向分别选择乘子。 |
| [Theorem 5.1](tex/resolvent.tex), (5.1)–(5.8) | `resolvent.md` and `spectrum.md`. The transpose in $T$, covariance bound and signed spectrum yield $k/M\le3e^{-0.16q}$ when $q\ge300$ and $q\le p\le1.01q$. 这是方阵核的估计，尚未推出相邻维数正合。 |
| [Theorem 6.1](tex/incidence.tex), (6.1)–(6.4) | `incidence.md` and `extension.md`. The projective count gives $t+1$, independent coloring gives the general lower bound, and the fixed-size fourth moment handles $s=0,1$. 秩界对一般系数处的每个非零循环同时成立。 |
| [Theorems 1.1–1.2](tex/introduction.tex), [§7](tex/concentration.tex) | `extension.md` (1)–(4) and `range.md`. Compare (7.3) with (6.1) or (6.2), propagate, use top-wedge duality and the Euler identity, then intersect finitely many rank opens. (7.5) is the direct rank recurrence. 区间、所有非零指标类、同一开集及重数均保留。 |
| [Appendix A](tex/arithmetic.tex), [significance](tex/significance.tex) | The rational remainder in (A.1) and [arithmetic.py](arithmetic.py) bound the logarithms, check the four values of $s_0$ and recompute the two indices at $q=301$. 算术检查只核对常数与例子，普遍结论由正文证明。 |

## Fixed text · 固定文本

These identifiers distinguish unpublished versions without exposing a private repository address. All proofs needed for the result are in the paper.

| Source / 来源 | Version / 固定版本 |
| --- | --- |
| Problem 39 in [4] | Snapshot `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`, last file change `2488fbb697a7dd542e85dccd35baa1ad87614cc2`. The current source and the cached text have Git blob `5de820b563aabd05349ef78960659ab521edf5a7` and SHA-256 `94647a812952bbe1b11c92790e2daf3b3196503dff1fa9ce89d8b648663fe645`. |
| Conjecture 1 and companion manuscript in [3] | `b683486960f46b844fff7e0d3f5e090343fbfbf3`. The two texts are unchanged in `fdafc944b47be2823f2e59747c3fcd9a0bd275dd`. SHA-256 for the conjecture text is `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`, and for the manuscript it is `bb93ab2a6caddc0aca66861162103e94343a6405878d1d11b4fc8c481155b8f1`. |
| Result 46 in [10] | `5a646ba5413b1417475c5390c95d6214da2c4bbd`, note blob `312fc4231a728fe8eb33fc9f84d270bccb39eb44`. |
| Result 74 in [5] | `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`, consequence note blob `9fb91802ab6b544637b8ae33994480d89d8a66cb`. |
| Earlier coverage table and subsequent study | `6a5d7c246b392972ddbc4c51fea1fe70cc464d35` and `a42dac06734be1d72ff0bcf7d43b5d7f0ef4a23c`. The second identifies $H_C^{q+1}$ at $3q+3$ as outstanding. Its auxiliary injection results are not premises. |
| Prior problem assessment | `04c8d54a0360cb69a1a367f75580c1c4d5343076`, assessment dated 16 November 2026. It predates the present extension. |
| Reviewed extension | `fc66b47f48051eb58066f6324696861e72ea8a6a`. Independent mathematical review dated 12 December 2026, SHA-256 `a4def387edb9b5e86eb10a1be46de68a7f51bf614159c35152ba3f875c0dc6fd`. |

The reviewed version corrects a missing $q$ in the numerator of an earlier product. Equation (7.1) uses $\prod_{i=1}^s(2q+2s-i+1)/(q+i)$ with $n=3q+2s$. The preliminary bound at $q\ge100000$ and the separate moment estimate play no role in the claim.

核定版本已改正旧乘积的分子。式 (7.1) 使用 $2q+2s-i+1$。最初只适用于 $q\ge100000$ 的界与另一份矩估计均未用作本稿结论。历史有限域证书只作为背景。第 8 节另有完整的直接计算。

| Reviewed proof text | SHA-256 |
| --- | --- |
| `range.md` | `5fc9548e90ee0d3f717976a07a42f650a641150f98f55e45e9b31c175fd2f564` |
| `division.md` | `ac8cb95d70b168aec15797546eceeab82f687fff7c450135622315168293594c` |
| `resolvent.md` | `db2a5a44616450b5800a1d5665775a61949846295e71efe41a2e0b5a8b6c6d7c` |
| `spectrum.md` | `f24d659c51651c434269e136a12089be3de13f7c35ab3d96500136caae99e27a` |
| `incidence.md` | `c44734dd1fff9e2822894a5dbb81260658c295bb0ef5118653f6e3d0d6cbfd65` |
| `extension.md` | `1b383164e7f8bbf7dc588a7596692b894cf0e2e1da226ea252a34fc211779ee8` |

## Quintic proof · 五次证明

[Section 8](tex/quintic.tex) proves the input facts and the deformation lemma. The subsequent constructions operate on the same four cohomology groups $A,J,K,T$. They give the following chain of implications.

| Paper / 论文 | Verified statement / 核实的结论 | Input / 具体输入 |
| --- | --- | --- |
| [Lemma 8.1](tex/quintic.tex), (8.1) | A minor on the kernel to the cokernel increases rank. On cohomology this gives vanishing after perturbation. 从核到余核的一阶映射控制增秩。 | Leading coefficient of a minor and (3.1) |
| [Lemma 8.2](tex/quintic.tex), (8.3)–(8.7) | The two quadratic tests and cubic isomorphisms at $13,15$. Two additional joint tests on the $15$-dimensional block. 十三维和十五维的输入及两项加强检验。 | Ten integer minors, including direct replacements for the earlier inputs in [12] |
| [Lemma 8.3](tex/lifting.tex), (8.8)–(8.10) | At $17$ the cubic has kernel $W$ of dimension at most $1375$. The three projected linear images are independent, and $M$ embeds $W$ in $K/LA$. 这两条单射在同一参数处成立。 | (8.4) for the quotient and (8.5) for three linear images, then the intersection of rank opens |
| [Lemma 8.4](tex/linear.tex), (8.11)–(8.13) | For $U=\ker\rho(v)$ one has $\dim U\le1$ at $13$ and $U=0$ at $15$. The other two tests give (8.12). 四块及五块使用相同输入。 | Four additional integer minors. In (10.1) use $(v_i,w_i,N_i)=(v,u,N_0)$, so $w_i=e_1$ |
| [Lemma 9.1](tex/triple.tex), (9.1)–(9.13) | Three blocks plus one mode give every even $N$ from $40$ through $52$. Four projections detect the entire kernel. The summand $G$ and projection III are put aside before scaling. 先分离单偶变量关系，再对其余部分缩放。 | `split.md`. The three block dimensions are independently $13,15,17$. The size bounds in (9.2) are $625,2250,9500$ |
| [Lemma 10.1](tex/four.tex), (10.1)–(10.8) | Four blocks give every even $N$ from $52$ through $60$. In the quotient, square coefficients and mixed coefficients distinguish the two types of kernel summands. 投影之后才对三份补空间所在的列缩放。 | `four.md` and the local conditions in `linear.md`, each block of dimension $13$ or $15$ |
| [Lemma 11.1](tex/weak-four.tex), (11.1)–(11.7) | $N=62,63$. First remove the extra single-even-factor relations, then the eight summands of $J_1J_2J_3W$. 固定边系数同时满足三角形和交叉条件。 | `four-weak.md` with block dimensions $15,15,15,17$ |
| [Lemma 12.1](tex/five.tex), (12.1)–(12.3) | Odd $N=65,67,69,71,73,75$. Keeping a $B_h$ factor gives the four-block projected map on the other factors. 五个非空开条件在同一参数空间取交。 | `five.md`, five blocks of dimension $13$ or $15$. The choice $\alpha_{ij}=i^{j-1}$ gives the required nonzero minors |
| [Section 13](tex/conclusion.tex) | The closed window at even $N$ implies the next odd case by (3.2). (2.2) yields (1.7) on the common open. 偶维可推出下一奇维，反向推论未使用。 | Lemmas 8.1–12.1, duality and (3.1) |

### Independent numerical input · 独立计算输入

[quintic.c](quintic.c) implements the two tables of Section 8. Every column is an actual exterior monomial before taking cohomology. The columns attached to the auxiliary variables implement the boundary quotients. The nonzero minors modulo $1009$ bound ranks over $\mathbb C$ from below. Every claimed injectivity uses a separate upper bound from the incoming boundary dimension.

* `e=0` checks the bottom outgoing map $C_{m-1}$. For `e=1` the value of `d` chooses $L$ or $P$. The joint test $(L,M)$ has `e=2`. The two- and four-input tests (8.4)–(8.5) have `e=3,4`. Their ranks are $11800$ and $23600$, with incoming dimensions $30$ and $60$.
* `e=5,6,7` denote $\Phi,\Phi_1,\Phi_2$. At $n=13$ their ranks are $3352,4717,6992$. For $\Phi$ this leaves dimension $15$ including $14$ dimensions of boundaries, so it only implies an upper bound on the characteristic-zero nullity after taking the quotient. The other two tests have exactly the necessary rank. At $n=15$, $\Phi$ has rank $13140$ and boundary dimension $120$.
* All fourteen ranks were also obtained using a separate implementation based on sorted subsets, row-wise set differences and finite-field matrix rank. The product of pivots depends on the chosen order. The included C program uses the pivot order in the paper. It and the printed description suffice to repeat the computations.
* [arithmetic.py](arithmetic.py) also checks the six independent classes in (9.10), the annihilating functionals (9.12), the nine vectors (9.13) and all $27$ choices of a determinant.

文中固定的系数按二进制掩码递增、序号从零起算。两份独立矩阵实现所得十四组秩一致。整数提升只把模素数非零子式作为秩下界，再以入射边界排除多余核。十三维 $\Phi$ 单项只给 $\dim U\le1$，后两项把相应的联合单射直接提升到特征零。正文与程序没有把模素数时的一维核当成复数域上的等式。

### Revision history · 修订依据

| Version | Review boundary / 复核边界 |
| --- | --- |
| `fdef75cd7e954a156bf0d785821b3c80db63c1e4` | Earlier three-block construction using invertible cubics and earlier results 169, 215. The paper verifies the needed cubic maps directly. |
| `551702902ca8cf424177a929dd2026057266163b` and `1e31f5c326aa643b25b07fc822e7d7ef4428f97c` | The original argument for $48$ was withdrawn. It divided a column by a parameter despite a surviving constant term in the second projection. It is excluded. |
| `5849620b0cf2e0858b3370a8003a3f3614cff8de` | Corrected argument for $48,49$. The corrected scaling leaves $T'_{13}$ unchanged. The more general Lemma 9.1 supersedes this separate proof. |
| `731c1c1e84918ae75b7d732cf735fb7e4d469ce8` | Three blocks with possibly singular cubics, including $50,52$. Review in `866e1798cbab09f459cdb24b99770b90a93c696c`. |
| `866e1798cbab09f459cdb24b99770b90a93c696c` and `4c1ce756f404d142c18d486f4dfd09888c9a9567` | Four-block proof through $61$. The older weight-$3$ linear minor at $n=13$ is $909$, corrected from $956$. The paper uses different matrices and a different monomial order. |
| `57a5433d1a5764063cd425065ae72265cbe68dae` and `cfd1f13f75d1a064a7ef907e8fab84b65caabfcd` | Extension to $62,63$ and the odd dimensions from $65$ to $75$. The cumulative review at the latter revision has SHA-256 `0c263fbfbc947ea00ee707a54e929910ed03e69fa391be2e80d78da73f7a7485`. |

In the corrected $48$ calculation, use the three row labels $A,B,C$ for the quadratic coordinates. In the ordered basis $(AA,AB,AC,BB,BC,CC)$ the functional has coordinates $(1,1,-1,1,1,-1)$. In $(AA,BB,CC,AB,AC,BC)$ it has coordinates $(1,1,-1,1,-1,1)$. These give the same linear functional. The $R_2$ contribution combines to $-C(A+B)p+C(B+C)p=C(C-A)p$, and the $R_3$ contribution is $B(B-C)$. Both vanish under this functional. The first-order values on the three remaining positions are $3,3,-1$ up to the respective column signs. Here $p=I^{-1}P_3$ represents the cubic map in coordinates given by an isomorphism $I\colon A_3\to T_3$.

此处两个系数序列仅因基序不同。旧计算的 $T'_{13}$ 在第二投影中有非零常数项，修订版保留该列不缩放。两种写法在 $R_2,R_3$ 上的计算一致。正文第 9 节采用另一套经核对的四投影证明，其中的缩放只对指定的商进行，不引用被撤回的论证。

## Lean status · 形式化范围

The statement snapshot is `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. Its problem-specific statement, definition and review files agree with `209afb7bd675134b20d3098ee05c6d60b4a7fecc` and `7ef5dba19eafb45ca622c236980032d7e76ab6a7`. The two 26 November 2026 reviews cover the statement. The recorded statement fingerprint is `8ee5e347a37e321b`.

| Mathematical object | Declaration in `ResearchAtlas.Atlas0039SykRChargeConcentration` | Scope |
| --- | --- | --- |
| (1.1), coupling coordinates | `Forms`, `differential`, `coefficients` | Full exterior powers, left wedge, ordered basis |
| (1.2), (3.1) | `cohomologyDimension` | Outgoing nullity less incoming rank, incoming zero below $q$ |
| (1.3) | `eulerIndex`, `center` | Alternating binomial sum and minimizers of $\lvert2p-N\rvert$ |
| (1.7), restricted by (1.4)–(1.5) | `r_charge_concentration` | Same conclusion and quantifier order. The Lean question ranges over **all** odd $q\ge3$, $N\ge q$. Theorem 1.1 proves the indicated ranges. |

The nonvanishing locus of a nonzero polynomial is nonempty and dense over $\mathbb C$. Every nonempty Zariski open subset of affine space contains such a principal open. This explains the single-polynomial formulation. The proof of Theorem 1.1 gives the principal open directly.

* **Statement**. The recorded status is `Drafted` with `lean_proof = None`. The challenge declaration ends in `sorry`. The definition and challenge source blobs are `95fe3231e251b3e5a43bda80fd4ade7a7cff744f` and `a49dec73f4a61e8cad51daf811a1ef5df8af0a0b`.
* **Proof**. No Lean proof, compiled proof artifact or Comparator acceptance is claimed for Theorems 1.1–1.2 or their intermediate estimates. There was no Lean build or proof replay for this edition. The definition and challenge files are not distributed.

题面声明已起草并经过两次声明审阅。本文的区间定理、奇维增量、低次消失和各项证明均按未形式化处理，没有本稿已编译的 Lean 证明或 Comparator 接受记录。未运行 Lean 编译或重核验。可重现内容包括论文排版、双语对应、有理数算术检查和有限域子式检查。
