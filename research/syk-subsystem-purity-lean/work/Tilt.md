# 倾斜球面与单列余项

## 核验边界

2026-12-12 04:23 UTC。此处仅记录**待验收的源码和数学推导**。本分支约于 03:44 UTC 开始上游逐行核对。降优先级前的编译申请未进入实际 Lean 构建，之后遵照单队列安排未再提交。`Tilt*` 已构建模块数为零，实际类型、公理输出和 Comparator 结果均为空。下文提到的定理名均指候选源码位置。原稿链接见 [输入及勘误](../input/README.md) 和 [纯度稿](../input/purity.md)，本分支未改动 Atlas 定义，也没有引入 `Challenge`。

| 层次 | 新增正文行 | 审计入口 | 拟检查声明数 |
| --- | ---: | --- | ---: |
| 有限维不变球面与二次倾斜 | 见下项合计 | [TiltAudit](../draft/Pending/SYK/TiltAudit.lean) | 20 |
| 实际混态、Haar 标架与单列长度 | 前两项共 1,773 | [TiltBoundAudit](../draft/Pending/SYK/TiltBoundAudit.lean) | 20 |
| 两列变分、实际余项与 $L$ | 336 | [TiltPairAudit](../draft/Tilt/SYK/TiltPairAudit.lean) | 11 |

共 15 个正文文件 2,109 行，含注释、导入和下述 OpenAI 适配。另有 3 个审计文件 121 行。4 个上游查阅原件不计入新增正文。静态检查按本单元目录映射展开，3 个审计入口分别能找到 9、43、72 个 `SYK` 模块，计入口本身。未见缺失导入、循环或显式占位，51 对 `#check @...` 与 `#print axioms` 相互配套。静态检查不能判定 Lean 接受证明，也不能判定各声明实际依赖的公理。

## 数学结果

令 $N=2n$，稿中 $d=2m$，单列在剩余的 $r=N-d+1$ 维空间 $E$ 的单位球面上变化。注意 `cost N r k` 的第二个参数是 $r$。设 $A>0$，$M=M_i/A$ 为自伴算子，满足 $\|Mx\|^2\le\langle x,Mx\rangle$。这保证 $0\le q(x)=\langle x,Mx\rangle\le 1$ 对单位 $x$ 成立。取 $k=2c\ge0$、$p=cN$，写

$$
 D=A(1+q),\qquad w=D^p,\qquad \beta=1+(1+k)q,\qquad
 b=\frac{k}{\beta}Mx,\qquad g=x-b .
$$

由于 $D+2c x_i=A\beta$ 且 $M_i=AM$，这里的 $b$ 与 (11) 完全相同。$D$ 没有按局部矩阵维数再除一次。原球面采样只需正交不变，倾斜后无需保持这种不变性。

* [旋转导数](../draft/Pending/SYK/TiltRotation.lean) 和 [球面分部积分](../draft/Pending/SYK/TiltStein.lean) 给出 `sphere_stein`。固定 $a\in E$，设 $t_a=a-\langle a,x\rangle x$。在每个正交坐标平面上对 $\langle e_i,x\rangle f(x)$ 的期望求导，然后对 $i$ 求和，得到 $\int[df(x)t_a-(r-1)\langle a,x\rangle f(x)]\,d\mu=0$。$f$ 只需全空间 $C^1$。积分下求导的控制函数由紧集 $[-1,1]\times S(E)$ 上的连续导数给出。
* [二次型](../draft/Pending/SYK/TiltQuadratic.lean) 与 [逐点估计](../draft/Pending/SYK/TiltPointwise.lean) 取多项式 $S_a=\beta\langle a,g\rangle=\beta\langle a,x\rangle-k\langle a,Mx\rangle$。代入 $f=wS_a$ 后，分部积分的被积函数恰为

$$
 w\left(dS_a(x)t_a+(N+1-r)\langle a,x\rangle S_a
              -\frac{N S_a^2}{1+q}\right).
$$

* 用 $|S_a|\le 2(1+k)\|a\|$、$|dS_a(x)t_a|\le 8(1+k)\|a\|^2$、$1\le\beta$ 和 $1+q\le2$，在 $N>0$、$r\le N+1$ 时，[`Form.residual_secondMoment`](../draft/Pending/SYK/Tilt.lean) 的候选结论为

$$
 \mathbb E_{\nu_c}\langle a,g\rangle^2
 \le C\|a\|^2,\qquad
 C=\frac{(16+4(N+1-r))(1+k)}N
   =\frac{(16+8m)(1+2c)}{2n}.
$$

* [投影与线性像](../draft/Pending/SYK/TiltResidual.lean) 对任意含 $\operatorname{im}M$ 的固定子空间 $P$ 求和，得到 $\mathbb E\|\pi_Px-b\|^2\le C\dim P$。对固定线性算子 $L$，则有 $\mathbb E\|Lg\|^2\le C\|L\|_F^2$。这些都是冻结其余列以后的估计。应用时允许为每个固定标架另选 $P$、$L$ 或正交基。
* [长度界](../draft/Pending/SYK/TiltCutoff.lean) 设 $u=\langle x,b\rangle$、$y=\|b\|^2$。由 $\|Mx\|^2\le q$ 得 $y\le ku-(1+k)u^2$。同时 $|u-y|\le(1+k)\|\pi_Px-b\|$。记 $Y=\max(0,(k-1)/(1+k))$。若 $|u-y|\le\delta^2$，则 $u\le Y+\delta$，进而 $y\le Y+\delta+\delta^2$。这一推导也包括 $k=1$ 和秩零。
* [实际标架](../draft/Pending/SYK/TiltBound.lean) 中，`colPred_cutoff_tail` 使用 [精确支撑数与 Gram 构造](../draft/Pending/SYK/ParsevalForm.lean)。任意 $1\le m\le n$、正交初始标架、任意固定混态、$c\ge0$ 及 $\delta>0$ 时，候选界为

$$
 \nu_c\{\|b_i\|^2>Y+\delta+\delta^2\}
 \le 2^{2m-2} C\,\frac{(1+2c)^2}{\delta^4}.
$$

* [双列尾界](../draft/Tilt/SYK/TiltPairTail.lean) 额外要求 [`Quadratic.Good n ρ`](../draft/Pending/SYK/MomentQuadraticState.lean)。在固定 $i\ne j$ 和含 $j$ 的偶支撑 $S$ 上，取 $\epsilon>0$，`pairRemainder_tail` 的上界为

$$
 \nu_c\{\|R^S_{ji}g_i\|>\epsilon\}
 \le \frac{(16+8m)(1+2c)}{\epsilon^2}
       \left(2N^{-1/8}+\frac{4m}N\right).
$$

当 $i\notin S$ 时变分恰为零。当 $i\in S$ 时，使用 [`slotOperator_frob`](../draft/Rotation/RotationResidualOperator.lean) 中 $2N\delta_N+2|S\setminus\{i,j\}|$ 的平方 Frobenius 界，其中 $\delta_N=N^{-1/8}$。含固定尾列的行和列均已包括。这里要求的低方差条件正是 [角度稿](../input/angular.md) 的二次观测量条件。`pairCost_tendsto` 只对固定 $m,c,\epsilon$ 取极限，概率不等式本身要求 $\epsilon>0$。

## 原稿对应

| 原稿 | 候选源码及范围 |
| --- | --- |
| (3)–(5) | [TiltColumn](../draft/Pending/SYK/TiltColumn.lean) 的 `colRep_inner` 给全空间 Riesz 表示，`colFixed_update` 给不变的 $A_i$。[TiltFibre](../draft/Pending/SYK/TiltFibre.lean) 的 `pull` 在冻结列的正交补上作投影，`column_fibre` 对所有新列输入给出质量、平方和、梯度和预测向量四个等式。用到了 `frame_column_le_half`。 |
| (6)–(7) 与 (17) | [TiltPair](../draft/Tilt/SYK/TiltPair.lean) 复用 [双列置首](../draft/Rotation/RotationGradient.lean)。同一置换符号进入 `pairScale` 与余项，固定次序为 $j,i$。[TiltPairL](../draft/Tilt/SYK/TiltPairL.lean) 的 `colL_eq_contractionL` 通过删除和重插两个下标得到 (7)，含 $L_{ii}=0$。 |
| (10)–(13) | 用球面分部积分直接得到 (11) 残差的二阶矩和 (12) 的有限尾界。没有形式化 (10) 再给定 $z_i$ 时的条件分布，也未重演 (13) 的 Laplace 极大点紧性论证。`Form.projection_error_tail` 可取 $P=\operatorname{im}M$。 |
| (14)–(15) | `predictor_cone` 与 `predictor_inner_error` 给出推导 (15) 所需的两条确定性估计。`cutoff_identity` 给出 $1+Y=\max(1,4c/(1+2c))$。 |
| 单列到全标架 | [TiltTransport](../draft/Pending/SYK/TiltTransport.lean) 复用 `RightFrame.independent_integral`。对原权重先乘回归一化分母，积分 $1_S w-Cw$。只要求实际事件及权重联合可测。[TiltPurity](../draft/Pending/SYK/TiltPurity.lean) 的 `frameTilt_initial` 与 `tilted_column_event` 对齐 `samplePurity` 与原始正交 Haar 标架。 |
| (16) 及以后 | `Fibre.residual_moment` 针对给定其余列的每个固定测试方向。`column_operator_tail` 要求算子不随新列变化且实际事件可测。应用到取决于新列的测试需要另证有限维张成或类似控制。后续 [固定测试](../draft/TwoCopy/SYK/FixedProbeTail.lean) 使用双列尾界和长度界。 |

以上估计没有断言各残差独立，也没有单独证明 (9)、任意态纯度最优尾率、全带推论或原题趋零目标。

## 上游与恢复

* [OpenAI SphereIntegration](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/AffineBernstein/SphereIntegration.lean#L63-L127) 的 63–127 行移植至 `TiltRotation`。其中 63–118、122–127 共 62 行原样保留，微分证明用当前工具链的 `convert!`。同文件后半的紧集积分求导和 [SphereDivergence](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/AffineBernstein/SphereDivergence.lean) 的基向量求和步骤针对任意不变样本和 $C^1$ 全局试函数重新实现。原版使用 `volume.toSphere`、球面子类型和光滑函数。原版锁 Lean 4.34.1 与 mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`，本地按 [Atlas 工具链](../input/atlas/lean-toolchain) 4.37.0-rc1 和 mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` 写入。参见 [OpenAI Apache 2.0](../output/license/OpenAI)。
* [GDM CoordinateByParts](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/Moments/SphericalKhinchin/CoordinateByParts.lean) 处理单坐标及维数平移，不能直接覆盖有偏轴二次项的权重。[RotationAveraging](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Geometry/Sphere/RotationAveraging.lean) 可接球面测度，但会引入整条球面分布依赖，本分支直接使用已写入的 `haar_direction_map`。两文件均只查阅。对应 Lean 4.36.0，mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，参见 [PaperLib Apache 2.0](../output/license/PaperLib)。Anthropic 及其它专业项目见 [单元查重记录](Upstream.md)。没有从外部导入候选定理、公理或题面。
* 上列四个原文件在 [draft/Tilt](../draft/Tilt/) 中。从单元根目录运行 `shasum -a 256 -c draft/Tilt/SHA256SUMS` 已全部匹配。两份许可与本机固定版本索引副本逐字节一致。
* 主端按 [入口](../ENTRY.md) 当前资源安排逐模块验收，先 `SYK.TiltAudit`，再 `SYK.TiltBoundAudit`。可单独从 `SYK.TiltRotation`、`SYK.TiltQuadratic` 定位求导接口问题。若正文统一转移至草稿区，在隔离副本中按文件名恢复到 `output/SYK/`。
* 第三层额外恢复 [Rotation](Rotation.md) 所列 `RotationResidual`、`RotationBivector`、`RotationResidualGood`、`RotationFullResidual`、`RotationResidualOperator`、`RotationTilt`、`RotationGradient`，以及 [ColumnSurrogate](../draft/TwoCopy/SYK/ColumnSurrogate.lean)、[SurrogateBound](../draft/TwoCopy/SYK/SurrogateBound.lean)、[ParsevalPair](../draft/ParsevalPair.lean) 和 [四个 TiltPair 文件](../draft/Tilt/SYK/)。这些文件按模块名共同放入 `output/SYK/` 后，`SYK.TiltPairAudit` 可作为拟验收入口。`SYK.TiltPairTail` 本身无需 `ParsevalPair`。上游查阅原件不进入 Lean 搜索路径。

## English proof note

This is an uncompiled proof draft. A fixed input density matrix and an orthonormal frame determine a one-column quadratic after all other columns are frozen. Pull the coefficient gradients back to the orthogonal complement and normalize their Gram sum by $A_i$. The resulting self-adjoint operator satisfies $\|Mx\|^2\le\langle x,Mx\rangle$. The exact predictor in (11) is $kMx/[1+(1+k)q]$, with $k=2c$ and $q=\langle x,Mx\rangle$.

For any test vector $a$, apply spherical integration by parts to $wS_a$, where $w=D^{cN}$ and $S_a=[1+(1+k)q]\langle a,x-b\rangle$. The negative square in the displayed identity absorbs the residual. The dimension correction is $N+1-r=2m$ because the tilt uses the full ambient size. This gives a uniform directional second moment of at most $(16+8m)(1+2c)\|a\|^2/N$. Summing in an orthonormal basis of the image controls (12), even if the rank changes. The deterministic inequality $y\le ku-(1+k)u^2$ then yields the cutoff in (15). The argument bypasses the conditional disintegration in (10) and the Laplace estimate in (13).

To return to the original frame law, multiply the probability inequality by its positive normalizing integral before using right invariance and Fubini. The event is measurable on the original frame space. Auxiliary bases may be chosen separately on each section. Under the additional quadratic variance bound, the full two-slot covariance operator gives (16) with the explicit error above. The permutation moving $j,i$ to the front also supplies the signed scalar in (7). Control of adaptive substitutions and a simultaneous choice of frame are further steps toward the purity cutoff in (9).
