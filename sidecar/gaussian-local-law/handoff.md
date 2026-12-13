# 固定四次 SYK 高斯局部律私有交接

2026-12-12 UTC。审阅件已完成，留待 Owner 判断。本文档仅供仓内恢复，已通过 `.gitattributes` 排除出匿名导出。没有向其他仓写稿，没有自行推送或改变远端、自动同步设置。没有运行 Lean、证书重验或批量审稿。

## 版本

* 仓内目录为 `Topic/syk-r-concentration/sidecar/gaussian-local-law/`。稿件内容提交为 `f194b09b7178a4789f4696bf6ba0c2345aee6f76`，该提交的子目录树为 `ea979c40d198548bf86dfc80b5d23641d5ce0b6a`。归档提交仅加入[审阅包](output/gaussian-local-law.zip)与本交接。可从仓根执行 `git log -1 --format=%H -- sidecar/gaussian-local-law/output/gaussian-local-law.zip` 取归档提交。
* [匿名入口](README.md) · [对应关系](mapping.md) · [题面与查重](comparison.md) · [归属与许可](NOTICE.md) · [校验清单](SHA256SUMS)。审阅包 SHA-256 为 `e7ea28934dd089c81305ae526ac3bd2e3a15148d637c9ae113bcecd87716e6eb`。清单自身 SHA-256 为 `ebe0d700af3fdbebbe47071f46cb7a51fce411967ca9a735fc6996d0917b786c`。
* 中文论文 [14 页](output/pdf/paper-zh.pdf)，英文论文 [15 页](output/pdf/paper-en.pdf)，[中文说明](output/pdf/significance-zh.pdf)与[英文说明](output/pdf/significance-en.pdf)各 1 页。四份均为单语。公共参考文献沿用原题名与学者署名。匿名包中不存在内部交接、私仓地址、作者资料、编译副产物、外部源码或提交注释。

## 数学截点

以 `research-atlas-cache` 下的固定文本为准。以下相对路径的起点分别是 `problem/0005-syk-sine2-universality/attempt/20261211-spectral-averaging/` 和 `problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/`。比对至 `e1a2549af9879c2f7aea175531e99c36aaf9df82`，实际使用的源文件未改动。其后独立在研方向不并入本版。

| 固定版本 | 稿件与范围 |
| --- | --- |
| `c90a7bd78cf6312a3e61812d22794e7ed2063f02` | `equality.md` 的 Ward 路线在紧能区给出 $N^{-3/4+\delta}$ 以上的精确高斯主项。`research-task/task/research-swarm/lean/review/syk-density.md` 的 SHA-256 为 `aeeb7324d1e78caabd78eb597dad35124f7cc1a53d8d9b1817f886101cb071b2`。该次复核仅覆盖所述早期范围，不覆盖后来证明。更早 `dbf46db6be8c4e27c3ae9aa3ed6e4c3c6bd59cd0` 对 `overlap.md` 的转置修正也不在本版证明链内。 |
| `54be330de945a5990366a57fe6f3d552a4141e91` | `block.md` 先求和标记再估范数，推进至 $N^{-3/2+\delta}$。 |
| `1cc3352e7415213f34f42f5623cc11ea96bb40f5` | `tilt.md` 在更细高度给同阶界，并在窗口与 $N^{-5/2}$ 之比趋于无穷时给出高概率夹界。夹界自身不能确定极限常数。 |
| `23be99a4417180d4a48bd9c9ec5876fe72759f73` | 第 63 题 `propagation.md` (1)、(23)，`frequency.md` (3)，`purity.md` (23)，`time.md` (5)。同一无偏置四次无序。`window.md` 的短频处理用于核对。双副本原稿已有带任意小正幂损失的修正全轴分布高概率界。已核对并向来源两方共享重叠，正文第 2、3 节和文献 [11] 明记归属。 |
| `f98fc9553b721b56f543b7e86a10cacbb7ce8370` | 第 5 题 `escape.md`、`endpoint.md`、`local-law.md` 与题源 `source.md`。文献 [12]。单副本对标量迹用 Plancherel，保留 $c_0N^2$ 的转移时间。配合短时间弦图和二阶导数，得到定理 2.2 再推出定理 1.1、1.2。证明所用各底稿的文件指纹见匿名映射。 |

在 $e^{it\sqrt N H}$ 中，原能量的 Fourier 时间为 $u=\sqrt N t$。全空间归一化迹对无标记函数与正块相同，正块标记补零时须乘二。全轴分布函数误差 $O(N^{-5/2})$ 是相对带样本二阶、平均四阶与六阶累积量及四阶累积量平方的有符号密度。全轴精确计数结论按窗长归一，需确定下限 $h_NN^{5/2}\to\infty$，Poisson 密度另需高度趋零。每个固定失败幂次有同一事件同时控制位置、窗长与高度，并有相应期望结论。取 $\delta=0$ 对应的固定倍数时没有精确主项。硬窗口同阶下界还要求紧能区和充分大的倍数。未列入 $N=26$ 的单独证明，也未把中心密度最终有限正性与微观 $\mathrm{Sine}_2$ 过程收敛写成已得结论。

## 原题与旧记录

* 官方题面 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，文件 blob `bd4be1fc0694618c1d7bd75a28d2807bbd90d047`，与本地 cache 一致。与同仓旧输入、Comparator 的 `source/entry.md` 比较只有链接差异，后二者 SHA-256 均为 `68e030461d0c5ac9aff7584a6c2f57da4df8c88a1163c2c3571e6759c60f3263`。9 月 29 日明确 $k\ge1$ 和固定尺寸 Poisson 极限，后续记录见匿名查重。
* `research-task/problem/syk-sine2-5/` 固定 `04c8d54a0360cb69a1a367f75580c1c4d5343076`。`review.md` 对应旧提交 `01099a607f3d1fc2b7b622300d463840aca182ff`。`status.toml` 所引本仓 `2a42bc063500161827d075c5dac8dc182c114a87` 的 `research/syk-sine2-universality/output/RESULT.md` 区分固定尺寸、介观与条件性圈方程归约。旧结果不替代本版证明，旧审查不替代本版复核。
* `research-atlas-comparator` 于 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` 的 `lean/ResearchAtlas/Foundation/SYK.lean` 及 `Atlas0005SykSine2Universality/{Definition,Challenge}.lean` 只用于核模型和目标。两项 11 月 26 日记录审的是题面。`central_sine_limit` 仍有 `sorry`，题面 `Drafted`，证明 `None`。本稿主链未形式化，无对应已编译证明或 Comparator 接受记录。

## 单语入口与复现

* `tex/paper-zh.tex` 和 `tex/paper-en.tex` 取 `\Brieffalse` 并载入 `paper.tex`。`tex/significance-zh.tex` 和 `tex/significance-en.tex` 取 `\Brieftrue` 并载入 `significance.tex`。四者均载入 `style.tex`。其中 `\Chinesetrue` 取 `\Bi{中文}{English}` 的第一项，`\Chinesefalse` 取第二项。`\sref`、`\lref`、`\tref` 及标题、页眉、元数据随同一开关切换。独立公式与编号共用，不需分割 PDF。
* 已按本地 `latexmk` 配置与 `yurie-thm` 编译，单份独占锁后释放。匿名版校样采用从包内直接可用的标准 `amsthm` 分支。私有选择文件 `tex/optional-theorem.tex` 不提交、不随包导出，若需重试本机样式，在该文件仅写 `\usepackage{yurie-thm}`，本机编译完成后移回目录内的 `tmp/local/`。匿名重现不需要该文件。
* 本地与独立编译均核过 174 对语言段、每语种 537 处段内公式、68 个编号标签、22 条书目。末轮日志无未定义引用、溢出或缺字。校验了嵌入字体、链接、元数据、文字提取和页数。两份说明另作单页检查。长稿未逐页目检。下列重现命令以本目录为工作目录，已对独立解包件执行，四份 PDF 均逐字节一致。跨 TeX 发行版只要求排版与内容等价。

```sh
root=$(cd ../../../.. && pwd)
export TEX_LOCK="$root/research-task/.state/lock/tex.lock"
export LOCKF=/usr/bin/lockf NICE=/usr/bin/nice
shasum -a 256 -c SHA256SUMS
sh script/reproduce.sh --compare
```

脚本逐份在 `latexmk` 前加 `/usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12`，外层勿再加锁。复原匿名包可在本目录运行下式，先写到本目录的临时区。使用子树而非提交对象，避免 ZIP 注释泄露提交信息。

```sh
mkdir -p tmp
TZ=UTC git -C ../.. archive --format=zip --prefix=gaussian-local-law/ --mtime=2026-12-12T00:00:00Z \
    f194b09b7178a4789f4696bf6ba0c2345aee6f76:sidecar/gaussian-local-law \
    > tmp/recovered.zip
cmp output/gaussian-local-law.zip tmp/recovered.zip
```
