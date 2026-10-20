# Saved ordinary case020 restoration

2026-10-20。case020 对应原 literal character320；它与 square partner character1353 的恢复链已通过全部授权数值 gate。此处只汇总已关闭证书：generic mixed orbit `(00,b2)` 的 \(h_{11}\le0\)，权重 9；不声称 H2 的精确 rank 或全局恢复完成。

## Evidence

* [完整物理 K020](nonic-retained-singular-star-020-kernel-report.json)：原 wall 维数 40440，精确 rank 39372，完整 kernel 维数 1068。
* [Square partner B221](nonic-retained-square-221-report.json)：rank 20192，对应物理 A1353 可逆且 rank 40384。
* [保存乘积 collector](nonic-mixed-saved-product-020-report.json)：原 \(U=G^{\mathsf T}K\)、\(BZ=U_W\)、\(H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U\) 分别完整检查 43130112、21565056、1140624 项，全部 residual 为零。
* [指定 H2 minor terminal](nonic-mixed-saved-product-020-terminal-report.json)：保持原有序 source R/C，完整检查 1132096 项；1064 阶 minor rank 为 1064，故原 1068 阶 H2 的 rank 至少 1064。新局部排列下 determinant 为 93；旧 determinant 未作前提。

## Bound

复用 [既有二阶 rank 与 incoming 推论](nonic-mixed-second-order-020-result.md) 和 [generic incoming 论证](nonic-finite-character-incoming.md)，不重新证明或数值检查：

\[
\operatorname{rank}A(t)\ge39372+40384+1064=80820,
\qquad\dim A(t)=80824.
\]

Generic raw nullity 上界为 4。既有实际 incoming rank 下界为 4，其非零常数 minor 沿 \(C_0+t\gamma\) 保持非零；奇数次形式平方为零使 incoming image 包含于 kernel。因此 \(h_{11}\le4-4=0\)，权重 9 的贡献上界为零。本 literal probe 已使用原 character1033 perturbation，直接位于选定的 character1033 族。

[机器可读 aggregate](nonic-mixed-saved-product-020-restoration.json) 固定全部闭合证据的路径、长度、SHA256、物理输入、basis、原 source selector、新局部排列与文件清单。汇总仅读取有界 JSON 和已有结构说明；未启动数值任务、读取或 hash 原始数学数组、重算 rank、复核既有证明或修改旧 ledger。
