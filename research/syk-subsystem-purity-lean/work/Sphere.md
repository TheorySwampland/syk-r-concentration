# 球面、标架和单模式纯度

2026-12-12 04:01 UTC，lean-63。此页区分曾通过的模块、接续源码和实际完成的审计。之后的核验如有更新，见 [STATE.md](STATE.md)。

## 结论边界

取 $U$ 为任意概率空间上的可测单位向量，所在空间为有限维实内积空间 $E$。记 $d=\dim E$。`RadialEvenMoment` 指同范数向量作为测试方向时，所有偶数次内积矩相同。该条件弱于完整旋转不变性，已在实际正交群 Haar 概率上导出。

* [SphereMoment](../output/SYK/SphereMoment.lean) 的 `sphere_moment_recurrence` 对单位 $v$ 给出 $(d+2k)M_{k+1}=(2k+1)M_k$，其中 $M_k=\mathbb E\langle v,U\rangle^{2k}$。对径向矩多项式作两次方向微分，对标准正交基求和。微分移入积分具有显式局部支配界。
* [Sphere](../output/SYK/Sphere.lean) 的 `sphere_tail` 适用于 $d\ge1,\ \|v\|\le1,\ x>0$。用双曲余弦的非负偶数级数和 Markov 不等式，得到 $\Pr(|\langle v,U\rangle|>x)\le 2\exp(-d x^2/2)$，不要求奇数矩为零。对应[选态稿](../input/original/selected-subsystem-eth.md)式 (1)。
* [SphereBeta](../output/SYK/SphereBeta.lean) 的 `sphere_inner_sq_law` 在 $d\ge2$、单位 $v$ 下识别坐标平方为 $\operatorname{Beta}(1/2,(d-1)/2)$。两边的原点矩相同，利用有界变量的复 MGF 幂级数和 Mathlib 分布唯一性。对 $d\ge3$、$0\le a<b<1$，`sphere_interval_mass` 给出 $\Pr(a<|\langle v,U\rangle|<b)\ge (b^2-a^2)(1-b^2)^{d/2}/2$。对应[角度稿](../input/angular.md)式 (17) 后的真空构造，使用固定开区间，随后令端点靠近阈值。
* [SphereFrame](../output/SYK/SphereFrame.lean) 与 [SphereHaar](../output/SYK/SphereHaar.lean) 在原概率空间证明 `RightFrame.independent_map`、`independent_integral` 和 `independent_sections`。右乘替换某列的反射时，其余支撑列的张成空间 $K$ 保持不动。取 $K^\perp$ 上的独立 Haar 逆像后，`haar_radial` 提供偶矩条件。对每个原标架只需存在一个单位球内的表示向量，不要求其随标架可测。随机替换映射本身联合可测。支撑 $s$ 的余空间维数为 $\dim E-|s|+1$，可用 `frame_multilinear_tail` 或更一般的 `frame_tail_of_component`。这里是 $O(E)$ 的 Haar 标架，正向修正与保宇称提升由其它模块负责。
* [SphereCoefficient](../output/SYK/SphereCoefficient.lean) 将上述抽象上界应用于 Atlas 的 `gamma` 和任意正半定、迹一矩阵。取排序支撑的第一项作新方向。由 `frameCoeff_abs_le_one` 和 `frameCoeff_gamma_update` 得有界线性表示，不需要输入为单一本征向量。`rotatedPrefix_tail` 把指数换成选态稿式 (3) 所需的 $N-2m+1$，尚须配合 Parseval、可测选集、单谱和保律才是式 (6)。
* [SphereSharp](../output/SYK/SphereSharp.lean) 与 [SphereOne](../output/SYK/SphereOne.lean) 给出单模式候选。对 $b>0$、$0\le q<1$，令 $p$ 为 $\operatorname{Beta}(1/2,b)$ 密度。换元 $z=q+(1-q)u\ge u$ 时，$z^{-1/2}\le u^{-1/2}$ 且 $1-z=(1-q)(1-u)$，故 $(1-q)p(z)\le(1-q)^b p(u)$。积分得 $\Pr(X^2>q)\le(1-q)^{(d-1)/2}$，其中 $X$ 是长度至多一的测试向量与球面随机向量的内积。单模宇称平均后只有恒等项和二阶项，故 $D=1+F_{\{0,1\}}^2$。固定一列后 $d=2n-1$，因而在 $n\ge2$、$1\le t<2$ 时任意混态均有 $\Pr(D>t)\le (2-t)^{n-1}$。对应[纯度稿](../input/purity.md)式 (2) 的单模式上界，`one_purity_upper` 中每个尺寸的态可以不同，速率按 $2n$ 归一。不能从一列界推出一般模式数的最优率。

## 上游使用

* [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/Concentration/SphericalProjection.lean#L57-L251) 的实部阶乘递推和积分级数比较经改写进入 `Sphere`。该文件原本使用 Lean 4.36.0、Mathlib `fc4f59e5` 与 TauCeti `d91980bd`，还导入复球面、Dirichlet、分位数及单维分布。此处保留实部需要的推导，改用直接径向递推和双曲余弦。
* [TauCeti Beta.Basic](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Beta/Basic.lean#L74-L181) 的密度非负、支撑和积分转移经局部修改进入 `SphereBeta`。使用 Lean 4.37.0-rc1、Mathlib `9a422c5b` 的上游，落在本项目锁定的 Mathlib `31ce06ea` 上。另查 [Sphere.Coordinate](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Uniform/Sphere/Coordinate.lean) 和 [Beta.Cdf](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Beta/Cdf.lean)。其 CDF 表述并未直接给出上述带指数常数的开区间估计，故用 Mathlib 的归一化密度。正交群拓扑及紧性直接复用主端的 [Haar](../output/SYK/Haar.lean)。
* 两份 Apache-2.0 许可见 [PaperLib](../output/license/PaperLib)、[TauCeti](../output/license/TauCeti)。[检索索引](../draft/Sphere/source.tsv) 逐文件记录完整固定地址和 SHA-256。查重覆盖与其它库版本见 [Upstream.md](Upstream.md)。正式工程不读取浏览用的 `lookup/`。

## 核验和续接

* 截至 03:49 UTC，已实际构建的 5 个球面模块合计 1,024 行，含上述适配。各模块最近的成功构建分别为 SphereMoment 2.6 秒、Sphere 3.2 秒、SphereFrame 2.7 秒、SphereBeta 3.3 秒、SphereHaar 2.3 秒。包含其它请求的联合 Lake 进程均有失败，故不能称整批通过。原始输出节选见 [prior.log](../draft/Sphere/prior.log)。
* 随后为锐尾抽出 `lastLinear_of_component`，并开放两条密度计算、加上 `beta_region_mass`。两份旧文件按本轮编辑逆推，见 [prior.patch](../draft/Sphere/prior.patch) 与 [prior.sha256](../draft/Sphere/prior.sha256)，仅用于区分先前构建与当前版本。补丁方向从本阶段源码回到早先版本，已逐行核对补丁上下文和目标 SHA-256。该哈希只核对还原文件，未在还原后另行运行 Lean。
* 截至 04:01 UTC 共 1,473 行证明源码和 60 行核验入口，含原来的 5 模块、两个上游适配，无整文件外部源码拷贝计入。当前源码仍待核验。此前 `SphereCoefficient` 的复数偏序作用域与维数改写报错已据日志修改。新增锐尾和单模式尚未编译。Owner 暂缓子代理编译后未再提交任务，未取得完整类型及公理核验输出。[SphereAudit](../draft/Pending/SYK/SphereAudit.lean) 覆盖球面及 Clifford 上尾，[SphereOneAudit](../output/SYK/SphereOneAudit.lean) 覆盖锐尾与单模式。后续由主端按当时有效资源要求单次核验。本文不将计划审计视作已经通过。
* 本部分没有导入 Challenge。结果只涉及球面与 Haar 旋转，未处理闭带、简并及空带概率。不能独立交付 Atlas 全题或将单模式结论推广至全部固定模式数。

## Manuscript note

For a deterministic density matrix on the Atlas spin representation, the one-mode marginal after parity averaging has normalized purity $D=1+F_{\{0,1\}}^2$. Exposing just one direction leaves dimension $2n-1$. A change of variables in the squared-coordinate beta density then bounds the probability of $D>t$ by $(2-t)^{n-1}$ for $1\le t<2$. The bound is uniform in the input state and uses the speed $N=2n$. The matching lower construction uses a fixed vacuum input. Verification status is recorded separately above.

## 单模上界验收

04:37 UTC。`+SYK.SphereOneAudit` 退出 0，更新后的 SphereBeta、SphereSharp、SphereOne 与审计分别实编，耗时 4.3、2.9、2.2、1.2 秒。SphereSharp 和 SphereOne 合计新增已验正文 290 行。前一轮在球面测度单调性处还缺有限测度条件，已用 Haar 概率的有限性补齐。[8 项签名和公理](audit/SphereOneAudit.txt) 均只用标准三项。

* 对任意非空真支撑，`frameCoeff_gamma_sq_tail` 保留 $\Pr\{F_S^2>q\}\le(1-q)^{(2n-|S|)/2}$，$0\le q<1$。
* `one_purity_finite` 对 $n\ge2$、任意混态、$1\le t<2$ 给出 $\Pr\{D>t\}\le (2-t)^{n-1}$。`one_purity_upper` 由此得到 $m=1$ 的统一指数上界。更大 $m$ 的上界还需同时处理各列。
