# Majorana 随机标架下的纯度极值与 SYK 子系统界

**Sharp purity tails for random Majorana frames and subsystem bounds for the SYK model**

| Document · 材料 | 中文 | English |
| --- | --- | --- |
| 论文全文及参考文献 · Paper with references | [PDF · 24 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 26 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 · Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

## Result · 结论

对每个偶数 $N>2m$ 先固定任意输入态（包括纯态与混态），作宇称平均，再独立均匀抽取 $2m$ 列的实正交标架。记 $\rho_U$ 为这 $m$ 个模式上的局部态。固定 $m\ge 1$ 和 $1<r<2^m$，定理 1.1 给出

$$
\lim_{N\to\infty}\frac1N\log\sup_\omega
 \Pr_U\{2^m\operatorname{Tr}(\rho_U^2)>r\}
   =\frac m2\log(2-r^{1/m}).
$$

The positive-parity vacuum attains the exponent. At corresponding thresholds the purity, the largest local eigenvalue and the absolute expectation of the top monomial can exceed their thresholds on the same frame with the same optimal exponential cost. The extremum concerns the probability for an input fixed before sampling the frame.

四次高斯 SYK 的应用固定 $N=8k+2$、正宇称和同一个前 $m$ 自旋子系统。定理 7.3 控制旋转不变的谱序选集，空选集取零。定理 8.1 和 9.3 同时控制全谱与闭带 $[-1,1]$，保留空带罚值二。定理 10.1 给出真实相互作用产生的趋零尺度下界。**第 63 题所要求的整个中心带最大偏差趋零仍未解决。**

In the quartic ensemble the full-spectrum trace-norm bound has a strictly positive threshold. The sequential bound is at most $2\sqrt{1-2^{-1/4}}+o_{\Pr}(1)$ for $4^m=o(N)$. For fixed $m\ge2$, the worst positive-parity central-band deviation satisfies $\Pr_J\{\Delta_{N,m}\le x_N\}\to0$ for every deterministic nonnegative $x_N=o(N^{-2})$. This is compatible with convergence to zero of the worst error. The results neither prove nor refute the [strong subsystem ETH question](problem/0063-syk-strong-subsystem-eth/source/entry.md).

## Review · 审阅

* [结论和证明对照 · Claim and evidence map](mapping.md) links theorems to the mathematical argument and distinguishes conditional implications from completed proofs.
* [已有工作和查重 · Comparison](comparison.md) records the scope of earlier Gaussian laws, moment estimates, SYK results and public formalization catalogues.
* [Lean 核验范围与复现 · Lean evidence and reproduction](lean/README.md) identifies the [twenty declarations](lean/record/DeliveryAudit.txt) checked through [one import](lean/SYK.lean) at `4d1de96db67f5b2de3bd6b906a8a253f723b0650`. For each fixed $m\ge1$ the builds cover the exact purity exponent, attainment by the vacuum, the full-spectrum upper exponent, the positive band threshold $P_m$ and the selection bound under size control in probability. For one mode they also establish the exact finite beta law.
* [来源归属与许可 · Attribution and permission](NOTICE.md) identifies reused material and licences. This copy is for private review.

对任意固定 $m$，一般态纯度上界的倾斜截断条件已在 Lean 中证明。式 (8.2) 是全谱纯度的上率，式 (1.10) 是闭带的正常数上界。三项共同角度率、式 (8.1) 的联合事件、带内谱质量的超指数界、保真度和四次下界仍由纸面证明给出。没有第 63 题的完整证明或 Comparator 验收。

四份 PDF 各自单语。上表四个 TeX 入口在载入共用正文前设置 `\ifChinese`，由 `\Bi{中文}{English}` 选择一个语言分支。两版论文共用显示公式、定理编号与参考文献，页码可以不同。第 3 节证明条件投影的均方界，第 4 节处理依赖样本的坐标选择和两组替换，第 5 节完成上界，第 6 节给出同一标架上的真空下界。第 7 节单独处理同一子系统、选态量词与空带。第 11 节给出固定模式数下依概率控制选集大小的阈值公式。

## Reproduction · 独立复现

The review tree is self-contained apart from standard software and the dependencies listed in the Lean manifest. No personal TeX configuration is needed. The [source layout](tex/style.tex) supplies `amsthm` environments and accepts an optional local theorem style. The builds use XeLaTeX, STIX Two Text and Math, Libertinus Sans, Inconsolata and Fandol. The bibliography is [typeset directly](tex/reference.tex).

Use the following commands from this directory in a separate copy. The first two inspect the archived files without contacting a service or running Lean. The script uses Python 3.9 or later and the Poppler utilities `pdfinfo`, `pdftotext` and `pdffonts`. A local `python3 -B` can replace `uv run --no-project python -B`.

```sh
shasum -a 256 -c SHA256SUMS
uv run --no-project python -B script/check.py
```

下面的命令用于在独立副本中用常规 TeX Live 重建。四个入口各自产生 PDF，校对脚本只读取输出和日志。不同 TeX 发行版、字体和定理样式可能改变分页和二进制摘要。已交付的文件摘要见 [PDF 清单](output/pdf/SHA256SUMS)。

```sh
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
(
    cd tex
    for doc in paper-zh paper-en significance-zh significance-en
    do
        latexmk -norc -xelatex -outdir=.aux -halt-on-error -file-line-error "$doc.tex" || exit 1
    done
)
uv run --no-project python -B script/check.py --compiled
```

Each entry begins with a XeLaTeX engine marker for installations whose `latexmk` already honors it. The script compares bilingual inline formulas, reference keys, theorem and equation numbers, the worked example, table values, PDF metadata, embedded fonts and reference links. It also enumerates finite pairing examples from Lemma 10.2 and matches the archived declaration names and axiom lists to the twenty queries in the single-import audit. It compares that transcript with its [original build log](lean/record/Delivery.log) and checks the source and transcript digests in the [evidence index](lean/README.md). None of these checks replaces the mathematical proof or a proof-assistant build.

独立审阅只需清单中的文件和清单本身。构建目录、SyncTeX、个人配置及版本库历史不属于交付物。Lean 的复现方法和已有构建记录分列在 [Lean 说明](lean/README.md) 中。打包期间没有启动 Lean 编译或独立内核复验。
