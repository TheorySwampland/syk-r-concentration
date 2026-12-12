# 模块索引

为减少共享机器上重复加载数学库的开销，04:35 UTC 将同一论证的连续短稿合并成独立章节。此举只影响此前未经编译的草稿。原始版本保存在本地提交 `ce5fa85`。各章节的命名空间和定理名沿用原稿。分支笔记中的早期文件名按下表查找。核验状态见 [续接](STATE.md)。

| 当前模块 | 合入的旧模块，按正文顺序 |
| --- | --- |
| Pair | PairStep、Pair |
| EmptyBand | EmptyBandCore、EmptyBand |
| TraceVariance | TraceAlgebra、TraceCalculus、TraceVariance |
| QuarticMoment | QuarticCrossing、QuarticWick、QuarticMoment |
| MomentMeasurement | MomentKraus、MomentMeasurement |
| MomentCommutator | MomentQuadratic、MomentCoordinates、MomentCommutator |
| MomentUpper | MomentObservable、MomentQuadraticState、MomentQuadraticTail、MomentUpper |
| RotationBivector | RotationResidual、RotationBivector |
| RotationResidualOperator | RotationResidualGood、RotationFullResidual、RotationResidualOperator |
| RotationGradient | RotationTilt、RotationGradient |
| ParsevalPair | ParsevalContraction、ParsevalPair |
| ParsevalRotation | ParsevalCovariance、ParsevalRotation |
| ParsevalGradient | ParsevalInsertion、ParsevalGradient |
| TiltStein | TiltRotation、TiltStein |
| Tilt | TiltQuadratic、TiltPointwise、Tilt |
| TiltTransport | TiltResidual、TiltCutoff、TiltTransport |
| TiltBound | TiltFibre、TiltPurity、TiltBound |
| TiltPairTail | TiltPair、TiltPairL、TiltPairTail |
| SurrogateTest | SurrogateSpan、SurrogateBound、SurrogateMeasurable、SurrogateTest |
| ResidualCover | ResidualCutoff、ResidualCover |
| FixedProbeTail | FixedProbe、FixedProbeTail |
| SmallPair | Block、SmallPair |
| GoodTilt | ProbePenalty、BlockAction、BlockData、GoodTilt |

## 读法

* `draft/ledger.py` 接受表内第一列名称或审计模块名。带 `Audit` 的入口只做类型和公理查询。由它们检查的正文单独可导入。
* 只在证明已通过后将文件列入交付。未通过或未经核验的稿件可能有导入、记号、类型及证明问题。上游代码及混合文件按实际来源另列。
* 同一文件里的每段证明保留自己的作用域。合并后不更动题面来源、常数或依赖工具链。倾斜分支的 OpenAI 衍生文件依旧包含许可与版本头。
