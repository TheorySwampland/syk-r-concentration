# Saved ordinary case010 restoration

2026-10-20。case010 对应原 literal character64，其原 coupling 使用无编号 prefix `nonic-mixed-second-order`。它与 square partner character1097 的恢复链已通过全部授权数值 gate。此处只汇总已关闭证书：generic mixed orbit `(00,b1)` 的 \(h_{11}\le0\)，权重 6；不声称 H2 的精确 rank 或全局恢复完成。

## Evidence

* [完整物理 K010](nonic-retained-singular-star-010-kernel-report.json)：原 wall 维数 39206，精确 rank 38754，完整 kernel 维数 452。
* [Square partner B211](nonic-retained-square-211-report.json)：rank 19562，对应物理 A1097 可逆且 rank 39124。
* [保存乘积 collector](nonic-mixed-saved-product-010-report.json)：原 \(U=G^{\mathsf T}K\)、\(BZ=U_W\)、\(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\) 分别完整检查 17684048、8842024、204304 项，全部 residual 为零。
* [指定 H2 minor terminal](nonic-mixed-saved-product-010-terminal-report.json)：保持原有序 source R/C，完整检查 195364 项；442 阶 minor rank 为 442，故原 452 阶 H2 的 rank 至少 442。新局部排列下 determinant 为 202；旧 determinant 未作前提。

## Bound

复用 [既有二阶 rank 与 incoming 推论](nonic-mixed-second-order-result.md) 和 [generic incoming 论证](nonic-finite-character-incoming.md)，不重新证明或数值检查：

\[
\operatorname{rank}A(t)\ge38754+39124+442=78320,
\qquad\dim A(t)=78330.
\]

Generic raw nullity 上界为 10。既有实际 incoming rank 下界为 10，其非零常数 minor 沿 \(C_0+t\gamma\) 保持非零；奇数次形式平方为零使 incoming image 包含于 kernel。因此 \(h_{11}\le10-10=0\)，权重 6 的贡献上界为零。本 literal probe 使用原 character1033 perturbation，直接位于选定的 character1033 族。

[机器可读 aggregate](nonic-mixed-saved-product-010-restoration.json) 固定全部闭合证据的路径、长度、SHA256、物理输入、basis、原 source selector、新局部排列与文件清单。汇总仅读取有界 JSON 和已有结构说明；未启动数值任务、读取或 hash 原始数学数组、重算 rank、复核既有证明或修改旧 ledger。
