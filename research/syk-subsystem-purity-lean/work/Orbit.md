# 从标架到样本

[选态稿](../input/original/selected-subsystem-eth.md) 式 (5)–(6) 和 [纯度稿](../input/purity.md) 式 (25) 共用同一个转移。以下是代码中的量词和矩阵方向。验收以 [状态](STATE.md) 及逐声明日志为准。

## 旋转方向

令 $e_{2m}$ 是从零开始编号时第一个未使用方向。把 $R\in O(2n)$ 的负行列式情形在右侧乘以法向量为 $e_{2m}$ 的超平面反射，记所得 $Q$ 为 `oriented (spare h) R`。此举保留 $R$ 的前 $2m$ 列。原样本 $J$ 和新样本 $J'$ 满足

$$
J'=(\wedge^4 Q^{-1})J,\qquad
U\gamma(v)U^*=\gamma(Qv),\qquad U H(J')=H(J)U.
$$

四元组均递增，$Q$ 的四阶子式恰给升序四次词展开的系数。按原定义得到的高斯律在 $J\mapsto J'$ 下不变。转动样本用逆矩阵，使新样本在固定首子系统的事件恰好对应原样本在随机标架上的事件。

对固定 $R$ 选一个实现 $Q$ 的酉 $U$。因为 $\det Q=1$，它与宇称对易。即使重根存在，$U$ 仍将 $J'$ 的第 $i$ 序整个本征向量集合送到 $J$ 的对应集合。固定一个单谱 $J$ 和每个谱序的单位向量 $\psi_i$。对任意 $\varphi\in\operatorname{orderedStates}_i(J')$，存在 $|z|=1$ 使 $U\varphi=z\psi_i$。因此

$$
\varphi\varphi^*=U^*\psi_i\psi_i^*U,\qquad
F_S(\varphi;\text{首列})=F_S(\psi_i;R).
$$

这里先固定单谱样本，随后才处理任意 $R$，免去了对提升或特征向量选相位作联合可测选择。

## 随机选态

设 $S(J)$ 为任意谱序子集。可测性按每个坐标 $\{J:i\in S(J)\}$ 判断，等价于取值于有限离散集合的可测性。取
$B_i=\{J:\exists\psi\in\operatorname{orderedStates}_i(J),\ d_m(\psi)>\varepsilon\}$。
能量按降序排列。任意固定的相反排序可用确定性重编号。坏事件使用整条单位球面。谱重根不导致事件定义丢失向量。

取乘积空间中的可测集 $A=\{(J,R):\exists i\in S(J),T_RJ\in B_i\}$。固定 $R$ 时，几乎处处 $S(T_RJ)=S(J)$，故此截面的测度是原选态坏事件的概率。无需对 $R$ 求零测集并集。固定 $J$ 时，在同一个预先选定的有限集合上对 Haar 变量用并集界。由 Tonelli 得到有限样本常数。该论证容许阈值随尺寸改变。用全谱时不依赖任何选集的随机上界。

## 英文表述

For every fixed rotation, the sample section of the product event has the original probability by invariance of the selection and the disorder law. For almost every fixed sample, a union bound is now taken in the independent Haar variable over the original, fixed set of indices. Tonelli equates these two iterated integrals. This order allows the exceptional set in the invariance assumption to depend on the rotation. No phase of any eigenvector or spin lift needs to be selected measurably.
