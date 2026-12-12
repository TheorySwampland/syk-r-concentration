# R-charge concentration in supersymmetric SYK · 超对称 SYK 的 R 荷集中

**Anonymous review edition · 匿名审阅本**

12 December 2026

| Text / 文稿 | PDF | XeLaTeX |
| --- | --- | --- |
| 论文全文 | [中文](output/pdf/paper-zh.pdf) | [paper-zh.tex](tex/paper-zh.tex) |
| Full article | [English](output/pdf/paper-en.pdf) | [paper-en.tex](tex/paper-en.tex) |
| 重要性说明 | [中文](output/pdf/significance-zh.pdf) | [significance-zh.tex](tex/significance-zh.tex) |
| Significance | [English](output/pdf/significance-en.pdf) | [significance-en.tex](tex/significance-en.tex) |

## Mathematical result · 数学结果

This is a partial answer to Theoretical Physics Research Atlas problem 39 for the standard one-flavor $\mathcal N=2$ SYK model. For each fixed admissible $(q,N)$, one nonempty dense Zariski open set in $\Lambda^q\mathbb C^N$ works simultaneously in all degrees and every nonzero-index class. Its cohomology is concentrated at the unique degree nearest $N/2$ in that class, with multiplicity the absolute index. Cohomology outside $|2p-N|\le q$ vanishes in all classes. The two possible endpoints at odd $N$ have equal multiplicities, with their common value left undetermined.

本文局部解答 Theoretical Physics Research Atlas 第 39 题。对下列每一对 $(q,N)$，全复系数空间中同一个非空 Zariski 稠密开集同时适用于全部次数及每个非零指标类。每个这样的类只在最接近 $N/2$ 的唯一次数有上同调，重数为指标绝对值。所有类在闭窗口 $|2p-N|\le q$ 外均消失。奇数 $N$ 时的两个并列端点重数相等，定理未确定其共同取值。

* For **odd $q\ge300$**, the range is $q\le N\le3q+2s_0(q)+2$, with $s_0$ given by [the explicit test](tex/criterion.tex) in (1.4). The extension beyond the earlier $3q+2$ starts at $3q+3$ and reaches at least $3q+4$. For odd $q\ge1250$ the upper endpoint is $3q+2\lfloor q/100\rfloor+2$. Theorem 1.2 also covers every larger $N$ in degrees $j,N-j$ for $0\le j\le q+s_0(q)$ and $2j+q+1\le N$.
* For **$q=5$**, the paper proves $40\le N\le63$ and odd $65\le N\le75$. Relative to the prior table it adds the even dimensions from $42$ through $62$ and the odd dimensions from $57$ through $75$.

大奇数阶的增量从 $3q+3$ 开始。精确判据与两个统一上界见定理 1.1，超出该区间时的低次消失及其对偶见定理 1.2。五次结果独立覆盖 $40$ 到 $63$ 以及 $65$ 到 $75$ 的奇维，首个后续偶维缺口是 $64$。全参数猜想仍未解决。

* [Claim and evidence · 结论与证据](EVIDENCE.md) maps the statements and proofs to fixed revisions, the corrected computations and the limited formalization record.
* [Earlier work · 先行工作](PRIOR.md) separates the earlier ranges, physical conjectures, algebraic results and public mathematical collections.
* [Review and license notice · 审阅与许可](NOTICE.md) records the scope of this copy and the external typesetting dependencies.

## Reproduction · 独立重现

Use the directory containing this file. All mathematical statements, definitions and proofs required to check the result are included. No remote repository, login, network connection or Lean toolchain is needed. The scripts use Python 3.10 or later with its standard library, a C99 compiler with 32-bit or wider `int` and a TeX installation with XeLaTeX and `latexmk`.

以下命令均在本文件所在目录运行。重现无需私有仓、账户、联网或 Lean 工具链。数学输入和证明均已包含在文稿内。使用 Python 3.10 或更新版本、支持至少 32 位 `int` 的 C99 编译器以及带 XeLaTeX 和 `latexmk` 的 TeX 发行版。

### Calculation · 数学计算

```sh
python3 -B check.py
mkdir -p tmp
cc -std=c99 -O2 -Wall -Wextra -pedantic quintic.c -o tmp/quintic
./tmp/quintic
```

[check.py](check.py) checks the four PDF digests against [SHA256SUMS](output/pdf/SHA256SUMS), pairs the inline formulas and references within each bilingual text block, and runs the rational checks in [arithmetic.py](arithmetic.py). These include the constants, example endpoints, two index values and the small exterior products of Section 9. Displayed equations use shared TeX. [quintic.c](quintic.c) checks every row of both modular-minor tables in Section 8 and exits with an error on a discrepancy. The calculation is deterministic.

第一条命令核对四份 PDF 的摘要、每个双语块中的行内公式和引用，并以有理数检查常数、区间示例、指标与第 9 节的低维外积。两种语言共用行间公式。C 程序逐行核对第 8 节两张表的列数、秩、零度和主元积，所需矩阵从正文给出的系数生成。计算检查与纸笔证明的分工见[证据表](EVIDENCE.md)。

### Typesetting · 排版

```sh
sh reproduce.sh
python3 -B check.py --build
```

[reproduce.sh](reproduce.sh) builds the four entry points sequentially in `tex/.aux/`, leaving the delivered PDFs untouched. It uses XeLaTeX, `latexmk -norc` and a fixed timestamp. [style.tex](tex/style.tex) uses `amsthm` as a fallback if the optional local theorem package is absent. A full TeX Live 2025 distribution supplies the standard packages, STIX Two, Libertinus and Fandol. On a shared macOS host, setting `TEX_LOCK` to the designated lock file runs each build separately under `lockf` at nice level 12. No outer lock is needed.

`--build` checks the final logs, labels, citation coverage and bibliography numbers in the two languages. The supplied documents were compiled with TeX Live 2025 and `latexmk` 4.87. A second build using the standard theorem environment produced the same theorem, equation and reference numbers. Font and engine versions can affect pagination and PDF bytes. `--same-pdf` additionally compares the local files byte for byte with the delivered PDFs when using the delivery toolchain.

排版结果写入 `tex/.aux/`，保留交付的四份 PDF。可由完整的 TeX Live 2025 环境重现，缺少可选本地定理宏包时自动采用标准 `amsthm`。在共用的 macOS 主机上，可用环境变量 `TEX_LOCK` 指定共用锁文件，由脚本逐份加锁，无须外层锁。`--build` 核对最终日志、标签和引文。两套环境的定理、公式及参考文献编号相同，字体与引擎版本可能影响分页和文件字节。使用交付时的工具链时，可另用 `--same-pdf` 逐字节比较。

### Review archive · 审阅包

```sh
python3 -B check.py --archive
```

This writes `output/review.zip` containing the four PDFs, their digest file, the TeX sources, the checks, this entry and the three supporting notes. It excludes build logs, local history and compiled executables.

该命令生成 `output/review.zip`，包含四份 PDF、摘要文件、排版源文件、检查程序、本入口与三份附注。包中不含构建日志、版本库历史或已编译的可执行文件。
