# Atlas 63 · 中心带固定子系统

*Theoretical Physics Research Atlas*, problem 63, *Central-band strong subsystem ETH for fixed-q=4 SYK*. The formulation was reviewed on 9 October 2026. The catalogue revision is `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The statement has Git blob `534f458011827cab9c7d2b3d2f72915dc552a344` and SHA-256 `b4ef87b16afeccfd0aaf1b87e9416b50f747cb8b6a2e22c9fed84141aaebccb2`. The two model files are fixed separately at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`.

This is an explanatory cross-reference for the [model](../../../lean/ResearchAtlas/Foundation/SYK.lean) and [observable](../../../lean/ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean) used by the partial formalization. The full formulation is restated in Section 1 of the [English article](../../../output/pdf/paper-en.pdf) and the [Chinese article](../../../output/pdf/paper-zh.pdf).

For $N=8k+2$ with $k\ge1$ and $n=N/2$, use the Pauli matrices $X,Y,Z$ on $n$ spins. Define

$$
\gamma_{2j-1}=Z^{\otimes(j-1)}\otimes X\otimes I^{\otimes(n-j)},\qquad
\gamma_{2j}=Z^{\otimes(j-1)}\otimes Y\otimes I^{\otimes(n-j)}.
$$

Use independent standard real Gaussians $J_A$, one per increasing quadruple $A$ in $[N]$. Put

$$
H=-\binom N4^{-1/2}\sum_{\# A=4}J_A\prod_{i\in A}^{\uparrow}\gamma_i,
\qquad P=(-i)^n\gamma_1\cdots\gamma_N=Z^{\otimes n}.
$$

Let $\mathcal E_N$ contain every unit vector $\psi$ with $P\psi=\psi$ and $H\psi=E\psi$ for some $E\in[-1,1]$, including all superpositions within any one eigenspace. For fixed $1\le m<n$, put

$$
\Delta_{N,m}=\sup_{\psi\in\mathcal E_N}
\left\|\operatorname{Tr}_{m+1,\ldots,n}(|\psi\rangle\langle\psi|)-2^{-m}I_{2^m}\right\|_1,
\qquad \|B\|_1=\operatorname{Tr}\sqrt{B^*B}.
$$

An empty band has value $2$. The question asks whether $\lim_{k\to\infty}\Pr_J\{\Delta_{8k+2,m}>\varepsilon\}=0$ for every fixed $m\ge1$ and every $\varepsilon>0$.

原题在每个样本内先取上确界，再计算无序概率。定理 7.3 的空选集取零，定理 8.1 的空带取二。论文给出全带上的正常数上界和选态族的趋零结论，没有判定原题。
