# Saved ordinary case344 restoration

2026-10-20。Root 已接受原 character344 与 square partner character1353 的全部恢复证据。此处只汇总已关闭证书：generic mixed orbit `(0O,b2)` 的 \(h_{11}\le0\)，权重 108；不声称其他 orbit 或全局恢复完成。

## Evidence

* [完整物理 K344](nonic-retained-singular-star-344-kernel-report.json)：原 wall 维数 42608，精确 rank 40784，完整 kernel 维数 1824。
* [Square partner B221](nonic-retained-square-221-report.json)：rank 20192，对应物理 A1353 可逆且 rank 40384。
* [保存乘积 collector](nonic-mixed-saved-product-344-report.json)：原 \(U=G^{\mathsf T}K\)、\(BZ=U_W\)、\(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\) 分别完整检查 73660416、36830208、3326976 项，全部 residual 为零。
* [指定 H2 minor terminal](nonic-mixed-saved-product-344-terminal-report.json)：保持原有序 source R/C，完整检查 3326976 项；1824 阶 minor rank 为 1824。它覆盖整个 H2，故此 case 的 H2 精确 rank 为 1824。新局部排列下 determinant 为 73；旧 determinant 未作前提。

## Bound

复用 [既有二阶 rank 推论](nonic-mixed-second-order-344-result.md) 和 [整族运输论证](nonic-mixed-grading-next.md)，不重新证明或数值检查：

\[
\operatorname{rank}A(t)\ge40784+40384+1824=82992,
\qquad\dim A(t)=82992.
\]

所以 generic raw nullity 上界为零。该 orbit 的 incoming 维数为零，无需扣除 incoming 即得 \(h_{11}\le0\)，权重 108 的贡献上界为零。原 literal perturbation character1041 经既有 `(I,T)` 整族运输进入 character1033 族；运输作用于整族，literal probe 中的 C0 保持原样。

[机器可读 aggregate](nonic-mixed-saved-product-344-restoration.json) 固定全部闭合证据的路径、长度、SHA256、物理输入、basis、原 source selector、新局部排列与文件清单。汇总仅读取有界 JSON 和已有结构说明；未启动数值任务、读取或 hash 原始数学数组、重算 rank、复核既有证明或修改旧 ledger。
