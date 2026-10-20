# Saved ordinary case88 restoration

2026-10-20。原 character88 与 square partner character1097 的恢复链已通过全部授权数值 gate。此处只汇总已关闭证书：generic mixed orbit `(0O,b1)` 的 \(h_{11}\le0\)，权重 72；不声称 H2 的精确 rank 或全局恢复完成。

## Evidence

* [完整物理 K88](nonic-retained-singular-star-88-kernel-report.json)：原 wall 维数 41524，精确 rank 40124，完整 kernel 维数 1400。
* [Square partner B211](nonic-retained-square-211-report.json)：rank 19562，对应物理 A1097 可逆且 rank 39124。
* [保存乘积 collector](nonic-mixed-saved-product-88-report.json)：原 \(U=G^{\mathsf T}K\)、\(BZ=U_W\)、\(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\) 分别完整检查 54773600、27386800、1960000 项，全部 residual 为零。
* [指定 H2 minor terminal](nonic-mixed-saved-product-88-terminal-report.json)：保持原有序 source R/C，完整检查 1954404 项；1398 阶 minor rank 为 1398，故原 1400 阶 H2 的 rank 至少 1398。新局部排列下 determinant 为 206；旧 determinant 未作前提。

## Bound

复用 [既有二阶 rank 与 incoming 推论](nonic-mixed-second-order-88-result.md)、[generic incoming 论证](nonic-finite-character-incoming.md) 和 [整族运输论证](nonic-mixed-grading-next.md)，不重新证明或数值检查：

\[
\operatorname{rank}A(t)\ge40124+39124+1398=80646,
\qquad\dim A(t)=80648.
\]

Generic raw nullity 上界为 2。既有实际 incoming rank 下界为 2，其非零常数 minor 沿 \(C_0+t\gamma\) 保持非零；奇数次形式平方为零使 incoming image 包含于 kernel。因此 \(h_{11}\le2-2=0\)，权重 72 的贡献上界为零。原 literal perturbation character1041 经既有 `(I,T)` 整族运输进入 character1033 族；运输作用于整族，literal probe 中的 C0 保持原样。

[机器可读 aggregate](nonic-mixed-saved-product-88-restoration.json) 固定全部闭合证据的路径、长度、SHA256、物理输入、basis、原 source selector、新局部排列与文件清单。汇总仅读取有界 JSON 和已有结构说明；未启动数值任务、读取或 hash 原始数学数组、重算 rank、复核既有证明或修改旧 ledger。
