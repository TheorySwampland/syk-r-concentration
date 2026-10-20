# Mixed restoration plan

2026-10-20。以下只规划尚未认证的最小依赖，不释放 [旧 ledger](nonic-mixed-grading-ledger.json)。依据 ledger、[RESULT](../output/RESULT.md)、[原始文件清单](nonic-rank-restoration-plan.md) 及相应 JSON 元数据；未运行数值、读取或 hash 大型 binary，也未重复已接受的证明。

## Accepted root

[χ27、χ24 的 B/X/S/K 已全部通过](nonic-star-provenance-kernel-result.md)：χ27 的物理核维数为 1，且已有 \(H^{11}=0\)；χ24 的物理核维数为 879，秩为 39486。直接复用这些结果和保存的实际 K 字节认证。新 χ101 的物理核维数为 **744**，但旧 16 条 bound 不依赖 χ101；它只服务另两个尚未完成的 orbit，旧 714 预算不能沿用。

待恢复目标仍是 16 个 orbit、1010 个 character：15 行目标 \(h^{11}=0\)，唯一非零行为 \((0O,b0)\)，目标 \(h^{11}\le1\)、weight 12。全部恢复后才能重新写入这 16 行的加权和 \(\le12\)；另 14 个 character 不在该和内。当前没有任何旧 mixed 行因本计划而解除 hold。

## Dependency

把旧块的已证墙秩下界记为 \(R_c\)，完整物理核及其字节认证记为 \(K_c\)。每个新 gate 只认证已保存对象；通过时不重建，失败时才重建该节点及真正依赖它的后继。

| 层 | 最小剩余对象 | 可直接复用的 oracle／接口缺口 |
| --- | --- | --- |
| 满秩 square partner | \(B_{201},B_{211},B_{221}\) 的原 sparse B、完整 packed factor、完整数学 P/Q | 冻结 sparse LU 全恒等式 native 可直接使用；只需新 metadata adapter。没有 raw swap 数组不要求新 PLUQ |
| 其余 star 秩 | 000、010、020、88、344、91、220 的 B → X → S；再验证保存的 S minor/full factor | 已冻结 B、X/S、dense factor-identity native 可复用，须配置各实际 solve 的 \([P,F]\)，不可套用另一个 literal 的次序 |
| Star 物理 K | K010、K020、K88、K344 | 新 physical-star K native 可直接用原 B/D 和保存的坐标行；合并对应 \(R_c\) 得完整性。K24/K27 已关闭，不再跑；000/91/220 不需要保存 K |
| Singular square K | K111、K121(1345)、K1346 | K native 可用原 square B 和显式零 D；需新 adapter。B1346 有完整 factor，可直接作完整 LU 检查；B111/1345 只有有序 minor factor，需 sparse 选定 minor 的索引适配或受限导出，不能把 minor factor 冒充整个 B factor |
| 小终端 | 9 个 H2 保存矩阵和指定 minor；2 个 T 保存完整 factor | dense factor/checker 支持指定有序 minor。H2 无保存 factor，须只分解指定 minor；T 可直接验证保存 factor。不必重新搜索 rank profile |
| 乘积与作用 | G、K、U、Z、T、LA、残余 U 与 H2 的来源恒等式 | 现有 frozen X/S/K native 不直接提供这些 thin-product 接口；应新增直接物理残差 gate，复用 exact integer arithmetic，而不是重新运行旧 FFLAS producer |

保存因子中真正需要补分解的底层缺口仍是 B001 的 18540 阶 minor、B011 的 17358 阶 minor、B021 的 17556 阶 minor，以及 S000 的 10962 阶 minor。S27 的原缺口已关闭。S010/S020/S88/S344 的指定 minor factor 均由旧 K producer 保存；S91/S220 有完整 factor。其余路径和尺寸见原始清单，不重做库存。

## Product gate

普通 square partner 的五条二阶链均保存 U 和 Z。恢复所需的是

\[
U=G^{\mathsf T}K_A,\qquad B_DZ=U_W,\qquad
H_2=U_U^{\mathsf T}Z-Z^{\mathsf T}U_U.
\]

在 \(B_D\) 已证可逆后，直接检查这三个恒等式即可认证保存的 H2 来源；**无需重演旧 TRSM 或再认证它的内部中间量**。这五条链为 00,b1；00,b2；0O,b0；0O,b1；0O,b2。

两条 two-kernel 链保存 T、LA、Ures 和 Z。最小追加关系为

\[
U=G^{\mathsf T}K_A,\quad T=U^{\mathsf T}K_D,\quad
T^{\mathsf T}L_A=0,\quad L_A[F,:]=I,\quad U_{\rm res}=UL_A.
\]

结合 T 的满列秩，LA 是所需完整残余基，且 \(K_D^{\mathsf T}U_{\rm res}=0\)。随后直接检验完整 \(B_DZ=(U_{\rm res})_W\) 和同一反对称 H2 配对式。这样不需要重新验证旧 `left_compact/right_compact` 或重演其兼容求解步骤；指定 minor 仍供 \(R_D\) 使用。1345 与 1346 的实际 K、B、basis 必须分开。

**不能直接照搬上述 Z gate 的两行**是 1O,b1 和 1O,b2。对应 [111 coupling](nonic-mixed-second-order-111-coupling.json)、[1346 coupling](nonic-mixed-second-order-1346-coupling.json) 仅保存物理 U、H2 和 S factor，没有物理逆像 Z，也没有 q/v 等投影中间量。需要用认证后的 star 因子作一次新的 thin solve，保存物理逆像 Y，再验 \(A_DY=U\) 及规定符号的配对；只证明旧 H2 minor 非零不足以恢复这两行。

所有 G 的原 sparse stream、实际系数与同一 whole-family transport 绑定均沿用原记录。已有 incoming、parity、Hall 和 transport 证明不重做；目标是秩下界及泛型 cohomology 上界，不必重新建立旧 producer 的每一条 incoming-coordinate 数值等式。

## Orbit

下表列全 16 行的最小后继。所有目标为历史待恢复值；“已接入”只表示根节点已接受。

| Orbit | Weight | 尚需根节点 | 后继 gate／目标 |
| --- | ---: | --- | --- |
| OO,b0 | 36 | R201；R27 已接入 | 原泛型开集交，H0 |
| 0O,b0 | 12 | R201；R24/K24 已接入 | 普通 U/Z/H2 gate；H2 minor 872，\(h\le1\) |
| OO,b2 | 324 | R220、R221 | 原泛型开集交，H0 |
| OO,b1 | 216 | R91、R211 | 原泛型开集交，H0 |
| 11,b0 | 1 | R001；R27 已接入 | 原秩与 incoming 开集交，H0 |
| 11,b1 | 6 | R011、R91 | 原泛型开集交，H0 |
| 11,b2 | 9 | R021、R220 | 原泛型开集交，H0 |
| 00,b0 | 1 | R000、R201 | 原泛型开集交，H0 |
| 0O,b2 | 108 | R344/K344、R221 | 普通 U/Z/H2 gate；minor 1824，H0 |
| 0O,b1 | 72 | R88/K88、R211 | 普通 U/Z/H2 gate；minor 1398，H0 |
| 00,b2 | 9 | R020/K020、R221 | 普通 U/Z/H2 gate；minor 1064，H0 |
| 00,b1 | 6 | R010/K010、R211 | 普通 U/Z/H2 gate；minor 442，H0 |
| 01,b2 | 18 | R344/K344、R1345/K1345 | T rank 1128、LA width 696、compatible U/Z/H2 gate；minor 696，H0 |
| 01,b1 | 12 | R88/K88、R111/K111 | T rank 312、LA width 1088、compatible U/Z/H2 gate；minor 1086，H0 |
| 1O,b2 | 108 | R220、R1346/K1346 | 新 star thin solve + H2 来源；minor 1128，H0 |
| 1O,b1 | 72 | R91、R111/K111 | 新 star thin solve + H2 来源；minor 312，H0 |

## Order

1. **先 B201。** 只剩一次完整 retained-factor identity 就能接通 OO,b0 的 36 个 character；同时接通已完整认证 K24 的普通二阶链。随即做该链的 U/Z/H2 来源与 872 阶指定 minor，这是恢复唯一非零贡献 12 的最短现成路径。
2. **恢复共享可逆根。** 优先 R220+R221 的 324-character 继承行，再 R91+R211 的 216-character 行；两组也服务后续所有普通 partner 及 star inverse。两组可按实际空闲槽与耗时调整，不需等待新的 rank search。
3. **优先消费已保存 U/Z。** K344 接 108-character 普通链，K88 接 72-character 普通链；补 K1345/K111 后复用它们接两条 two-kernel 链。再补 K020/K010。每次仅分解对应小 H2 指定 minor。
4. **并入剩余继承 minor 与 star thin solve。** B001/B011/B021/S000 共补 17 个继承 character；两条缺物理逆像的 star-inverse 链需新增 solve gate。可在其根节点齐备后穿插，不因整批未完成而重跑已关节点。

该顺序按已接受根、复用次数和缺失对象数安排，未以新 benchmark 宣称绝对运行时间最优。每条完整链交主线单独释放 hold；恢复全部旧 16 行后，仍须另行完成使用新 K101=744 的两个未完成 orbit。
