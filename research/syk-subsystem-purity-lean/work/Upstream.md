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
