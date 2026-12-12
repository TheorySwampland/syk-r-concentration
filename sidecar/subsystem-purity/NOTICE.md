# Attribution and permission · 归属与许可

## Review copy · 审阅版

This material is supplied for private review. No new public licence is granted for the manuscript, its translations, the local proofs or the supplied problem definitions. The two [model](lean/ResearchAtlas/Foundation/SYK.lean) and [observable](lean/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) files come unchanged from the statement snapshot `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. Their inclusion here does not represent permission for public redistribution. The short cross-references under `problem/` are explanatory notes for this copy. No challenge solution, external paper PDF, repository history or identifying cover sheet is included.

本套材料限私下审阅。论文、译文、自写证明与题面定义均未在此另行授予公开分发许可。公开前应另行确定署名及各部分的分发授权。上游代码的许可和署名保留在相应文件及下表中。参考文献中的署名、上游源文件的版权行和使用说明属于必要归属。

## Reused source · 复用源码

The following licence files are retained verbatim. Each applies to its own upstream material. The notices in the source files identify adaptations. The record of a proof build is separate from the permissions on its source.

| Upstream at fixed revision | Material used in the Lean source | Licence or notice |
| --- | --- | --- |
| [mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) | External proof library. Package revisions are pinned by the [manifest](lean/lake-manifest.json). | [Apache 2.0](lean/license/mathlib) |
| [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c) | Unmodified [operator norm topology and compactness](lean/TauCeti/Analysis/Normed/Operator/LinearIsometryEquiv/) and [polynomial zero set](lean/TauCeti/MeasureTheory/Measure/MvPolynomialZeroLocus.lean). [Spectrum](lean/SYK/Spectrum.lean) and [SpectrumWeyl](lean/SYK/SpectrumWeyl.lean) adapt results on resultants, eigenvalues and the min–max principle. [GaussianTrace](lean/SYK/GaussianTrace.lean) and [the Gaussian moment recursion](lean/TauCeti/Probability/Distributions/Gaussian/MomentRecursion.lean) adapt the coordinate slice and product-moment arguments, with contributing paths listed in the code. [SphereBeta](lean/SYK/SphereBeta.lean) adapts parts of [Beta/Basic](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Probability/Distributions/Beta/Basic.lean). | [Apache 2.0](lean/license/TauCeti) |
| [TauCeti, earlier revision](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Moments/Tilted.lean) | [MomentTilted](lean/SYK/MomentTilted.lean) is the earlier file, renamed and byte-identical. Its Git blob is `9530ac8a2bc02068cd8fb4b3166275b4e9861abb`. | [Apache 2.0](lean/license/TauCeti) |
| [Kitware material via TauCeti](https://github.com/TauCetiProject/TauCeti/blob/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c/TauCeti/Analysis/InnerProductSpace/CourantFischer/Basic.lean) | The [Courant–Fischer adaptation](lean/SYK/SpectrumWeyl.lean) retains the original author and copyright notice. The additional licence copy comes from [the originating project](https://github.com/AIQ-Kitware/aiq-dkps-formalization/blob/35568ca27606583a70b9474664b208581cb6d684/LICENSE). | [Apache 2.0](lean/license/Kitware) |
| [Qatlib](https://github.com/quantum-atlas-ai/qatlib/blob/5d52b36c7d971c91b333adb9fa74cdfd7024288c/Qatlib/Concepts/FermionAlgebra/CarJordanWigner/WeightedModes.lean#L48-L65) | [RotationWeight](lean/SYK/RotationWeight.lean) extracts the weighted anticommutator with adjusted import and namespace. The full upstream notice is preserved. It also lists material outside this extract. | [Apache 2.0](lean/license/Qatlib) · [NOTICE](lean/license/Qatlib.NOTICE) |
| [OpenAI math](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/PEPSMove/PartialTrace.lean) | [Prefix](lean/SYK/Prefix.lean) adapts the short partial-trace duality proof to the chosen index convention and Kronecker product. | [Lean licence](lean/license/OpenAI) |
| [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib) | [Sphere](lean/SYK/Sphere.lean) adapts a one-coordinate concentration argument. [Marginal](lean/SYK/Marginal.lean) and [ParsevalBasis](lean/SYK/ParsevalBasis.lean) draw on the trace-norm and Pauli-basis proofs. | [Apache 2.0](lean/license/PaperLib) |

The TeX files use installed software and fonts. They contain no copied local style package or font distribution. No third-party figure is reproduced. The mathematical references appear in both papers. Where a Lean comment retains an upstream title or earlier equation number, the [mapping](mapping.md) identifies the corresponding argument in this edition.

TeX 源码依赖本机或标准发行版中已安装的宏包和字体。没有另附私有宏包、字体安装文件或外部论文插图。原样保留的 Lean 注释有时沿用早期稿件的公式号，详见[映射](mapping.md)。
