# Fixed subsystem in the central band · 中心带固定子系统

This is an explanatory cross-reference for the [model](../../../lean/ResearchAtlas/Foundation/SYK.lean) and [observable](../../../lean/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) used by the partial formalization. The full formulation is restated in Section 1 of the [English article](../../../output/pdf/paper-en.pdf) and the [Chinese article](../../../output/pdf/paper-zh.pdf).

At $N=8k+2$, $n=N/2$, take the positive-parity unit eigenvectors of the independent real Gaussian quartic Hamiltonian with eigenvalues in $[-1,1]$. The question asks whether for each fixed $m\ge1$ the supremum of the full trace-norm distance of the first $m$ spins from $2^{-m}I$ tends to zero in probability. All unit vectors at ties count. The empty band gets value $2$.

原题在每个样本内先取上确界，再计算无序概率。定理 7.3 的空选集取零，定理 8.1 的空带取二。论文给出全带上的正常数上界和选态族的趋零结论，没有判定原题。
