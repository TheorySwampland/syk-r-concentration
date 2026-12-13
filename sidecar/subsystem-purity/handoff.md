# 私阅交接

本页只作仓内续接，不在匿名清单中。交付入口为 [README](README.md)。可直接解开[独立匿名私阅包](output/subsystem-purity.zip)，从内附的 `README.md` 开始。稿件、译文、证据及上游归属均集中于本目录。只在本目录做路径提交，保留原同步机制。尚未公开、推送、上传或投稿，待审阅。

## 固定来源

以下相对路径以 Research 工作区为根。控制面 `research-task/problem/syk-eth-63/` 的历史评估是对旧批次的评价，不当作证明。所查登记目录最近变更 `80b349390de2c480860d01aba823b4a89a38a2a8`。

* 官方作者仓 `chimingchang/theoretical-physics-research-atlas` 的默认分支为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。`research/problems/63-syk-strong-subsystem-eth.md` 最后修改于 `910426d7740b4e0619e1a30ddbe3ef35f5fa4212`，Git blob `534f458011827cab9c7d2b3d2f72915dc552a344`。默认分支在线文件和本地镜像、缓存一致，SHA-256 为 `b4ef87b16afeccfd0aaf1b87e9416b50f747cb8b6a2e22c9fed84141aaebccb2`。对该仓按 SYK、subsystem、63 查 issue 和 PR，未找到更改此题的勘误。
* `research-atlas-comparator` 的源定义固定于 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`。对比到 `7ef5dba19eafb45ca622c236980032d7e76ab6a7`，第 63 题及共享 SYK 文件未变。题面评审只验陈述，挑战声明仍有占位，未带入交付。先前题面 `c239c9dc470205da00724fa3d3b5600855714993` 在旧研究单元和 Comparator 副本中仅有链接改写。
* 本仓 `research/syk-strong-subsystem-eth/` 固定于 `411fd04ba45ef1d7f078fe6322e1879fbd144ae1`。复用 `work/selected-subsystem-eth.md` 的式 (1)–(7)，明确非空偶集及高斯方向与半径的独立性，增加期望选集大小版本。单谱可与 `2a42bc063500161827d075c5dac8dc182c114a87` 的 `research/syk-sine2-universality/work/finite-n-foundation.md` 对照。本稿单模常数仅比较本文的两种方法，未纳入旧稿另一路未独立认证的相互作用极化界。
* 复核记录 `research-task/task/research-swarm/lean/review/syk-update.md` 的 SHA-256 为 `04e12d0e4930c26a86086b970d1eaeccbaf30d230bb4e3929a057a4cbdfe7686`，与本仓 `cd9d6fedd62c86d23bf8b3290c4fe60b0cebda4f` 的 `research/syk-subsystem-purity-lean/input/review/syk-update.md` 相同。该次复核未覆盖最大本征值推广或逐列保真度。两项均在本稿另作纸面复核。
* 研究入口 `research-atlas-cache/problem/0063-syk-strong-subsystem-eth/attempt/20261211-exceptional-eigenstate/ATTEMPT.md`。下表固定该目录的源版本。复查至 `b6332332dfecfbf0e615f47268dd46af53b7051a`，入口更新了研究进展和未解条件，所用五篇数学稿与 `source.md` 均无变更。后续的谱序、秩和逆能隙条件没有用作无条件结论。

| 资料 | 提交 | 使用范围 |
| --- | --- | --- |
| `angular.md`、`purity.md` | `72365f2cf9c6253471fa8b079e236e2eae4af1eb` | 任意态方差树、余项、正交旋转、互补分组、真空和系综转移的主证明 |
| `purity.md` 末节 | `4aa1bf58042368b64340adeabb1ae8e98bc13b53` | 追加的式 (26)。前 373 行原样保留 |
| `fidelity.md` | `83f21b5b9617dfdce3a6495ee402bedbb9acf42d` | 逐列正性和保真度。论文式 (9.3) 是由原乘积界优化出的有限式 |
| `ward.md` | `d98ff6315d93abb99650f1baf00e8cfd05d966c9` | 仅取第 111 行六次多项式思路。本稿另加谱基耦合和高斯集中，得到正宇称块空带的超指数概率界。原纯度稿只需和只给趋零 |
| `window.md` | `737d500d8f88a7e12c6e1e66e8efbb66280e73b3` | 式 (11) 的定性结论。第 10 节另用双迹 Wick 配对、固定区间的四次投影和符号算符短证。未声称得到原工作笔记的移动窗或收缩窗一致余项 |
| `ATTEMPT.md`、`source.md` | `7baf7339d7be0af781d3dddcdadfeb3ce634b08e` | 题面、查重和问题边界。此时的 `angular.md` 和 `purity.md` 与上述各自采用版本一致 |

## 本稿证明

两语合用显示公式、标签和参考文献。一般态上界先处理方差受控叶子，再对稍低阈值取次指数并集，最后取阈值极限。第 3 节用球面分部积分同时处理纯度、最大本征值和正则化的顶阶单项式。正则化在取维数上极限后才撤去。对正交群取网时不控制可能变秩的投影。两组各自补齐成正交标架。真空同一交事件达到指数，由有限并集匹配。第 7 节的全谱和空带概率严格分开。第 10 节以固定窗先取大尺寸，再令窗宽趋零，不能从随机下界推固定正系数的趋一概率下界。

对照 [映射](mapping.md)、[文献](comparison.md)、[Lean 说明](lean/README.md) 和 [归属](NOTICE.md)。已完成独立的分章数学复核、中英文互校及有限算例核对。上述工作未构成同行评议或整题认证。

## 形式化快照

已与形式化主笔直接交接，本仓 `research/syk-subsystem-purity-lean/` 的数学定稿固定为 `4d1de96db67f5b2de3bd6b906a8a253f723b0650`，不追踪未提交材料。本版 `lean/` 保留完整 `SYK` 入口、实际 Lake 配置与工具链，正文导入闭包 131 个模块，另有 46 个独立审计模块。只有在本版所得结论对应的编译记录内才作已形式化表述。

* `f00a6e5f13c6030a39d9a12f2cb5d7a4c17bee95` 证明 `Tilt.goodTilt`，消去旧版的一般态倾斜截断假设。`9cb17a8b3713cabf411439d493795e1af835b87b` 无条件证明纯度极值率、真空等率、实际正宇称全谱上率和原闭带的正常数界。`d6c3fda185b823a75b0eddcac291588d0d9bef23` 核准任意自旋实现下的实际偏迹、全部正宇称单位本征向量的量词和单模有限维 Beta 精确律。
* `15e6013c3927174b54add1bd2376f8cfa2f341ac` 给出选集基数依概率受控的插值、选态分位界和四次交叉符号。空选集取零，闭带为空取二。`4d1de96` 的 [单入口查询](lean/SYK/DeliveryAudit.lean) 只导入 `SYK`，有 [20 个完整类型及传递公理输出](lean/record/DeliveryAudit.txt)。上述声明没有对应的 Comparator 验收。原题仍开放。
* [依赖记录](lean/Dependency.md) 来自 `9d322d546792d5120e644d69213115be23f83a67`。逐字核对其中 177 个 Lean 模块、3 个配置及 15 份原始许可，与该版的源摘要一致。另保留 Kitware 许可及 Qatlib 原始 NOTICE。原始说明含包外路径，另写匿名说明。题面和共享定义沿用私阅权限，不能根据移植代码的许可推定整包可向外分发。
* 记录固定为 `ea19aa576e2ff05208a429976b9283c427ab7a24`。该提交补入主入口的 [原始构建日志](lean/record/Delivery.log) 和三张索引，修正 11 份早期摘录中误拼入的相邻模块续行。本版采用修正后的 46 份摘录，正文源码、查询源码和 `DeliveryAudit.txt` 与 `4d1de96` 逐字一致。主入口日志 SHA-256 为 `3ce6461ae075e86f36ee1ed87402d5d8f22cab19a6816bbd54b3d1269fb74c25`，20 项记录 SHA-256 为 `71f1372d0d8feb50110872451255090947fd918cf4e0c4ba9b93037c09c5723d`。历史构建有风格和弃用提示，单入口成功。该记录与本次静态比对分开。后续说明 `9f7d99ce18a5b4b96037dca8716419b598c7f35f` 的双语证明与交付记录已对照，球面多项式测试、代用列截断及四阶方差差异已写入映射。`56774cb80f8f69491c4f531716819a510a673f38` 仍未改变上述证明源码和审计记录。
* 纸面部分包括多模式最大本征值和最高次单项式指数、同一标架三事件的交与并、式 (8.1) 及超指数带内质量界、有限式直接换成期望基数的推广、第 9 节和第 10 节。Lean 用有序复词、有限基列表及两份态的单侧界完成纯度证明，不能据此称正文极分解等各步全部逐式通过。

本次仅变更 `tex/discussion.tex` 和 `tex/significance.tex` 两份 TeX 源文件。第 11 节补上选集大小的依概率控制与截断证明。前十节、文献、入口、版式及定理编号保持原样。四份文档均用单文档锁和本机配置编译，中文论文 24 页、英文论文 26 页，两份说明各 2 页。304 组双语段落、83 个编号标签和 19 条引文相符。本次长稿只核日志、缺字、溢出、引文和文字差异。上一版已核过独立 TeX Live 的 `amsthm` 分支，本版保留该分支，解压回读时只运行静态校验。未启动 Lean、内核重放或 Comparator。

## 首版追溯

首版正文 `0fcb568477a3e6d127d1c250d8d1243512d78c7b`，核验范围固定至 `bab1c048a1a110d39fe6200e9124bb35f299b441`，归档树 `9e5e3e1ead9d6b02907d53e7ee94ccad4d9f7b18`，私阅包提交 `fdd2fd9284cf11d3bb0e692b3387b42158b44e2a`。旧清单的 SHA-256 为 `81b4d59932bfeac5223ff7193f45b251531ae5609953956f5d89cf04b675ad10`，旧包的 SHA-256 为 `eb0892703c94017c4ecf472a4e0291ab117c62d84bd7bf793e3a33bd5ae422c4`。旧稿和当时的较弱证明范围仍可从该提交独立取回，以下命令不覆盖当前交付。

```sh
mkdir -p tmp
git -C ../.. show fdd2fd9284cf11d3bb0e692b3387b42158b44e2a:sidecar/subsystem-purity/output/subsystem-purity.zip > tmp/first-review.zip
shasum -a 256 tmp/first-review.zip
```

## 单语入口

四份 PDF 各自单语。源文件合写，宏 `\Bi{中文}{English}` 在 `tex/style.tex` 由 `\ifChinese` 选择首个或第二个实参。两种语文共享显示公式、标签和文献。分离时应由指定入口处理嵌套实参，保留 `tex/style.tex` 的中英文定理环境、标题、页眉、PDF 语言和字体分支。中文稿的学者姓名、术语与原文文献照录。

| 文种 | 入口 | 语言、文种与内容 | 交付 PDF |
| --- | --- | --- | --- |
| 中文论文 | `tex/paper-zh.tex` | `\Chinesetrue`、`\Brieffalse`、`\input{paper}` | `output/pdf/paper-zh.pdf` |
| 英文论文 | `tex/paper-en.tex` | `\Chinesefalse`、`\Brieffalse`、`\input{paper}` | `output/pdf/paper-en.pdf` |
| 中文重要性说明 | `tex/significance-zh.tex` | `\Chinesetrue`、`\Brieftrue`、`\input{significance}` | `output/pdf/significance-zh.pdf` |
| 英文重要性说明 | `tex/significance-en.tex` | `\Chinesefalse`、`\Brieftrue`、`\input{significance}` | `output/pdf/significance-en.pdf` |

## 恢复

以下从本目录执行。每次只排一份 TeX 文档。这个前缀只属于共享工作区，不写入审阅稿。

```sh
root=$(cd ../../../.. && pwd)
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
mkdir -p tmp/local
printf '%s\n' '\usepackage{yurie-thm}' > tmp/local/majorana-theorem-local.tex
export TEXINPUTS="$PWD/tmp/local:"
for doc in paper-en paper-zh significance-en significance-zh
do
    /usr/bin/lockf -k "$root/research-task/.state/lock/tex.lock" /usr/bin/nice -n 12 latexmk -halt-on-error -file-line-error -interaction=nonstopmode "tex/$doc.tex" || exit 1
done
uv run --no-project python -B script/check.py --compiled
```

匿名审阅目录由本目录的 Git 树导出，`.gitattributes` 排除本页、仓内辅助规则和外层私阅包。除明确列入清单的历史证明日志外，不要打包构建日志、SyncTeX、临时目录或版本历史。以下命令创建一个新的本地副本。

```sh
mkdir -p tmp
review=$(mktemp -d ./tmp/review.XXXXXX)
git -C ../.. archive HEAD:sidecar/subsystem-purity | tar -xf - -C "$review"
uv run --no-project python -B "$review/script/check.py"
```

## 本版匿名副本

[更新后的匿名包](output/subsystem-purity.zip) 由 `afcfea9a07b2515d462a1aa7eaca868ea8e0a00f` 的本目录 Git 树生成，含 281 个清单项目和清单本身。ZIP 的 SHA-256 为 `918bd0fb8a84290aef37c8bdcd3ca964db4945cc2e32df51577274ed3c494409`，内部清单为 `af3246d3e95d5f6e737640176c1382f834334429d4852888e165e2fa7b06bbfc`。已检查包内路径、时间戳、无注释、无软链接、原始日志与来源摘要，且在解压副本中通过离线校验。内层不带交接页、版本历史、机器配置、外层 ZIP 或个人信息，原有学术引用和上游版权署名保留。

```sh
mkdir -p tmp
TZ=UTC git -C ../.. archive --format=zip --prefix=subsystem-purity/ \
    --mtime=2026-12-12T00:00:00Z \
    afcfea9a07b2515d462a1aa7eaca868ea8e0a00f:sidecar/subsystem-purity > tmp/subsystem-purity.zip
shasum -a 256 tmp/subsystem-purity.zip
```

固定归档时间与首版相同，其他版本的 Git 或压缩库可能改变外层摘要。源码授权和原始证据按字节保留，`lean/license/Lean` 的末空行和 `lean/record/Delivery.log` 中三处行末空格均与上游原件相同。复现时以包内清单为准。
