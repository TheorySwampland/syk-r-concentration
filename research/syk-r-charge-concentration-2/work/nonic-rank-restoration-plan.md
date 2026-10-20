# Nonic rank restoration plan

2026-10-20。本文件是 backend 修复后的恢复计划，**不是证书，不恢复任何 accepted/certified 状态**。现有 mixed/finite 账本及旧 JSON 没有改动。机器可读清单见 [nonic-rank-restoration-plan.json](nonic-rank-restoration-plan.json)：记录 111 份 JSON 的依赖、448 个路径引用、其中 262 个数据文件的存在性和 `stat` 大小；没有重新计算文件 hash、矩阵秩或旧证明。

范围为 hold 前报告过上界的 16 个 mixed orbit：7 个由旧块泛型开集交继承，9 个使用 coupling；合计 1010 个 character，其中历史报告 998 个为零、另 12 个上界为 1。这些数值只用于标识待恢复对象。剩余 `01,b=0` 与 `1O,b=0` 的 14 个 character 本来就没有上界，本计划不把它们纳入“恢复已完成证书”。

## Availability

所有列入实际恢复 DAG 的原 B sparse triplet、原 D sparse triplet、B packed factor、X、已记录的 S、kernel、coupling sparse G、U/Z、T/LA 和 H2 路径均存在。唯一不存在的引用为 `work/nonic-finite-star-cross-block.bin`，它在 `nonic-finite-star-rank.json` 中仅是 `original_input_path`；同一记录的当前 `input_path=tmp/nonic-finite-star-cross-block.bin` 存在。这是两个路径的元数据区别，本次没有验证其内容等价。

以下“存在”只指路径和大小，不能代替内容或数学验证。特别是 JSON 把文件标为 S/H2 矩阵，并不独立证明磁盘字节仍是所声明的矩阵。

`raw P/Q` 缺失也不等于不能验证。**完整数学行列顺序、packed factor 和原矩阵足以安排验证 `B[row_order,column_order]=LU`。** Raw LAPACK swap 数组只影响部分求解器的直接 reload 接口；可从数学排列构造合法 swap 序列，不能仅因 raw 缺失而要求重新做 PLUQ。本计划没有实施该转换或执行任何恒等式验证。

## Old block

本计划需要 18 个实际旧块。`121` 的 literal 1345 与 literal 1346 分开列出，不能互换其 kernel。

下表 star 文件统一使用 `tmp/<B prefix>-cross-block.bin` 和 `tmp/<B prefix>-factor.f32`；`X/D/S prefix` 下分别为 `-X.f32`、`-D.bin`、`-schur.f32`。B factor、完整数学行列顺序、X、原 B/D 与 S 均已保留。B factor 的 JSON 没有 raw LAPACK 数组。

| 旧块／literal | B prefix | B shape | X/D/S prefix | S shape | 另存的 S 或 S minor factor |
| --- | --- | --- | --- | --- | --- |
| 000／0 | `nonic-finite-case-000` | 14095×25067 | 同 B | 10972² | 无引用；保存 10962 阶 minor |
| 010／64 | `nonic-finite-case-010` | 14108×25098 | 同 B | 10990² | `K010` 的 10538 阶 minor factor |
| 020／320 | `nonic-finite-case-020` | 14752×25688 | `nonic-mixed-second-order-020` | 10936² | `K020` 的 9868 阶 minor factor |
| 100／24 | `nonic-mixed-chi24` | 14712×25653 | 同 B | 10941² | `K24` 的 10062 阶 minor factor |
| 110／88 | `nonic-mixed-chi88` | 15316×26208 | 同 B | 10892² | `K88` 的 9492 阶 minor factor |
| 120／344 | `nonic-mixed-chi344` | 15880×26728 | 同 B | 10848² | `K344` 的 9024 阶 minor factor |
| 200／27 | `nonic-mixed-chi27` | 15580×26975 | 同 B | 11395² | 无引用；保存 11394 阶 minor |
| 210／91 | `nonic-mixed-chi91` | 16078×27508 | 同 B | 11430² | `I91` 的完整 S factor |
| 220／329 | `nonic-finite-star` | 15808×28756 | 同 B | 12948² | `I220` 的完整 S factor |

每行的 B/S minor 索引和历史 determinant 都保存在相应 `-rank.json`、`-schur.json` 或 `-schur-rank.json` 中；准确引用在机器清单的 `old_block`、`metadata_source` 中。X 的含义为 `U11^-1 U12`，不是完整 wall kernel 或完整 inverse。

下表 square block 的原 B 都保存在相应 `tmp/<prefix>-cross-block.bin`。表中“仅 minor”是针对整个恢复 DAG 的结论，已把后来 coupling 保存的因子并入，不只检查最初的 rank JSON。

| 旧块／literal | Prefix | B shape | 已保留因子 |
| --- | --- | --- | --- |
| 001／1024 | `nonic-finite-case-001` | 18543² | 仅 18540 阶有序 minor；无 factor 引用 |
| 011／1088 | `nonic-finite-case-011` | 17360² | 仅 17358 阶有序 minor；无 factor 引用 |
| 021／1344 | `nonic-finite-case-021` | 17556² | 仅 17556 阶有序 minor；无 factor 引用 |
| 111／1089 | `nonic-finite-case-111` | 18244² | `K111` 保存 18088 阶 minor factor 和左右 compact kernel |
| 121／1345 | `nonic-finite-case-121` | 18932² | `K121` 保存 18368 阶 minor factor 和左右 compact kernel |
| 121／1346 | `nonic-mixed-chi1346` | 18932² | 完整 B factor，另有 `K1346` 的 18368 阶 minor factor |
| 201／1033 | `nonic-finite-case-201` | 18903² | `I201` 保存完整 B factor |
| 211／1097 | `nonic-finite-case-211` | 19562² | `I211` 保存完整 B factor |
| 221／1353 | `nonic-finite-case-221` | 20192² | `I221` 保存完整 B factor |

因此真正没有被下游补存的较大因子为 `B001/B011/B021` 的保存 minor，以及 `S000/S27` 的保存 minor。若需要重新建立这些 minor 的非零性，可直接从已存原矩阵构造并分解指定 minor；只有指定 minor 失败时才考虑重新搜索 rank profile。它们不是“原矩阵也遗失，须从头生成”的情况。

## Shared dependency

所有下表的 kernel 与所列 factor 路径都存在。K 的维数与 minor 大小是历史元数据，恢复时仍须服从 parent 对故障路径的定位。

| 节点 | JSON source | Kernel shape | 因子／raw permutation |
| --- | --- | --- | --- |
| K010 | [second-order-kernel](nonic-mixed-second-order-kernel.json) | 39206×452 | `schur_minor_factorization`；数学顺序及 raw P/Q 均存 |
| K020 | [020-kernel](nonic-mixed-second-order-020-kernel.json) | 40440×1068 | 同上 |
| K24 | [24-kernel](nonic-mixed-second-order-24-kernel.json) | 40365×879 | 同上 |
| K88 | [88-kernel](nonic-mixed-second-order-88-kernel.json) | 41524×1400 | 同上 |
| K344 | [344-kernel](nonic-mixed-second-order-344-kernel.json) | 42608×1824 | 同上 |
| K111 | [111-kernel](nonic-mixed-second-order-111-kernel.json) | 36488×312 | `factorization` 是 B111 保存 minor；数学顺序及 raw P/Q 均存 |
| K121 | [two-kernel-344-d-kernel](nonic-mixed-two-kernel-344-d-kernel.json) | 37864×1128 | `factorization` 是 literal 1345 的 B minor；数学顺序及 raw P/Q 均存 |
| K1346 | [1346-kernel](nonic-mixed-second-order-1346-kernel.json) | 37864×1128 | `factorization` 是 literal 1346 的 B minor；数学顺序及 raw P/Q 均存 |

Inverse action 都由因子求解实现，没有必要构造稠密完整 inverse：

| 节点 | 对应原块 | 已保留的因子路径，均相对 `tmp/` | 顺序元数据 |
| --- | --- | --- | --- |
| I201 | B201 | `nonic-mixed-second-order-24-factor.f32` | [factor JSON](nonic-mixed-second-order-24-factor.json) 中完整数学顺序；无 raw |
| I211 | B211 | `nonic-mixed-second-order-211-factor.f32` | [factor JSON](nonic-mixed-second-order-factor.json) 中完整数学顺序；无 raw |
| I221 | B221 | `nonic-mixed-second-order-020-221-factor.f32` | [factor JSON](nonic-mixed-second-order-020-factor.json) 中完整数学顺序；无 raw |
| I91 | 完整 star wall 91 | B91 factor、X、D、S，以及 `nonic-mixed-second-order-111-chi91-schur-factor.f32` | [coupling JSON](nonic-mixed-second-order-111-coupling.json) 的 `schur_factorization` 有完整数学顺序；无 raw |
| I220 | 完整 star wall 329 | B220 factor、X、D、S，以及 `nonic-mixed-second-order-1346-220-schur-factor.f32` | [coupling JSON](nonic-mixed-second-order-1346-coupling.json) 的 `schur_factorization` 有完整数学顺序；无 raw |

`T344` 与 `T88` 的 [residual](nonic-mixed-two-kernel-344-residual.json)、[residual](nonic-mixed-two-kernel-88-residual.json) JSON 都保留原 T、packed T factor、数学顺序、raw P/Q、LA 和残余 U。它们的 shape 分别为 1824×1128 与 1400×312。

全部 9 个最终 H2 都保留矩阵文件与有序 minor，**没有 H2 factor 引用**。Coupling JSON 中的 `schur_factorization` 或 `minor_factor` 是输入旧块的因子，不能当作 H2 因子。恢复终端秩下界最多需要新分解其指定 minor，不要求重新找 pivot。

## Orbit

旧块名称引用上面的实际 literal；`121(1345)` 与 `121(1346)` 明确区分。

| Mixed orbit | Weight | 旧块依赖 | 终端依赖／历史目标 |
| --- | ---: | --- | --- |
| 00,b0 | 1 | 000、201 | 两旧块的泛型 H11=0 开集交 |
| 11,b0 | 1 | 200(27)、001 | 同上；不要求旧001的同一 literal incoming 另有数值证明 |
| 11,b1 | 6 | 210(91)、011 | 两旧块的泛型 H11=0 开集交 |
| 11,b2 | 9 | 220、021 | 同上 |
| OO,b0 | 36 | 200(27)、201 | 同上 |
| OO,b1 | 216 | 210(91)、211 | 同上 |
| OO,b2 | 324 | 220、221 | 同上 |
| 00,b1 | 6 | 010、211 | K010 + I211 → [H2](nonic-mixed-second-order-coupling.json)，452²，保存 minor 442 |
| 00,b2 | 9 | 020、221 | K020 + I221 → [H2](nonic-mixed-second-order-020-coupling.json)，1068²，minor 1064 |
| 0O,b0 | 12 | 100(24)、201 | K24 + I201 → [H2](nonic-mixed-second-order-24-coupling.json)，879²，minor 872；历史 H11≤1 |
| 0O,b1 | 72 | 110(88)、211 | K88 + I211 → [H2](nonic-mixed-second-order-88-coupling.json)，1400²，minor 1398 |
| 0O,b2 | 108 | 120(344)、221 | K344 + I221 → [H2](nonic-mixed-second-order-344-coupling.json)，1824²，minor 1824 |
| 1O,b1 | 72 | 210(91)、111 | K111 + I91 → [H2](nonic-mixed-second-order-111-coupling.json)，312²，minor 312 |
| 1O,b2 | 108 | 220、121(1346) | K1346 + I220 → [H2](nonic-mixed-second-order-1346-coupling.json)，1128²，minor 1128 |
| 01,b1 | 12 | 110(88)、111 | K88 + K111 → T88、LA → B111 的 compatible minor solve → [H2](nonic-mixed-two-kernel-88-coupling.json)，1088²，minor 1086 |
| 01,b2 | 18 | 120(344)、121(1345) | K344 + K121 → T344、LA → B121 的 compatible minor solve → [H2](nonic-mixed-two-kernel-344-coupling.json)，696²，minor 696 |

所有系数、literal basis、G sparse stream 和 transport snapshot 也列在机器清单中。两旧 kernel 不能分别随意搬运；继续使用原来记录的同一个 whole-family transport。当前 16 条依赖链不需要历史失败的旧101因子；该失败导致的共用 backend 范围仍由 parent 的 operator trace 判定。

## Recovery

唯一前置 gate 是 parent 定位并修复当前 operator/backend 故障。以下是修复后的条件计划，不是现在启动运行的命令。

1. **先恢复共享底层节点。** 对故障实际影响到的 B，使用原 B、完整数学排列及 packed factor 验证对应分解恒等式。通过则保留因子；失败才从原 B 重建。Raw P/Q 缺失不单独触发重分解。
2. **沿依赖边恢复。** Star 分支为 B → X → S；kernel 分支还需原 wall 对 K 的消失、K 的独立坐标行与旧 rank 下界相容；inverse/compatible solve 分支恢复其求解恒等式。若某节点失败，只使它的后继待重建，不能让无关分支盲目重跑。
3. **最后处理小终端。** 用恢复后的 K/G/solve 关系确认 U、T、LA、残余 U 和 H2 的来源，然后验证保存的指定 minor。单独重新证明 H2 minor 非零不足以恢复上游尚未成立的 orbit。
4. **保留仍有独立依据的代数部分。** Incoming/parity/Hall 与 whole-family transport 不因 path 清单而重算。旧27的 [actual incoming](nonic-mixed-incoming-27.json) 使用纯有限域增量消元，记录 `native_invocation_count=0`；其后端与此次 FFPACK 因子链应分开判断。只有新 trace 给出具体相关疑点时才扩大范围。
5. **按 orbit 释放 hold。** 对一个 orbit 的所有必要依赖满足恢复标准后，才由主线更新其账本；不要求等整批结束，也不以一个共享节点通过便释放整批。

建议的去重批次：

* 第一批恢复 `220+221`、`210(91)+211`、`200(27)+201`，可直接覆盖历史 `OO,b2/b1/b0` 的 576 个 character，并为后续 inverse action 供因子。
* 第二批补 `021/011/001/000` 的指定 minor，完成另外 17 个继承 character；7 个直接继承 orbit 合计 593。
* 第三批恢复共享 kernel 分支：K344/K1346/K111/K88 先服务较大权重的 H2，再处理两个 T 残余；K24、K020、K010 接入已有 I201/I221/I211。9 个 coupling orbit 合计 417。

批次顺序只是资源与复用建议，parent 的根因定位可以缩减或重排。即使历史 16 个上界全部恢复，两个未完成 orbit 仍有 14 个 character，不能据此填入全局上界。

## Resource

无需构造完整 mixed wall，也无需把 sparse G 或 D 展开为稠密矩阵。资源最大项来自已保留的旧块因子。

| 对象 | 最大 shape | Float32 单数组字节 | 若改 Float64 |
| --- | --- | ---: | ---: |
| B220 packed factor | 15808×28756 | 1,818,299,392 | 3,636,598,784 |
| S220／其 factor | 12948² | 670,602,816 | 1,341,205,632 |
| X220 | 15808×12948 | 818,727,936 | 1,637,455,872 |
| 完整旧 wall kernel K344 | 42608×1824 | 310,867,968 | 621,735,936 |
| 一阶 T344 | 1824×1128 | 8,229,888 | 16,459,776 |
| 最终 H2(0O,b2) | 1824² | 13,307,904 | 26,615,808 |

所读元数据中的历史最大 RSS 为 `nonic-finite-star-schur-rank.json` 的 2,925,166,592 字节。这不是修复后实现的预算证明；若更改存储精度或 copy/BLAS 路径，需要重新估计同存数组与 workspace。继续遵守一次一个 heavy process；本计划没有启动任何 heavy 数值任务。

## Execution note

协助元数据盘点的一个子任务曾漏掉 `.json` 后缀过滤，误对 `tmp/nonic-mixed-second-order-020-kernel-index.schur-factor.f32` 调用 `read_text()`，立即以 `UnicodeDecodeError` 结束；没有分析矩阵内容、hash、rank 或写文件，该调用不作为本计划证据。之后限定显式 JSON 白名单解析及 `stat`。主线已收到此执行记录，没有追加检查或状态变更。
