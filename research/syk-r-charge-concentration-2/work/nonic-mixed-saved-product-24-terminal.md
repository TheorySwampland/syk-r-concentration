# Saved H2 terminal

2026-10-20。[新 adapter](nonic-mixed-saved-product-24-terminal.py) 只分解 [原 coupling](nonic-mixed-second-order-24-coupling.json) 中指定的 872 阶有序 minor，再用冻结的 dense full-identity checker 检查全部 760384 个元素。源矩阵为保存的 \(879\times879\) H2，SHA256 `8cd66e76c01c8de2efe12853ab1fc7eebcda33ff9863fe860c69556eafc455c4`。

原 source selector 的 R、C 均保留 JSON 给出的次序，分别为 SHA256 `fc6ea8a3109ed8aa472f6079d134116f045a3412eb84e8b381876430791b4305` 与 `b52124512ccc79b931d8109e3e8997953b79933c34c036b6329b977a0b1c1f27`。每条 selector 为 872 个 uint32，范围 `[0,879)`。新 factor 的完整数学 P/Q 为 `[0,872)` 的局部排列，与 R/C 分开保存和认证。完整检查为

\[
H_2[R[P],C[Q]]=L\,U\pmod {251}.
\]

只使用已冻结的 [dense factor native](nonic-pluq-safe-dense-factor-engine.cpp) 和 [dense identity native](nonic-pluq-safe-dense-residual-engine.cpp)。每个结构有效的 candidate 都必须进入完整 oracle，包括 rank 小于 872 的 candidate；仅候选 rank 872 不算成功。满秩且全恒等式通过后可认证 `rank(H2) >= 872`，原 determinant 3 不作为前提。wrapper 不写 orbit 或 ledger 结论。

`factor` 和 `check` 均要求 [保存乘积 collect](nonic-mixed-saved-product-24-report.json) 已 PASS，并逐项绑定其 K24、B201、U、Z、H2 证据。无需再运行任何已关闭的物理恒等式。

在研究单元根目录由唯一数值 operator 执行：

```sh
uv run --no-project python work/nonic-mixed-saved-product-24-terminal.py --stage prepare
uv run --no-project python work/nonic-mixed-saved-product-24-terminal.py --stage factor
uv run --no-project python work/nonic-mixed-saved-product-24-terminal.py --stage check
```

`prepare` 只编译、绑定 bounded metadata 并写两条 source selector，不读 H2。两个 native stage 合计最多 300 秒，阶段间空闲时间不计；每数组小于 3 GiB，RSS 小于 8 GiB。保守峰值 2173407552 bytes，其中含 2 GiB workspace reserve；新 factor 为 3041536 bytes。最坏完整残差为 7603840 bytes，保留在原 H2 的 879 阶坐标中。新增 binary 总上界 10666304 bytes，启动前另外保留 16 GiB free-space reserve 和 64 MiB 文本/log allowance。marker、candidate、完整或中断残差和 log 均保留，不自动重跑或换 factor。

本次源文件交接仅检查 Python 语法、source hash、原 selector metadata 与已完成 collect 的小证据链接；没有数值启动，没有读取或 hash H2/大数学 binary，也未改任何冻结源文件。
