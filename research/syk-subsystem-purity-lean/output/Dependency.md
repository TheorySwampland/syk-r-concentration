# Dependency

The project was checked with [Lean 4.37.0-rc1](https://github.com/leanprover/lean4/tree/v4.37.0-rc1). The [Lean license](license/Lean) and [third-party notices](license/LeanThirdParty) accompany the version record. Lean binaries and compiled dependencies are outside this source distribution.

## Lake

The [manifest](lake-manifest.json) records the complete package graph. Each entry below was compared with the actual checkout used in the incremental verification. The license files are byte copies from the pinned revisions. Several packages use the same Apache 2.0 text.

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

## Included source

* The two `ResearchAtlas` definitions are byte copies from the private Atlas package at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. The problem statement and its challenge text are retained separately as inputs. The comparison target in that package concerns the zero limit. These source files remain private.
* [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c) supplies orthogonal-group topology and compactness, skew normal form and pair extension, the polynomial zero-locus result, and a Gaussian moment recursion. The package uses selected files and excerpts, including their required local dependencies. The spectral and beta modules adapt individual proofs. [Tilted](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/Probability/Moments/Tilted.lean) is from the earlier revision given in its link. See the [license](license/TauCeti).
* [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean) supplies the partial-trace duality pattern and the two-plane rotation used for differentiation on the sphere. See the [license](license/OpenAI).
* [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) supplies a sphere-coordinate argument adapted to intrinsic even moments. [Marginal](SYK/Marginal.lean) adapts the functional calculus in TraceNormDuality to Gram matrices. [ParsevalBasis](SYK/ParsevalBasis.lean) generalizes the coefficient test and dimension count from PauliBasis. See the [license](license/PaperLib).
* [Qatlib](https://github.com/quantum-atlas-ai/qatlib/tree/5d52b36c7d971c91b333adb9fa74cdfd7024288c) supplies the weighted anticommutator identity adapted to the Atlas generators. See the [license](license/Qatlib).

The local proof files retain attribution and identify changes. For the detailed source-by-source comparison see the unit's [upstream record](../work/Upstream.md). No package outside the Lake manifest must be installed for the included source to elaborate with the pinned toolchain.
