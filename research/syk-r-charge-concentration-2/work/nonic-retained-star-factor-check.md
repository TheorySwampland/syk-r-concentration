# Retained star factor check

2026-10-20。适配器 [nonic-retained-star-factor-check.py](nonic-retained-star-factor-check.py) 只把旧 B27 或 B24 的原 sparse B、packed float32 factor、完整数学行列顺序交给冻结的 [full residual engine](nonic-pluq-safe-full-residual-engine.cpp)。它不重新找秩、不修复因子、不认证 X/S/kernel，也不修改旧 JSON、数据文件或账本。

冻结引擎 SHA256 为 `827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321`。适配器本次冻结 SHA256 为 `fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f`。B27 prepare/build 已成功，见 [manifest](nonic-retained-star-27-manifest.json)；数值执行权已交给主线的 `rank_engine_plan`。此交接记录不报告尚未收到的检查结果。

## Command

从仓库根目录运行。每个 case 只接受全新输出；prepare 或 run 已完成后重复执行会拒绝覆盖。

```sh
# B27 prepare 已完成；其 run 由主线持有唯一 heavy slot。
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-factor-check.py --case 27 --stage run

# B24 在主线授权的后续 slot 中逐步执行。
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-factor-check.py --case 24 --stage prepare
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-retained-star-factor-check.py --case 24 --stage run
```

prepare 只对旧大 B/factor 做 `stat`，从冻结旧 JSON 取得预期 hash；它编译并固定 source、adapter、flags、compiler、编译器解析的 header closure、SDK link-library stub 与实际加载库的 Mach-O UUID。共享缓存中的系统库以 UUID 和系统版本绑定，避免读取整个 dyld shared cache。编译显式指定 `--driver-mode=g++`，即使 `clang++` 路径解析到 `clang` 也保留 C++ 链接行为。

run 才以无覆盖方式生成新的 `tmp/nonic-retained-star-<case>-{row,column}-order.u32`，不依赖旧 raw LAPACK P/Q。冻结引擎逐项检查 `B[row_order,column_order]=LU (mod 251)`，在读取 factor 前后验证其 hash，并在两次 sparse B 读取中验证原 B hash。最终 native JSON 与外层 report 分开保存，完整零残差才产生本 B 因子的 verified report；非零残差也保留 completed failure 结果。

输出为 `work/nonic-retained-star-<case>-{manifest,residual,report}.json`，以及 `tmp/` 下同 prefix 的顺序文件、残差 triplet、stdout/stderr。每个 run 持有适配器共享 lock；跨任务的 sole-heavy 顺序仍由主线管理。

## Resource

两个 case 都采用 row panel 256、column tile 1024；单数组上限 3 GiB，native 实测 RSS 上限 8 GiB，native 进程组墙钟上限 300 秒。Wrapper 采样 RSS 并在越限时终止进程组；冻结引擎还检查 `getrusage` 峰值和每一主要分配。下表是规划值，不是执行测量。

| Case | B shape／历史候选 rank | Factor bytes | Base bytes | 加 1 GiB workspace reserve | 检查条目 |
| --- | --- | ---: | ---: | ---: | ---: |
| B27 | 15580×26975／15580 | 1,681,082,000 | 1,863,074,602 | 2,936,816,426 | 420,270,500 |
| B24 | 14712×25653／14712 | 1,509,627,744 | 1,683,458,050 | 2,757,199,874 | 377,406,936 |

最大整数 dot-product bound 分别为 973,750,000 和 919,500,000，均小于 `2^53`。引擎使用 canonical `0..250` 的直接 binary64 BLAS product 后作整数模归约，不调用 FFLAS/FFPACK。Factor 保持只读 mmap；不会分配完整 L、U 或稠密原 B。

## Next branch

以下只记录 source-only 交接，尚未实施新的 X/S/K 检查器；不阻塞上面的 B 检查，也不把历史 H2 证书当作新 K101 分支证书。

1. **X。** B 因子全恒等式通过后，可保留旧 X，只验证 `U11 X=U12` 的全部条目；另一个等价接口是把 `N=[-X;I]` 按完整数学 `column_order` 搬回原 U 坐标，验证原 sparse `B N=0`。无需先重新求解 X。
2. **S 来源。** 用同一 X、列顺序和原 D 验证 `S=N^T D N`；单独验证保存 S 的 minor 非零不能代替这一来源关系。旧 `nonic-wall-schur-engine.cpp` 会计算并 PLUQ，不能直接作为“只验证保留 S”的接口。拟共享的有界检查器应使用 canonical 整数归约与满足 `<2^53` 的直接 tiled binary64 product，避免依赖旧 FFLAS/FFPACK 变换。q11 type050 使用同一 N 与数学排列，D 为双向 sparse symmetric；这里 nonic D 为双向 sparse alternating。统一的 `N^T D N` 接口可以覆盖两者，外围不得混淆正负转置项或各自 basis mask 宽度。
3. **S27 指定 minor。** S 为 11395²，保存的指定 minor 为 11394²，历史 determinant 132；未保存该 minor factor。先恢复 S 来源，再仅对指定 minor生成 candidate factor并作完整恒等式验证。无需先重做整个 S 的 rank-profile 搜索。新 dense-original safe factor/checker 适配由 `rank_engine_plan/second_order_native` 负责，保留现有 sparse engine 不变。
4. **S24 指定 minor。** S 为 10941²，保存 minor 为 10062²；其 factor 已在 `tmp/nonic-mixed-second-order-24-kernel-index.schur-factor.f32`，404,975,376 bytes。`nonic-mixed-second-order-24-kernel.json.schur_minor_factorization` 同时保存原 S 的 `schur_row_index/schur_column_index` 与 minor 内部的数学/raw 排列。新 dense checker 应区分源矩阵选取 R/C 与因子局部排列 p/q，验证 `S[R[p],C[q]]=LU`；不能将两层顺序合并成未经说明的 raw pivots。
5. **K24 物理核。** 保留 K 的 shape 为 40365×879，已在原 W+U 顺序。直接验证 `B K_U=0`、`-B^T K_W+D K_U=0` 以及记录的 879 个坐标行组成 `I879`，可避免重新生成 K；不需要旧 rank permutation。独立循环与零残差只证明 879 个独立 cycles，完整 kernel 仍须先恢复 wall rank≥39486。可用 canonical uint16 K 与 int64 residual 累积：基本数组约 354,808,350 bytes，约 4.15×10^9 次乘加，仍须独立 sole-heavy slot 与 300 秒限制。旧 spectator residual 接口针对 square B/偶数核及其块结构，不能直接冒用到这个 star wall。

上述后续步骤使用旧 X27 15580×11395（710,136,400 bytes）、X24 14712×10941（643,855,968 bytes）、S27 519,384,100 bytes、S24 478,821,924 bytes；这些只是已记录尺寸。后续实现、实际运行与是否恢复任何 wall/orbit 上界，均由主线另行选择。
