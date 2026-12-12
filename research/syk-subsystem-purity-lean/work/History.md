# 验收历程

本页按当时时点保留阶段条件、构建状态和行数口径。最后的交付范围见 [当前结果](STATE.md)，各模块行数及查询以 [审计](Audit.md) 的最终分类为准。早期尚待证明的条件已在后续记录中逐一解决。各时间均为 UTC。

2026-12-12 03:24 UTC。已按本仓 alpha 模板初始化，已核对原稿版本、模型、纯度率和全带目标。Atlas 的两个原样模块已用共享缓存增量构建成功（2.1 秒及 1.8 秒）。新增自写 Lean 0 行。完整目标见 [入口](../ENTRY.md)。

## 边界

* 任意态纯度最优速率、真实全谱并集、空带控制和旧选态必须各自核验。
* 不用实数的 `log 0 = 0` 解释零概率的指数率，优先使用最终指数不等式。
* 只将已通过构建并检查传递公理的结果列为交付。

## 首次独立引理验收

2026-12-12 03:46 UTC，启动约 25 分钟。已建立 [上游记录](Upstream.md) 和 [独立恢复说明](../output/README.md)。核到原稿仓 `e260dd4`，两篇主稿相对 `4aa1bf5` 未变。codex1 周余额 03:40 读数 58%，为账号共享量。

* [两份态](../output/SYK/TwoCopy.lean) 与系数、相位、误差和有序词共 619 行自写。已构建 5 个模块及审计模块，实际 [11 项签名和公理](audit/TwoCopy.txt) 仅见 `propext`、`Classical.choice`、`Quot.sound`。原日志为 `1797046931189417000` 的 TwoCopyAudit 节选，同一 Lake 命令中其他模块当时有错误。
* 纯度稿 (23) 在任意两个混态、两组 Hermitian 反对易对合、实权下成立。`twoCopy_raw_weighted_le` 还允许每列平方是非负标量乘单位、同一份中各列不正交、零列，取偶次复系数乘积的实部。对全部权同时取相反数后平均，奇项精确消去。`amplification_stable` 给 (24) 的显式误差 $2^{2m}δ(2+δ)$，要求两个复系数分别距目标实系数至多 $δ$。此步未断言 Haar 倾斜下该误差必趋零。
* 随机选集转移、精确支撑数和极限、指数率与 Haar 概率共 599 行自写，已分别增量编译。待组合审计。另有多个在研模块，按后续条目更新。暂未证明完整任意态上界及无条件全带推论。

## 模型及谱

2026-12-12 04:02 UTC。03:50 起按 Owner 的降优先指令停发大批与整套重放，发生指令切换时已启动的批次 `1797047393971769000` 自然结束。子代理不再提交编译。此后主端只用入口所列单队列验收必要目标。本地周余额最后的共享读数为 03:55 的 46%。

* [模型](Majorana.md)、[边际](Marginal.md)、[谱](Spectrum.md) 已通过独立增量编译，包括 `ae_simple_spinCount`、`measurable_worstDefect`、`allStates_eq_iUnion_orderedStates`、`orderedStates_image_of_intertwine`。这些结论同时保留闭带端点、重根时整条单位球面、谱序和正宇称。首轮公理记录见 [Majorana](../draft/MajoranaAudit.log) 和 [谱基础](../draft/Spectrum/audit.txt)。更高层审计另计。
* [选集和速率转移](audit/Transfer.txt) 的 17 项公理检查通过。单样本的系数尾界是 `selected_finite_tail` 的显式前提。此步已把“逐个固定旋转几乎处处”接到 Tonelli，不要求统一零测集。
* [双组替换](TwoCopy.md) 关联的新增审计见 [单步](audit/ReplacementAudit.txt)、[整组](audit/AtlasReplacementAudit.txt) 和 [残差](audit/ResidualAudit.txt)。局部有序复词测试足以推出纯度上界，仍需证明测试同时成立的高概率事件。正文量为 1,129 行，含首批 619 行。
* 正宇称模型自写 780 行，边际 555 行，谱部分已过自写 865 行，另有 TauCeti 高斯递推 525 行及谱上游 556 行。具体模块和重核范围以分支记录为准。各审计仅说明其打印过的声明。

## 旋转核验

2026-12-12 04:13 UTC。[四阶外幂与保律](Rotation.md) 的 `+SYK.RotationAudit` 短验收成功。正文 1,100 行，含 Qatlib 原样 18 行。[21 项完整类型及实际公理](audit/RotationAudit.txt) 仅列标准三项。原稿尚未解决的测量、残差与空带环节另核。选态的 [转移说明](Orbit.md) 与双语证明稿（[中](Proof.zh.md)、[英](Proof.en.md)）已写，纸面内容不直接计入 Lean 结论。后续提交至 `6efcf5b` 未改变既有角度稿或纯度稿。04:04 只读查询 codex1 周余量 98%，已发生共享额度重置。

## 选态定理

2026-12-12 04:25 UTC，启动约 64 分钟。[选态稿的式 (4)、(6) 与次指数极限](Selected.md) 已在真实模型上独立通过。执行 `+SYK.SelectedAudit`，退出码 0。[13 项签名及公理实录](audit/SelectedAudit.txt) 仅列标准三项。没有使用额外假设或 Challenge。该定理与 Atlas 完整目标不同，无对应 Comparator 锁定声明。

* 本批新增已验正文 666 行，包括 ParsevalLift、ParsevalFrame、Purity、Orbit、Selected，另有 46 行审计。合并依赖后本次入口涉及本包 48 个模块，保守计自写 5,805 行、改编混合文件 376 行、外部 798 行、Atlas 120 行及审计 46 行。保守计数把存在整块移植的混合文件全部排出自写量。行数包含说明及空行。
* [依赖统计](../draft/ledger.py) 不运行编译。它对新于目标文件的源码按待核处理，可能包含只改过文件时间而被 Lake 正常复用的模块。实际通过范围按构建日志和各审计实录。最近三个终端目标 Orbit、Selected、SelectedAudit 的增量耗时分别为 3.0、2.1、1.3 秒，排队时间未计作编译。
* 接续主线先验全谱转移与含零概率的扩充实数上极限，再验真空下界、空带控制和一般上界。后续新增稿在单独验收前均不算结论。时间戳使用 UTC，消耗不按共享账号读数归属。

## 全谱及全带转移

2026-12-12 04:28 UTC。[条件、量词与映射](Consequence.md)。`+SYK.ConsequenceAudit` 退出 0。新增 LogSpectrum 和 Consequence 共 184 行正文及 50 行审计，分别增量 2.9、2.1、1.3 秒。[14 项实际签名及公理](audit/ConsequenceAudit.txt) 仅列标准三项。无条件的有限全谱上界是 $2^{n-1}$ 乘以任意态的最坏 Haar 概率。全谱指数结论仍需 Haar 上界，全带还需空带趋零，任意态锐率还需匹配下界。扩充实数上极限保留零概率。最新共享 codex1 周余量采样 04:21 为 90%。

## 组合稿续接

04:30 UTC 起将未核验分支另存 `draft/`。在本单元根以 `uv run --no-project draft/ledger.py 目标名` 只读列依赖，`uv run --no-project draft/place.py prepare 目标名` 将目标与未在构建路径内的本地依赖放回 `output/`，同时调整工作稿的文件链接。这两个命令均不编译。不要一次重放整套。需要验证时按 [入口](../ENTRY.md) 当前政策给一项实际命令加前缀。验收后用 `uv run --no-project draft/record.py 目标名` 提取已有日志。若某文件留待后续，用 `uv run --no-project draft/place.py shelve 模块名` 逐个放回草稿。文件移动保持源码，按原路径和新路径共同限域提交。

* 真空 [代数](Vacuum.md)、[球面](Sphere.md)、[下界](Pair.md) 与 [空带](EmptyBand.md) 是与一般上界独立的链。单模亦可独立验收。
* 一般上界依次见 [矩](Moment.md)、[倾斜](Tilt.md)、[旋转](Rotation.md)、[系数](Parseval.md)、[两份态](TwoCopy.md) 和 [小矩阵](Block.md)。最终合成草案为 `SYK.Result`，审计为 `SYK.ResultAudit`。其入口与中间模块的状态分别记录。现阶段只做了静态导入图检查，写出声明并不等于实编通过。
* 源码中关于编译时间和统计的分支附记均是各该时间的截面。后续核验取本页按时间排序的最新记录。已编的 PairFrame 147 行在球面 Beta 文件开放接口后还需随下界入口复核。

04:35 UTC。[模块索引](Module.md) 记录同一证明中短稿合并后的路径。新旧名称据此对照。原稿仓核到 `7baf7339`，相对 `4aa1bf58` 两篇主稿均无新修改。04:32 只读查询 codex1 周余额 85%。

04:38 UTC。[单模上界](Sphere.md) 的 `+SYK.SphereOneAudit` 通过，新增已验正文 290 行及查询 24 行，[实录](audit/SphereOneAudit.txt) 8 项。真空二点函数所在 Vacuum 255 行也已增量通过，真空链公理待后续整合。依赖统计现同时读取成功单目标日志，避免将 Lake 按相同哈希复用的已核文件误列为待验。

## 单模两侧匹配

04:38 UTC。`+SYK.PairOneAudit` 退出 0，[7 项签名和公理](audit/PairOneAudit.txt) 仅列标准三项。连同真空基础，新增实编正文 537 行及查询 22 行，另重核 PairFrame。真空投影、空占据基向量和四分之一转动均在题面坐标中构造。

* `one_mode_haar_rate` 无额外条件，对每个 $1<r<2$ 同时给最终正性和最坏角度率 $\frac12\log(2-r)$。
* `one_mode_spectrum_finite` 无额外条件，对任意 Atlas 尺寸及 $1\le r<2$ 给全谱上界 $[2(2-r)]^{n-1}$。
* `one_mode_band_finite` 对 $0\le u<1$ 给原全带超阈概率上界 $\Pr(\text{空带})+[2(1-u^2)]^{n-1}$。因此 `one_mode_band_of_empty` 只需要空带消失，阈值为 $\sqrt{1/2}+\varepsilon$。一般 $m$ 不能由此直接推出。

04:41 UTC。`+SYK.EmptyBandAudit` 退出 0，通过 238 行空带多项式归约及 140 行查询。实编 MarginalAudit 3.8 秒、EmptyBand 4.2 秒、EmptyBandAudit 1.1 秒。按 [边际及全带](audit/MarginalAudit.txt) 的 53 项和 [谱矩归约](audit/EmptyBandAudit.txt) 的 7 项实录，传递公理均仅标准三项。尤其 `measurable_worstDefect` 对所有 $m,n$ 成立。由二、四、六阶矩假设已推出空带趋零。模型中的这些矩假设另验。

## 固定模式真空下界

04:43 UTC。`+SYK.VacuumLimitAudit` 退出 0，包括 [真空](audit/VacuumAudit.txt) 17 项、[逐对事件](audit/PairAudit.txt) 12 项、[极限](audit/VacuumLimitAudit.txt) 3 项，传递公理均仅标准三项。新增通过的正文 818 行及查询 96 行。VacuumPair、Pair、PairVacuum、VacuumLimit 的增量时间分别为 2.4、3.8、1.7、4.1 秒。

* 对固定 $m\ge1$、$1<r<2^m$、$\eta>0$，充分大 $n$ 时，题面全零正宇称真空的严格超阈概率至少为 $\exp(2n[(m/2)\log(2-r^{1/m})-\eta])$。此为无条件的 `vacuum_lower`。态不依赖于标架或能谱。
* `haar_lower` 提供 `HaarLower`。闭合 (2) 和给出真空的同一精确极限仍要 `HaarUpper`。双语证明稿已同步代码的有限损失 $2^m4m^2\xi$ 及每对条件概率下界。
* 计数细分调整。早期的 5,805 行选态正文中含 Prefix 整个文件 127 行，其中一个偏迹证明有 OpenAI 移植。为方便核对，将整文件单列后，选态入口是纯自写 5,678 行、混合改编 503 行、上游 798 行、Atlas 120 行及 46 行审计。GaussianTrace 和 TiltStein 亦归入混合改编。此调整不改变证明或总行数。

04:44 UTC。`+SYK.EmptyBandSecondAudit` 退出 0。GaussianTrace 200 行为含上游适配的混合文件，EmptyBandSecond 自写 45 行，查询 14 行，增量 3.6、1.8、1.6 秒。模型中 $N>8$ 的归一化二阶迹满足 $\mathbb E(\tau H^2-1)^2=2/\binom{N}{4}$。[4 项实录](audit/EmptyBandSecondAudit.txt) 仅标准三项。GaussianTrace 有未用节变量和战术风格提示。

04:45 UTC。`+SYK.QuarticAudit` 退出 0，QuarticMoment 545 行正文及查询 30 行，增量 2.4、1.5 秒。[11 项实录](audit/QuarticAudit.txt) 仅列标准三项。$N>8$ 时验证了四阶矩的交叉项精确公式、$3-32/N\le\mathbb E\tau H^4\le3$ 和 $\mathbb E\tau H^6\le15$，以及所有非负整数阶的可积性。交叉符号用正宇称四次对合的对易性定义。未将符号的交集奇偶公式计为本批结论。保留未用节变量、简化参数和旧引理名提示，无占位。

04:46 UTC。`+SYK.MomentMeasurementAudit` 退出 0。MomentMeasurement 312 行及查询 20 行，增量 4.1、0.975 秒。[7 项实录](audit/MomentMeasurementAudit.txt) 仅标准三项。一般有序 C* 代数中，$Q=Q^*$、$\|Q\|^2\le1/2$ 下，单个正平方根算符的对易子系数为 $3/4$，非选择性测量扰动系数为 $3/2$。矩阵上还给出归一化后态和均值方差关系。仅有未用节变量提示。

## 空带与单模全带

04:49 UTC。通过 `+SYK.BandFiniteAudit`。新增已验正文 698 行，含 TraceVariance、EmptyBandFourth、EmptyBandLimit、BandFinite，增量分别为 4.5、1.9、1.6、2.1 秒。另有 51 行审计，[14 项](audit/EmptyBandLimitAudit.txt) 和 [3 项](audit/BandFiniteAudit.txt) 只列标准三项。TraceVariance 有未用节变量提示。

* [空带概率趋零和四阶方差](EmptyBand.md) 已在实际耦合律证明。单模全带阈值 $\sqrt{1/2}+\varepsilon$ 无额外假设。任意 $m$ 的无条件有限界由 `syk_band_finite` 给出，含显式角度上确界。
* 余下主线已缩至 `HaarUpper m`。一旦对所有固定 $m\ge1$ 证明该上界，可直接用实际空带与真空结果闭合 (2)、(25)、(1)。这三条仍区别于 Atlas 趋零目标。

## 一般态的测量归约

04:52 UTC。`+SYK.MomentQuadraticAudit` 退出 0。MomentCommutator 及 MomentUpper 共 775 行正文，增量 3.8、4.2 秒，另有 82 行查询。[分析 22 项](audit/MomentAudit.txt)、[测量 7 项](audit/MomentMeasurementAudit.txt) 和 [二次族 11 项](audit/MomentQuadraticAudit.txt) 传递公理均只见标准三项。见 [方差归约](Moment.md)。

* `SYK.Quadratic.good_iff_upper` 把全矩阵 Frobenius 实现还原为 $\sum_{a<b}B_{ab}^2\le1$ 下的原二次算子方差约束 $N^{-1/8}$。`purity_split` 在 $N^{1/4}\ge48$ 下证明同一分裂适用于所有标架。有限前缀不参与极限。
* `uniform_purity_tail_of_good_tilt` 已将全部混态上界归约至 `GoodTilt m`。此条件要求对每个 $c,\varepsilon,\delta>0$，当 $n$ 足够大时，上述低方差类中的每个态在权重 $D^{cN}$ 归一化后的概率律下均满足 $\Pr\{D>\max(1,4c/(1+2c))^m+\varepsilon\}\le\delta$。条件的证明仍需单列估计、双列余项、替换与有限覆盖。MomentUpper 有战术风格提示。

04:53 UTC。`+SYK.TiltAudit` 退出 0。[20 项实录](audit/TiltAudit.txt) 均只列标准三项。增量 TiltStein 301 行混合改编文件 2.7 秒，Tilt 391 行 3.9 秒，TiltTransport 389 行 5.0 秒及查询 46 行 1.5 秒。有未用节变量和战术风格提示。球面分部积分在任意正交不变的单位球面随机向量上成立，正收缩二次型的倾斜残差二阶矩方向界常数为 $(16+4(N+1-d))(1+k)/N$，这里 $d$ 是自由球面底空间的实维数、$k=2c$。接到实际 Majorana 列的步骤单独验收。

04:55 UTC。`+SYK.AdaptiveAudit` 退出 0。AdaptiveTest、AdaptiveCover、ResidualCover 合计 563 行，增量 3.2、1.7、4.7 秒。查询 20 行，增量 2.3 秒。[实录](audit/AdaptiveAudit.txt) 含 8 个类型与 7 次公理查询，仅标准三项。固定残差测试在紧小矩阵列表上可同时成立时，`uniform_residual_frames_of_cover` 给逐样本见证。无需可测对角化器。再由 `uniform_tilted_cutoff_of_residual_frames` 得到倾斜截断。固定测试概率、真实小矩阵及右作用仍另验。

04:58 UTC。[实际混态的单列倾斜界](Tilt.md) 通过 `+SYK.TiltBoundAudit`，新增验收 RotationForm、ParsevalForm、TiltColumn、TiltBound 正文 925 行，增量 3.7、1.0、5.3、6.1 秒，查询 46 行 1.5 秒。[20 项类型与传递公理](audit/TiltBoundAudit.txt) 仅标准三项。部分战术有简化提示。

* `column_fibre` 对每个原始标架与每个冻结列位置，定位维数 $2n-2m+1$、秩至多 $2^{2m-2}$ 的正收缩二次型。未作低方差假设。
* `column_operator_tail` 适用于不依赖自由列、超阈事件可测且平方 Hilbert–Schmidt 范数至多 $B_2$ 的算子。对 $c\ge0,\delta>0$，倾斜概率上界为 $(16+8m)(1+2c) B_2/(2n\delta^2)$。后续仍需用低方差证双列余项的平方范数界，并实例化所有替换测试。

04:58 UTC。`+SYK.BlockAudit` 退出 0，含 [9 项签名与公理](audit/BlockAudit.txt)，仅标准三项。新增自写 SmallPair 247 行、查询 34 行、TauCeti 448 行。上游三个文件增量 3.1、1.9、3.1 秒，本地 1.9、1.1 秒。[两组标架](Block.md) 的斜零块与对称压缩对角化已通过。`paired_basis` 不假设两个算子对易。随后得到小矩阵对的有限基列表。

05:01 UTC。`+SYK.ParsevalChangeAudit` 退出 0。新增正文 ParsevalPair 300 行和 PrefixChange 152 行，分别 1.6、1.5 秒。两份查询 60 行，[局部纯度](audit/ParsevalAudit.txt) 22 个类型、20 项公理，[标架变化](audit/ParsevalChangeAudit.txt) 3 个类型、3 项公理，均只见标准三项。任意局部正交变换的纯度不变性和单、双收缩的迹恒等式已通过。ParsevalPair 有未用节变量及战术风格提示。

05:02 UTC。`+SYK.RotationResidualAudit` 退出 0。新增 RotationBivector、RotationResidualOperator、RotationGradient、RotationOrdered 共 1,198 行，增量分别为 6.9、2.7、1.7、1.1 秒，另有 84 行查询。[交替形式](audit/RotationFormAudit.txt) 5 项、[余项与置换](audit/RotationResidualAudit.txt) 24 项传递公理仅标准三项。部分文件有未用节变量及简化提示。对低方差态及 $k$ 个偶数个冻结方向，在含该组方向的正交族中余项平方和至多 $2N\delta_N+2k$。投影外的两项按行和列分别处理。已传至同一固定基的算子尾界，并证明换序后的符号和二次响应恒等式。

05:04 UTC。核验两个交汇点。

* `+SYK.ParsevalRotationAudit` 退出 0。ParsevalRotation 及 ParsevalGradient 共 537 行，增量 6.7、1.4 秒，查询 26 行 2.3 秒。[12 个类型、10 次传递公理](audit/ParsevalRotationAudit.txt) 仅列标准三项。小矩阵的协变及重复列为零的带序收缩已接至标架梯度。部分节变量和战术有提示。
* `+SYK.TiltPairAudit` 退出 0。ColumnSurrogate、SurrogateTest 和 TiltPairTail 共 939 行，增量 1.3、1.8、1.7 秒，查询 28 行 0.952 秒。[11 项实录](audit/TiltPairAudit.txt) 仅标准三项。验证了实际标架上低方差条件下的双列残差尾界和 $L$ 的符号。测试的最终并集以及两份态组合仍待主端验收。

## 无条件上界

05:05 UTC。`+SYK.GoodTiltAudit` 退出 0。新增 FixedProbeTail、GoodTilt 正文 589 行，增量 1.9、2.1 秒，另有 73 行查询。[小矩阵接合](audit/BlockDataAudit.txt) 12 项、[倾斜与混态](audit/GoodTiltAudit.txt) 11 项传递公理均只列标准三项。少量战术风格提示见本地日志。

`SYK.Tilt.goodTilt` 现已证明，前提仅为正整数模式数。`SYK.Tilt.haar_purity_upper` 对 $m\ge1$、$1<r<2^m$、$\eta>0$，在所有充分大 $n$ 同时量化所有密度矩阵，给 $\exp(2n[(m/2)\log(2-r^{1/m})+\eta])$ 的概率上界。没有低方差或未知极限前提。局部两组与小矩阵传递代码见 [GoodTilt](../output/SYK/GoodTilt.lean)。

## 主定理验收

2026-12-12 05:05 UTC，启动约 104 分钟。`+SYK.ResultAudit` 在原工作目录用单锁、nice 12、单线程增量执行，退出 0。新增 Result 66 行正文 1.1 秒，查询 25 行 0.898 秒。[最终 6 个完整类型和传递公理](audit/ResultAudit.txt) 逐条核对通过，仅 `propext`、`Classical.choice`、`Quot.sound`。该次入口与已验选态取本地依赖并集，共 117 个模块，保守纯自写 18,110 行、混合改编 1,279 行、外部 1,835 行、原 Atlas 120 行、这两个入口查询 71 行。均含说明与空行，已扣除重复依赖。仍按低优先级政策，不作整套重放。

* [Result](../output/SYK/Result.lean) 的 `haar_purity_extremum` 和 `vacuum_purity_rate` 分别给任意混态的最坏严格尾率与正宇称全零真空的相同极限，含最终正性。每个正整数 $m$、每个 $1<r<2^m$ 均无其他假设。
* `syk_full_spectrum_rate` 和 `syk_full_spectrum_purity` 依次给全谱的最终指数上界、扩充对数的上极限。`syk_central_band_bound` 在原题耦合律与 `worstDefect` 上给 (1)，包括空带罚二和闭带全部单位本征态。`syk_central_band_constant` 直接给出常数严格位于零与一之间。
* 这不是 Atlas 完整趋零命题，不与 Challenge 作 Comparator 同题比较。实际构建没有导入 Challenge。独立选态结果、无条件上界、真空和空带等各阶段按上列日志分别核。

## 直接矩阵表述及有限维加强

05:12 UTC。三个直接接口增量目标均退出 0，下面各组公理检查仅含标准三项。

* `+SYK.PhysicalAudit` 通过，正文 102 行 2.4 秒、审计 20 行 0.967 秒。[6 项实录](audit/PhysicalAudit.txt) 包含 `haar_purity_trace_limit` 和 `syk_full_spectrum_sup`。前者对每个标架的任意酉实现都成立，且已证实现存在。直接显示正矩阵迹一的态空间与逐尺寸上确界。实际实现的纯度等于先宇称平均、再酉共轭和偏迹的矩阵平方迹乘 $2^m$，不假设实现随标架可测。后者展开所有单位正宇称本征向量及首子系统的 `marginal`，验证 (25) 的上确界表述。
* `+SYK.PairBetaAudit` 通过，新增正文 409 行，增量分别为 1.7、1.9、1.4、1.6 秒。新增审计 71 行，[球面](audit/SphereAudit.txt)、[单模极大](audit/VacuumMaximumAudit.txt) 和 [Beta 精确律](audit/PairBetaAudit.txt) 共 22 项。对每个 $n\ge1$ 和每个实阈值，单模的有限尺寸上确界由全零真空达到。$n\ge2$ 时等于 $\mathrm{Beta}(1/2,n-1)$ 在 $(r-1,\infty)$ 的质量。多模只断言真空达到相同指数。
* `+SYK.SimpleAudit` 通过，新增 SimpleSelection 89 行 1.2 秒、查询 116 行 1.0 秒。[谱基础](audit/SpectrumAudit.txt) 及 [实际能量表](audit/SimpleAudit.txt) 共 76 项，含闭带等于按能量窗选择后所有整条本征球面的并。
* 05:10 对照 Atlas 仓 `7ef5dba1`，两份模型模块、原 Challenge 文本、工具链、Lake 配置与原依赖清单同封存输入逐字一致。无新增同题部分声明。05:07 共享周余量读数为 72%。

## 规模插值与等式复核

05:18 UTC。已在 [规模插值](Growth.md) 将原选态族与最优纯度指数合用。下列三次单目标退出 0，所列公理检查均只有标准三项。

* `+SYK.SelectionGrowthAudit` 通过 SelectionGrowth 200 行及查询 37 行，增量 2.5、0.896 秒。[10 项实录](audit/SelectionGrowthAudit.txt)。可测不变选集的基数仅需满足对所有 $\eta>0$，超过 $e^{(a+\eta)N}$ 的概率趋零，$a\ge0$。对应高概率缺陷阈值为 $\sqrt{(2-e^{-2a/m})^m-1}$ 加任意正余量。该式未声称是实际 SYK 本征态的最佳阈值。有未用简化参数提示。
* `+SYK.SelectionEndpointAudit` 通过正文 122 行及查询 22 行，增量 1.3、0.897 秒。[5 项实录](audit/SelectionEndpointAudit.txt)。验证选态稿式 (7) 的全部常数，依概率次指数选集趋零、全谱端点规模，以及实际选窗事件与原空带约定的准确关系。
* `+SYK.MajoranaOverlapAudit` 通过正文 102 行及查询 13 行，增量 1.2、0.921 秒。[5 项实录](audit/MajoranaOverlapAudit.txt)。补齐原稿 $(-1)^{|I\cap K|}$ 交叉符号的精确公式及 $\mathbb E\tau H^4\to3$。

## 交付入口

05:20 UTC。移去四份旋转正文已过时的草稿标记，只改模块说明。逐文件核过非说明部分相同。`+SYK.RotationResidualAudit` 依赖更新后通过。移除 Lake 文件中从未使用的空 PaperLib 库目标。所有保留的上游移植都随源码附带。

`+SYK.DeliveryAudit` 仅通过 `import SYK` 读取成果，目标退出 0，增量实际构建 SYK 4.9 秒、DeliveryAudit 1.0 秒。[20 个完整签名与传递公理](audit/DeliveryAudit.txt) 均只有标准三项。入口从本单元的 131 个模块取得正文与全部依赖，没有任何 Audit 或 Challenge 进入 `SYK` 的导入链。Lake 行尾 7048 jobs 包括缓存、依赖和其他构建动作，不是此次编译的模块数。未发起冷启动或全量重放。早期分支内个别目标虽成功但当批兄弟目标失败，仍按当时原日志标注，不作为整批成功引用。

## 文档及证据

05:42 UTC。保留 `4d1de96` 全部正式 Lean 源码，未再调用 Lean。核对原始封存材料、锁定依赖和许可，按 `4d1de96` 的声明与交付实录整理中英证明稿、完整定理索引和独立恢复说明。05:39 UTC 复核原角度、纯度文件的后续改动记录，未见新增修改。05:29 UTC 的共享 codex1 周余量读数为 63%。

* `9d322d5` 保存独立源码包说明、依赖版本、许可与校验清单。`ea19aa5` 补全 PaperLib 的两处适配出处，更新依赖说明文件的摘要，保留 20 条声明原始构建日志和 46 个审计入口的输出索引。
* 已核对 15 份 [原件](../input/SHA256SUMS) 和 197 份 [正式项目文件](../output/SHA256SUMS)。正式项目文件含 177 个 Lean 文件、15 份许可与通知、5 份配置及文档。没有把版本索引自身计入其校验清单。
* 最终口径保守排除所有带直接移植或明确上游证明适配的文件，包括 `Marginal` 与 `ParsevalBasis`。净本地正文 19,387 行，去掉空行和注释等非代码行后 14,897 行，详见 [验收说明](Audit.md)。

## 无缓存恢复检查

05:43 UTC，启动约 142 分钟。在单元自己的忽略目录中，从 `9f7d99ce18a5b4b96037dca8716419b598c7f35f` 导出本单元的 Git 子树。已逐字节比对 327 份跟踪文件。该副本没有 `output/.lake`、原项目的包覆盖或查询缓存。`input` 的 15 个原件及 `output` 的 197 份文件均通过 SHA-256 校验。在副本根执行 `uv run --no-project --offline python -B draft/audit.py`，全部类型对照、源码图和审计索引核对通过。另检查 29 份说明的 741 个内部链接和定理表中的 69 处带来源名称。此为独立恢复与静态核对，未重新编译 Lean。

同期复查 `research-atlas-comparator` 至 `6075d18f`，六份封存文件逐字节一致。`research-atlas-cache` 至 `72b93b51`，从 `72365f2` 到该版本两份原稿的差异与 [封存补丁](../input/4aa1bf5.patch) 逐字节一致。没有新的证据改变定理边界。
