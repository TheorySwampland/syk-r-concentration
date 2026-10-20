# Two-kernel 344 restoration

2026-10-20。实际 pair **344/1345** 的七条 product/retained-T gate 与原 H2 指定 minor 全恒等式均通过。由已接受的两核约化、incoming 与 whole-family transport，恢复 orbit **01,b2**（weight 18）的泛型 \(h^{11}=0\)。完整来源和文件清单见 [compact aggregate](nonic-mixed-two-kernel-restoration-344-restoration.json)；本页未重算数值、未重审证明、未修改旧 ledger。

## Certificate

物理 rank 为 \(\operatorname{rank}A=40784\)、\(\operatorname{rank}D=36736\)，完整核维数为 1824 和 1128。保存的 \(T\) 满列秩 1128；保存的 \(L_A\) 经 \(T^{\mathsf T}L_A=0\) 与原坐标行单位阵认证，宽度 696。\(U_{\rm res}=UL_A\)、完整 \(B_DZ=(U_{\rm res})_W\) 和规定符号的 H2 pairing 已逐项关闭。

| Gate | Checked entry | Nonzero residual |
| --- | ---: | ---: |
| u | 69063936 | 0 |
| t | 2057472 | 0 |
| la | 1269504 | 0 |
| ures | 26353344 | 0 |
| z | 13176672 | 0 |
| h2 | 484416 | 0 |
| t_factor | 2057472 | 0 |
| H2 original minor | 484416 | 0 |

H2 只使用原 696 阶有序 minor：一次 safe factor 后完整检查，没有更换 minor 或重复 rank search。source selector R/C 与新 local factor P/Q 分开保留。这里只消费 rank 下界 \(\operatorname{rank}H_2\ge 696\)，不新增 exact H2 rank 主张。

## Bound

\[
\operatorname{rank}M\ge 40784+36736+2\cdot1128+696=80472,
\qquad
h^{11}\le 80472-80472-0=0.
\]

incoming rank 0、模 251 witness 到特征零的非零多项式论证和 whole-family transport 均复用原已接受合同；没有重复检查旧 incoming-coordinate 数值等式。该行加权贡献为 0，旧 ledger 保持不动，由主线独立登记恢复。

## Preservation

当前 terminal 为 v2。v1 的 source、准备清单和 selector 保留且未进行数值 launch；它仅因 collector metadata 字段位置不匹配而被替代。全部新 work 与 tmp 路径在 aggregate 的 `closed_work_file`、`retained_new_tmp_file` 内精确列出。
