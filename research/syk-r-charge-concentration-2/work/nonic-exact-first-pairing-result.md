# Literal χ24 first pairing

本记录闭合混合轨道 \((01,b=0)\) 的一阶配对证书，得到泛型上界
\[
\boxed{h^{11}_{01,0}\le131,\qquad 2h^{11}_{01,0}\le262.}
\]
计算使用修复后完整的 \(744\) 维 old-101 核，以及已恢复的完整 \(879\) 维 χ24 核。[聚合记录](nonic-exact-first-pairing-result.json)列出全部闭合来源及其 SHA256；本记录未重跑数值计算，未改写历史文件或全局 ledger。

## Physical input

固定原系数 \(C_0\) 与已有的 \(\gamma_{1049}\)，不重新抽样。χ24 的物理基顺序为原 \(W\) 后接原 \(U\)，old-101 一侧也保留原物理基顺序。[准备清单](nonic-exact-first-pairing-24-plan.json)绑定两组基、带符号系数运输、原 cross producer、实际核证书和已闭合的核残差证书。

[χ24 恢复证书](nonic-chi24-wall-restoration.json)与[old-101 核证书](nonic-mixed-compatible-27-row-kernel.json)给出
\[
\begin{array}{c|rrr}
&\text{维数}&\text{秩}&\text{完整核维数}\\ \hline
A_{24}&40365&39486&879\\
D_{101}&35604&34860&744.
\end{array}
\]
历史清单中的 old-101 核维数 \(714\) 未用于本次计算。

原 final24 cross 文件尚未存在，因此本次[首次生成原物理 \(G\)](nonic-exact-first-pairing-24-cross.json)，保留
\[
G_{ij}=\operatorname{top}(e_i\wedge\gamma_{1049}\wedge f_j),
\qquad G\in\mathbb F_{251}^{40365\times35604}.
\]
输出包含 \(2\,531\,880\) 条非零记录，占 \(25\,318\,800\) bytes；没有转置或重构旧大矩阵。

## Exact pairing

[整数 projection](nonic-exact-first-pairing-24-report.json)计算
\[
U=GK_{101},\qquad
T=K_{24}^{\mathsf T}U.
\]
保存的文件是
\[
T_{\mathrm{saved}}=U^{\mathsf T}K_{24}=T^{\mathsf T}
\in\mathbb F_{251}^{744\times879}.
\]
其行依次对应 \(K_{101}\) 的列，列依次对应 \(K_{24}\) 的列；没有额外核基排列。

所有 f32 输入均检查为有限整数且绝对值不超过 \(2^{53}\)，精确转为 signed int64 后模 \(251\) 归一。稀疏乘法使用 signed-int64 累加及实际行度数界；小矩阵乘法使用规范剩余 \(0,\ldots,250\) 的 binary64 整数点积，界为
\[
40365\cdot250^2=2\,522\,812\,500<2^{53}.
\]
保存的 \(U,T_{\mathrm{saved}}\) 均为规范 f32 剩余。已完成全部 \(30\,031\,560\) 个 \(U\) 元素和 \(653\,976\) 个小矩阵元素，并在前后核对输入哈希。

[终端秩证书](nonic-exact-first-pairing-24-terminal-report.json)用冻结的安全 factor 实现产生候选，再以原始规范 \(T_{\mathrm{saved}}\) 做[完整独立 LU 恒等式检查](nonic-exact-first-pairing-24-terminal-residual.json)：全部 \(653\,976\) 个残差为零，数学行列排列为双射，\(742\) 个所需对角元非零。因此
\[
\boxed{\operatorname{rank}T_{\mathrm{saved}}=\operatorname{rank}T=742.}
\]
projection 的 `complete_fail` 仅表示配对非零，即 `compatibility_zero=false`；该状态不否定完整配对计算。秩 \(742\) 来自完整因子恒等式，不由非零元素计数推出。

## Generic bound

对实际外代数 pencil
\[
M(t)=
\begin{pmatrix}
A_{24}&tG\\
-tG^{\mathsf T}&D_{101}
\end{pmatrix}
\]
应用[既有 two-kernel reduction](nonic-mixed-coupling-higher-order.md#two-kernel-second-stage)，仅取一阶秩增益：
\[
\operatorname{rank}_{\mathbb F_{251}(t)}M(t)
\ge39486+34860+2\cdot742
=75830.
\]
总源维数为 \(40365+35604=75969\)，所以泛型原始零度至多 \(139\)。这里得到的是壁秩下界，没有声称其泛型秩恰为 \(75830\)。

[χ24 incoming](nonic-mixed-incoming-24.json)与[old-101 incoming](nonic-mixed-incoming-101.json)在同一个 \(C_0\) 上分别有秩 \(6,2\)，所用基和系数哈希与此次物理输入一致。不同旧 character 给出直和；其 \(t=0\) 非零 minor 在 pencil 上继续非零。因此泛型 incoming 秩至少为 \(8\)，得到
\[
h^{11}_{01,0}\le139-8=\boxed{131}.
\]

特征零提升引用[既有有限证书论证](nonic-mixed-coupling-higher-order.md#finite-certificate)；whole-family transport 和轨道计数引用[物理系数族与 normalizer 论证](nonic-mixed-grading-route.md#coefficient-family)及[原运输清单](nonic-mixed-two-kernel-24-manifest.json)。具体运输是
\[
P(C_0+t\gamma_{1049})=P(C_0)+t\gamma_{1033},
\]
不要求 \(P(C_0)=C_0\)。该非空秩开集进入同一个实际选定系数族，并覆盖权重 \(2\) 的轨道，故其加权贡献至多 \(262\)。这些引用只使用仍有效的代数 reduction、提升及运输，不复用其历史数值秩结论。

## Conditional budget

若 compatible χ27 二阶交替形式已取得合法秩 \(q\)，其中 \(q\) 为偶数且 \(0\le q\le742\)，并且其余十六轨道的加权上界合计恢复到至多 \(12\)，则
\[
\sum_{\mathcal O}|\mathcal O|h_{\mathcal O}^{11}
\le12+12(742-q)+262
=9178-12q.
\]
因此只需 \(q\ge728\) 即得总上界至多 \(442\le454\)；无需把 compatible 轨道的 \(H^{11}\) 压到零。

上述联合预算仍是条件式：compatible 二阶秩和其余十六轨道的合计上界需要各自的闭合证据。已经单独恢复的轨道继续有效，但本记录不据此宣布全局 RC 或最终研究命题。

## Artifact

| Artifact | SHA256 |
| --- | --- |
| 原物理 \(G\) | `21366e2d73d773746ee4e1d77297c3bbf7a31a62a3ea3cefd73430d49ff4339a` |
| \(U\) | `fcd6ddd782e7a72016a537563e2faae29644df5fd3e3df983550cd28458874c6` |
| 规范 \(T_{\mathrm{saved}}\) | `be9e1f3e0d315a52b531938199b91fe0e6de30e9ec94af31e80fe1e0e1c0e77c` |
| 小矩阵 packed factor | `f8c7bc61d7f54d650f02161e5695069e89c2bd31f0b35eb5f611539d33ba1373` |
| 空完整残差 stream | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

所有产物、来源及一次性 launch marker 均保留。projection 的实际峰值 RSS 为 \(1\,239\,564\,288\) bytes；factor 与完整检查合计约 \(0.990\) 秒，处于各自已冻结的资源界内。
