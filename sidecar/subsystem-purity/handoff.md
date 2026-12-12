# 私阅交接

本页只作仓内续接，不在匿名清单中。交付入口为 [README](README.md)。可直接解开[独立匿名私阅包](output/subsystem-purity.zip)，从内附的 `README.md` 开始。稿件、译文、证据及上游归属均集中于本目录。只在本目录做路径提交，保留原同步机制。尚未公开、推送、上传或投稿，待审阅。

## 固定来源

以下相对路径以 Research 工作区为根。控制面 `research-task/problem/syk-eth-63/` 的历史评估是对旧批次的评价，不当作证明。所查登记目录最近变更 `80b349390de2c480860d01aba823b4a89a38a2a8`。

* 官方作者仓 `chimingchang/theoretical-physics-research-atlas` 的默认分支为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。`research/problems/63-syk-strong-subsystem-eth.md` 最后修改于 `910426d7740b4e0619e1a30ddbe3ef35f5fa4212`，Git blob `534f458011827cab9c7d2b3d2f72915dc552a344`。默认分支在线文件和本地镜像、缓存一致，SHA-256 为 `b4ef87b16afeccfd0aaf1b87e9416b50f747cb8b6a2e22c9fed84141aaebccb2`。对该仓按 SYK、subsystem、63 查 issue 和 PR，未找到更改此题的勘误。
* `research-atlas-comparator` 的源定义固定于 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`。对比到 `7ef5dba19eafb45ca622c236980032d7e76ab6a7`，第 63 题及共享 SYK 文件未变。题面评审只验陈述，挑战声明仍有占位，未带入交付。先前题面 `c239c9dc470205da00724fa3d3b5600855714993` 在旧研究单元和 Comparator 副本中仅有链接改写。
* 本仓 `research/syk-strong-subsystem-eth/` 固定于 `411fd04ba45ef1d7f078fe6322e1879fbd144ae1`。复用 `work/selected-subsystem-eth.md` 的式 (1)–(7)，明确非空偶集及高斯方向与半径的独立性，增加期望选集大小版本。单谱可与 `2a42bc063500161827d075c5dac8dc182c114a87` 的 `research/syk-sine2-universality/work/finite-n-foundation.md` 对照。本稿单模常数仅比较本文的两种方法，未纳入旧稿另一路未独立认证的相互作用极化界。
* 复核记录 `research-discussion/zoo/lean/review/syk-update.md` 的 SHA-256 为 `04e12d0e4930c26a86086b970d1eaeccbaf30d230bb4e3929a057a4cbdfe7686`，与本仓 `cd9d6fedd62c86d23bf8b3290c4fe60b0cebda4f` 的 `research/syk-subsystem-purity-lean/input/review/syk-update.md` 相同。该次复核未覆盖最大本征值推广或逐列保真度。两项均在本稿另作纸面复核。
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

本仓 `research/syk-subsystem-purity-lean/` 在 `287c3577424d8fbd22578b6fb9a7fb5898b0a9c7` 给出原式 (6) 的实际系综定理。`60b101ad4193d1f0b5f6225ff5a956ff86f2f219` 给出全谱转移及全带条件推论。`bbf0bda6528a7bfc5fa15697f447905ef6b28359` 给出单模式锐率、真空下界和有限样本全谱与全带推论。`c512fe32c8b2ad64b92669c3542cd4300d0afe78` 包括全体本征球面事件的可测性与由矩估计推出空带消失的条件引理。`d186288d25910927f80cfaedc657e036e201b588` 已接入任意固定模式数的真空纯度下界。`d2881f39b2c9a13492e9e23546213847905a893d` 覆盖二阶迹的均方与四、六阶期望。`0b2ddb442874361c267fd217415240336ee38740` 给出单次测量的扰动和均值关系。`425334c370f3b5e339039da7719b18af284257cd` 含四阶迹方差、空带概率趋零、多模式保留角度上确界的有限界和单模式无条件正常数全带上界。`31686a1683fc40f7f8a768055115501432d85a0d` 把纯度上界归约到 `GoodTilt m`，实际二次观测量的分裂已编译。采用 `bab1c048a1a110d39fe6200e9124bb35f299b441` 的 `output/` 和 `work/audit/`，新增球面正收缩二次型的残差估计。119 个源码模块是二十三个已存档目标的本地导入闭包，附 286 条公理输出。Lake 配置去掉不用的入口和库，其余锁文件、源码与历史输出按字节保留。多模式三个观测量的交事件、整组标架的倾斜集中和超指数带内质量估计均未计为 Lean 成果。要续接时先查正式提交和实际输出，不能把 `draft/` 中已写出的目标当作完成。

正文定稿于 `0fcb568477a3e6d127d1c250d8d1243512d78c7b`。四份入口在本机默认配置及独立 TeX Live 副本中均已实际编译。300 组双语片段、83 个编号标签和 19 条引文已核对。长稿只核日志、缺字、溢出、引文与双语一致性。独立副本不加载用户 TeX 树，使用 amsthm 回退。未启动 Lean 编译或内核重放。追加了上游 Qatlib 原始 NOTICE 和 Kitware 源许可。私有定义可在此私阅本内独立读取。公开前需确认署名、题面及解答对外许可范围。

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
    /usr/bin/lockf -k "$root/research-discussion/zoo/resource/tex.lock" /usr/bin/nice -n 12 latexmk -halt-on-error -file-line-error -interaction=nonstopmode "tex/$doc.tex" || exit 1
done
uv run --no-project python -B script/check.py --compiled
```

匿名审阅目录由本目录的 Git 树导出，`.gitattributes` 排除本页、仓内辅助规则和外层私阅包。不要打包工作区的编译日志、SyncTeX、临时目录或版本历史。以下命令创建一个新的本地副本。

```sh
mkdir -p tmp
review=$(mktemp -d ./tmp/review.XXXXXX)
git -C ../.. archive HEAD:sidecar/subsystem-purity | tar -xf - -C "$review"
uv run --no-project python -B "$review/script/check.py"
```

## 匿名副本

私阅包只取 `9e5e3e1ead9d6b02907d53e7ee94ccad4d9f7b18` 的本目录 Git 树，含 185 个清单项目和清单本身。已核对 ZIP 目录、时间戳、无注释及逐文件内容，并从解压后的副本运行校验。四份 PDF 和 TeX 与正文定稿一致。该 ZIP 的 SHA-256 为 `eb0892703c94017c4ecf472a4e0291ab117c62d84bd7bf793e3a33bd5ae422c4`，本机可如下复现。其他版本的 Git 或压缩库可能改变外层二进制摘要，内层文件仍按清单校验。

```sh
mkdir -p tmp
TZ=UTC git -C ../.. archive --format=zip --prefix=subsystem-purity/ \
    --mtime=2026-12-12T00:00:00Z \
    9e5e3e1ead9d6b02907d53e7ee94ccad4d9f7b18:sidecar/subsystem-purity > tmp/subsystem-purity.zip
shasum -a 256 tmp/subsystem-purity.zip
```

此后若改稿，应重新校验四份 PDF 及清单，再从所选提交的子树更新私阅包和本页。单凭编译记录仍不能声称整题已验收。
