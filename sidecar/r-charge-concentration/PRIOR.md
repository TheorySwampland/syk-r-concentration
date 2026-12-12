# Scope of the literature check · 查重范围

Checked on 12 December 2026 UTC. The comparison concerns the full complex space of odd forms and concentration in **every** nonzero-index residue for fixed finite $q,N$. A claim about a specific distribution, a conjectured rank formula or a study of a different Hamiltonian does not establish this assertion. The comparisons below identify what was found at the indicated versions. They cannot establish priority or exclude work missing from the indexes.

核查日期为 2026 年 12 月 12 日 UTC。比对对象是全复系数空间上固定有限 $q,N$ 时的结论，要求每个非零指标剩余类同时集中。本文未发现所查公开文本给出本稿新增区间的证明。检索受题名、关键词、公开范围与收录时间限制，不据此声称优先权。

## Question and earlier coverage · 题面与旧范围

The statement of problem 39 and both underlying manuscripts were checked directly. The archived problem matches the author’s text byte for byte. In the examined history, correction files and issue and pull-request searches, no change affecting its quantifiers was found. The [version record](EVIDENCE.md) gives the identifiers and content hashes. The result concerns a Zariski open set in the full complex coefficient space. The problem about a real random ensemble is separate and supplies no premise.

已比对第 39 题题面、猜想稿及配套论文。以作者版本为准，缓存逐字节相同。已查的提交、勘误、问题与合并请求未见改变量词的修订。稿件讨论全复系数空间的一般性，不使用实随机系综问题的结论。

The benchmark is the unpublished table cited as [11] in the paper, revision `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`. It records the following earlier claims.

| $q$ | Previously reported $N$ / 先前报告的范围 |
| --- | --- |
| $3$ | All $N\ge3$ |
| $5$ | $5\le N\le41$ and $43,45,47,49,51,53,55$ |
| $7$ | $7\le N\le39$ and $41$ |
| $9$ | $9\le N\le33$ and $35,37,39,41,43$ |
| Odd $q\ge11$ | $q\le N\le3q+2$ |

* Result 21 of `5a646ba` reports all cubic dimensions using finite inputs. Result 46 supplies the earlier low-degree injectivity argument. The paper proves the latter again. The former plays no role in its deductions.
* Result 74 of `f429890` reports generic vanishing for $j\le q$ when $N>3q$. Its consequence through $3q+2$ is earlier work. The earlier check focused on the central argument. No complete independent re-examination of that chain is asserted here.
* The recorded checks vary by case. The case $(7,24)$ has a separate review. A full independent audit of $(9,32)$ was pending in the record examined. No historical finite certificate is required to reproduce this paper.
* For $q=5$ neither the overlap $40,41$ nor the odd dimensions $43$ through $55$ are counted as additions. Earlier cubic isomorphisms used in this range are credited in [12]. The present witnesses verify the required maps directly.

上表是既有报告的覆盖记录。三次全维结果、旧界 $3q+2$、十三维及十五维的三次同构均不计作新增。不同旧结果的审阅深度各异。本稿独立给出所用的低次论证以及五次情形所需的整数子式，无须复算历史证书。

## Published work and corrections · 论文与勘误

* [Fu, Gaiotto, Maldacena and Sachdev, v3, §V](https://arxiv.org/pdf/1610.08917v3) give the supersymmetric model and the index framework. The [publisher’s correction](https://doi.org/10.1103/PhysRevD.95.069904) concerns the one-loop expression in (5.41). That expression is not used.
* [Chang, Chen, Sia and Yang, v3, §§1.1–1.2](https://arxiv.org/html/2412.06902v3#S1.SS1) discuss numerical witnesses and generic rank, in particular (1.8)–(1.9). Their supercharge-chaos conjecture includes a macroscopic index at large Hilbert-space dimension and additional spectral questions.
* [Chryssanthacopoulos and Vegh, v2, Appendix A.1](https://arxiv.org/html/2608.12160v2#A1.SS1) is the 16 October 2026 revision. Formula (120) occurs in Conjecture A.1. The reported finite checks there use $q=3,5,7,9$ up to $N=14$. The proof here takes no general block-rank formula as input.
* [Lundqvist and Nicklasson, v1, Propositions 4.4–4.5 and §5](https://arxiv.org/html/1803.03563v1#S4) study odd principal ideals. They cover small cubic, quintic and septic cases. In their obstruction at $(q,N,p)=(11,21,5)$, the two endpoints $5,16$ share a zero-index class. The example is compatible with the finite question. The paper gives the exact Hilbert-series translation in (2.5).
* [Marchesi and Miró-Roig, v2, §6](https://arxiv.org/html/2501.15635v2#S6) formulate related questions about multiplication and rank. [Boij and Lundqvist, v1, §5](https://arxiv.org/pdf/2608.22823v1) treat two quadrics. [Fröberg and Löfwall, v3](https://arxiv.org/html/2504.13591v3) address genericity of graded algebra constructions. These results do not give the claimed cohomology profile for a single general odd form.
* [Hughes and Shigemori, JHEP 07 (2026) 224](https://doi.org/10.1007/JHEP07(2026)224) discuss concentration for the D1–D5 conformal field theory. Their cochains and symmetry sectors differ from the finite SYK complex here.

原模型的出版勘误涉及本稿未用的单圈公式。有关超荷混沌的宏观猜想与有限维全称命题须分开。最新核对的分块秩公式仍为猜想。外代数文献的反例位于零指标类，不能据此否定本题。两二次生成元及 D1–D5 模型也有各自的假设与研究对象。

## Public mathematical collections · 公开数学资料库

The checks included the problem title and combinations of *supersymmetric SYK*, *Sachdev*, *R-charge concentration*, *fortuity*, *odd form*, *exterior algebra*, *generic principal ideal* and *Hilbert series*. The versioned pointers below bound the comparison.

* [OpenAI mathematics overview](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/overview.tex) and [formalization inventory](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml). The bound-state problem numbered 270 concerns BFSS. Exterior-algebra matches in the examined records concern other tensor or differential constructions.
* [Anthropic formal mathematics](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) and [black-hole physics account](https://www.anthropic.com/research/claude-black-hole-physics). The complexity-theoretic and black-hole results identified there have different hypotheses, including weakly coupled gauge theory and modular bootstrap.
* [Google DeepMind Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) and [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec). The [Hamiltonian definitions](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.07956/Papers/arxiv_2309_07956/Hamiltonians.lean#L420-L467) include a number-conserving four-fermion operator. The [public catalog](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) examined had 24,807 entries and SHA-256 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. Its relevant exterior-algebra hits concerned monomial modules.
* [Hexagon search](https://hexagonmath.org/search?q=SYK) returned items on [mass-deformed moments](https://hexagonmath.org/2611.01076v1) and [JT gravity and simulations](https://hexagonmath.org/2611.00295v1). An [exterior-algebra match](https://hexagonmath.org/2612.00969v1) concerns a Verlinde setting. The search service is mutable, so individual records are given by version.

查阅范围包括 OpenAI、Anthropic、Google DeepMind 与 Hexagon 上述公开资料。按固定文本与个别版本核对研究对象，不以关键词命中代替数学核对，也不将目录未命中解释为没有相关工作。
