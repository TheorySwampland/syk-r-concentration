# Dependency and licence · 工具链与依赖许可

The project was checked with [Lean 4.37.0-rc1](https://github.com/leanprover/lean4/tree/v4.37.0-rc1). The [Lean license](license/Lean) and [third-party notices](license/LeanThirdParty) accompany the version record. Lean binaries and compiled dependencies are outside this source distribution.

## Lake

The [manifest](lake-manifest.json) records the complete package graph. The upstream build record identifies the following checkouts used for the incremental build. The license files are byte copies from the pinned revisions. Several packages use the same Apache 2.0 text.

| Package | Git revision | License |
| --- | --- | --- |
| [mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) | `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` | [Apache 2.0](license/mathlib) |
| [plausible](https://github.com/leanprover-community/plausible/tree/0d8633efc105d6b15b59a8103614ae0291ee8827) | `0d8633efc105d6b15b59a8103614ae0291ee8827` | [Apache 2.0](license/plausible) |
| [LeanSearchClient](https://github.com/leanprover-community/LeanSearchClient/tree/146200e1ecbf7397e361475b5c0905adc5fe0670) | `146200e1ecbf7397e361475b5c0905adc5fe0670` | [Apache 2.0](license/LeanSearchClient) |
| [importGraph](https://github.com/leanprover-community/import-graph/tree/cf947504529b8e2ee114e852133d13e4ac923e9b) | `cf947504529b8e2ee114e852133d13e4ac923e9b` | [Apache 2.0](license/importGraph) |
| [proofwidgets](https://github.com/leanprover-community/ProofWidgets4/tree/197b8bdfd8bbfea6dff6ac04170a710b231c3aaa) | `197b8bdfd8bbfea6dff6ac04170a710b231c3aaa` | [Apache 2.0](license/proofwidgets) |
| [aesop](https://github.com/leanprover-community/aesop/tree/637fdbb8689a3387a82568b07355231f892144d7) | `637fdbb8689a3387a82568b07355231f892144d7` | [Apache 2.0](license/aesop) |
| [Qq](https://github.com/leanprover-community/quote4/tree/ad0c9f87cfe7b41b93446472004724a1646a22f4) | `ad0c9f87cfe7b41b93446472004724a1646a22f4` | [Apache 2.0](license/Qq) |
| [batteries](https://github.com/leanprover-community/batteries/tree/87486d547af639cb39c01f0d2f8025aa47d7dde1) | `87486d547af639cb39c01f0d2f8025aa47d7dde1` | [Apache 2.0](license/batteries) |
| [Cli](https://github.com/leanprover/lean4-cli/tree/c830de39b67d5d447d854a4e390fff9bb0a9c897) | `c830de39b67d5d447d854a4e390fff9bb0a9c897` | [MIT](license/Cli) |

## Included source · 随附源码

The [attribution and permission notice](../NOTICE.md) lists each reused source, the extent of the adaptations and the applicable licence or notice. The [Lean guide](README.md) gives the fixed proof revision, scope and build entry.

所列依赖和许可对应固定记录 `9d322d546792d5120e644d69213115be23f83a67`。本副本只附源码、原始许可和证明记录。题面、共享模型与论文的公开分发权限另见[归属说明](../NOTICE.md)。
