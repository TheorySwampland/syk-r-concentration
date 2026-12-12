# 上游核对

2026-12-12 03:22 UTC 的公开默认分支以 `git ls-remote` 核验。查重结合本机前序记录与本次源码检索，仅表示此次查找范围。未查到可直接复用的任意态纯度最优率或真实 SYK 全带结论。对没有实际导入的线索不作公理合格的推定。

| 来源 | 核查与取舍 |
| --- | --- |
| [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean) | 4.34.1。GaussianPatternRotation 处理高斯矩阵；独立递增四元组的保律可直接用锁定版 mathlib。偏迹的矩阵对偶参考 PEPSMove。保留 [Lean 许可](../output/license/OpenAI)。 |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) | lattices 下 Singular 处理随机矩阵，未见正宇称 Clifford 谱投影或 Haar 纯度率。没有直接导入。 |
| [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) | 4.36.0，mathlib fc4f59e。JordanWignerExt 与本题相差逐位置符号，SphericalProjection 含球面分布依赖，按模块核对使用。保留 [许可](../output/license/PaperLib)。 |
| [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c) | 4.37.0-rc1。直接复用 `LinearIsometryEquiv/Topology.lean` 与 `Compact.lean`，Git blob 分别为 `0f98a4480346c815d4d5451ba63d13ab592078de`、`f7188312ca5a10558135cfd4877a4ec9312ed683`。实际导入模块已编译。另查 [早版倾斜](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Moments/Tilted.lean)。两版 [许可](../output/license/TauCeti) 字节相同。 |
| [TauCetiRoadmap](https://github.com/TauCetiProject/TauCetiRoadmap/tree/d39b78783de613a268e86664f3dced99a9d608a6/TauCetiRoadmap/QuadraticMajoranaHamiltonians) | 逐项区分拟议声明与已实现定理。二次 Hamiltonian 蓝图不能直接提供四次样本的谱序协变。 |
| [Qatlib](https://github.com/quantum-atlas-ai/qatlib/tree/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/FermionAlgebra/CarJordanWigner) | 查对 WeightedModes 的加权反对易公式。最小适配至 Atlas Majorana 生成元。保留 [许可](../output/license/Qatlib)。 |

Atlas、手稿与前序复核的固定版本见 [输入](../input/README.md)。公开索引按题名、标识符和接口查找有遗漏可能，对术语不同的等价结论不作排除。

## 实际复用

2026-12-12 05:25 UTC 再查 OpenAI math、Anthropic formal-math、Google DeepMind formal-papers、TauCeti 和 Qatlib 五个仓的默认分支，仍是上表五个版本。逐模块核查同时利用本机 `lean-feasibility-upstream.uPddSVc7Em` 索引、三家源码筛查记录和 [输入复核](../input/review/syk-update.md)。固定工具链、九个 Lake 包的实际提交与许可见 [依赖清单](../output/Dependency.md)。最终 [交付审计](audit/DeliveryAudit.txt) 覆盖实际使用的上游证明的传递公理。

| 引入部分 | 形式与边界 |
| --- | --- |
| [正交群拓扑与紧性](../output/TauCeti/Analysis/Normed/Operator/LinearIsometryEquiv/) | TauCeti 两文件原样保留。对归一 Haar 群使用算子范数拓扑。 |
| [斜矩阵与正交对](Block.md) | TauCeti 的正规形和正交对延拓，另裁取标量恒等式。分别对两组压缩对角化、有限测试表以及右作用由本单元完成。 |
| [谱序及单谱](Spectrum.md) | 已有 Weyl 连续性推导裁取至 [SpectrumWeyl](../output/SYK/SpectrumWeyl.lean)。复用 [多项式零集](../output/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean)。[Spectrum](../output/SYK/Spectrum.lean) 针对固定次数改用结式。原模型还需正宇称的分离见证。 |
| [倾斜矩](Moment.md)、[空带](EmptyBand.md) | [MomentTilted](../output/SYK/MomentTilted.lean) 取 TauCeti 较早版本。另从当前版本移植一维高斯分部积分及坐标重抽样，[GaussianTrace](../output/SYK/GaussianTrace.lean) 改为可积的可微测试函数。无需引入完整高斯 Poincaré 库。 |
| [边际](Marginal.md)、[倾斜导数](Tilt.md) | [Prefix](../output/SYK/Prefix.lean) 采用 OpenAI 的偏迹对偶思路，换为布尔字前缀。[TiltStein](../output/SYK/TiltStein.lean) 复用平面旋转，对一般正交不变球面样本重新证明切向分部积分。 |
| [迹范数](Marginal.md) 与 [正交基](Parseval.md) | [Marginal](../output/SYK/Marginal.lean) 在 Gram 矩阵上改写 GDM `TraceNormDuality` 的函数演算。[ParsevalBasis](../output/SYK/ParsevalBasis.lean) 推广 GDM `PauliBasis` 的系数检验和维数计数。两文件均在净新增量中保守扣除。 |
| [球面](Sphere.md) | [Sphere](../output/SYK/Sphere.lean) 改写 GDM 的实部阶乘和级数估计。[SphereBeta](../output/SYK/SphereBeta.lean) 适配 TauCeti 的密度与积分，保留严格开区间所需常数。 |
| [Majorana 旋转](Rotation.md) | [RotationWeight](../output/SYK/RotationWeight.lean) 引用 Qatlib 的加权反对易恒等式。原库奇生成元符号与 Atlas 不同，本单元独立在题面矩阵上验证 CAR。 |

[公理索引](audit/Axiom.tsv) 仅列实际查询过的声明。上表未导入的外部结果不在验收范围。完整 Laplace 路线、外部 QFT 库及原 Comparator 的任何占位均未被用作假设。
