# Mixed case24 restoration

2026-10-20。混合 orbit \((0O,b0)\) 的泛型上界 **\(h^{11}\le1\)** 已恢复，weight 为 12，加权贡献上界为 **12**。[新汇总证书](nonic-mixed-saved-product-24-restoration.json) 连接已接受的 K24、B201、保存二阶乘积及指定 H2 minor；本次只汇总已闭合证据，没有启动数值、复核已有证明或修改旧 ledger。

## Evidence

[旧 χ24 墙与完整物理核](nonic-chi24-wall-restoration.json) 已认证
\[
\operatorname{rank}A_{24}=39486,\qquad
\dim A_{24}=40365,\qquad
\dim\ker A_{24}=879.
\]
[B201 的完整 retained-factor 恒等式](nonic-retained-square-201-report.json) 认证其秩为 18903，因此 partner \(A_{1033}\) 可逆，维数为 37806。

[保存乘积来源证书](nonic-mixed-saved-product-24-report.json) 在原物理 W-then-U 基下闭合三个完整恒等式：

| Identity | 已比较元素 | 非零残差 |
| --- | ---: | ---: |
| \(G^{\mathsf T}K_{24}=U\) | 33231474 | 0 |
| \(B_{201}Z=U_W\) | 16615737 | 0 |
| \(U_U^{\mathsf T}Z-Z^{\mathsf T}U_U=H_2\) | 772641 | 0 |

[指定 minor 终端证书](nonic-mixed-saved-product-24-terminal-report.json) 直接使用原保存的 \(879\times879\) H2，保持 [原 coupling JSON](nonic-mixed-second-order-24-coupling.json) 的 872 阶行列选择次序。新 local P/Q 与原选择 R/C 分开，完整检查 \(H_2[R[P],C[Q]]=LU\) 的 760384 个元素，全部残差为零；非零 pivot minor determinant 为 \(3\pmod{251}\)。因此当前需要且已认证的是
\[
\operatorname{rank}H_2\ge872.
\]

## Consequence

直接应用已有 [可逆 partner 二阶 reduction](nonic-mixed-coupling-route.md#invertible-partner-and-second-order) 及 [原 case24 的 leading-minor、transport 和 incoming 说明](nonic-mixed-second-order-24-result.md#rank-implication)，不重新证明这些结构结论。原 \(C_0+t\gamma_{1041}\) pencil 的 generic wall rank 至少
\[
39486+37806+872=78164.
\]
合并 source dimension 为 78171，故 raw nullity 至多
\[
78171-78164=7.
\]
[既有 actual incoming 证书](nonic-mixed-incoming-24.json) 给出同一原物理基和 \(C_0\) 下的六个独立边界；其常数 minor 在变形中保持非零。于是
\[
h^{11}\le7-6=1,\qquad
12\,h^{11}\le12.
\]
已有 characteristic-zero rank-open 与 whole-family transport 论证把该有限域非零 minor 见证送至所述 orbit 的 12 个 character。本记录恢复这一条 orbit 的上界，不主张 H2 的精确秩，也不主张所有 mixed orbit 或原研究命题已经解决。

## Record

三个来源 stage 的 native wall time 分别为 3.151、2.034、1.583 秒，最大 native RSS 为 618905600 bytes；指定 minor 的 factor 与完整 oracle 合计约 1.014 秒，最大 native RSS 为 22052864 bytes。各 stage 只运行一次，完整 residual stream 均为空并保留。新汇总证书列出本分支 25 个闭合 work 文件与 21 个新增 retained tmp 文件；历史结果、旧数值记录和旧 ledger 均保持原样。
