# A mesoscopic Gaussian local law for the quartic SYK model

**Anonymous review copy · 固定四次 SYK 模型的高斯介观局部律 · 匿名审阅本**

| Document | PDF | XeLaTeX entry |
| --- | --- | --- |
| 中文论文 | [全文及参考文献](output/pdf/paper-zh.pdf) | [paper-zh.tex](tex/paper-zh.tex) |
| 中文重要性说明 | [一页说明](output/pdf/significance-zh.pdf) | [significance-zh.tex](tex/significance-zh.tex) |
| English paper | [Paper and bibliography](output/pdf/paper-en.pdf) | [paper-en.tex](tex/paper-en.tex) |
| English significance statement | [One-page statement](output/pdf/significance-en.pdf) | [significance-en.tex](tex/significance-en.tex) |

Each entry produces one language. All proofs needed for the local law are in the paper. The [result map](mapping.md) identifies the estimates, their provenance and their verification status. The [comparison](comparison.md) records the fixed problem, its correction and the literature check. The [notice](NOTICE.md) describes reuse and the limits on distribution.

## Reading guide

For $N=8k+2$, $k\ge1$, the Hamiltonian has interaction order four and expected normalized second moment one. In its positive parity sector the dimension is $D=2^{N/2-1}$. For every deterministic $h_N$ with $h_N N^{5/2}\to\infty$, the discrepancy between the empirical and Gaussian masses divided by the length tends to zero, simultaneously on all finite intervals of length at least $h_N$. The failure probability can be made smaller than any fixed inverse power. The expectation of this supremum also vanishes. For Poisson density convergence one needs the height to vanish as well.

* Theorem 1.1 gives the quantitative bounds. Theorem 1.2 records what survives at fixed multiples. In a compact energy range, counts have order $D|I|$ for $|I|\ge L N^{-5/2}$ with $L$ sufficiently large.
* Theorem 2.2 gives a uniform $O(N^{-5/2})$ distribution function error after retaining a random variance term and deterministic cumulants. Sections 3–8 give the proof, including the trace estimate up to $cN^{5/2}$ in the original time variable.
* Section 9 separates the two unresolved questions of eventual finite positive central density at fixed size and convergence of the unfolded point process. The paper makes no claim of an exact Gaussian asymptotic at a fixed multiple of $N^{-5/2}$.

中文论文与英文论文共用公式与编号。定理 1.1 的全实轴误差按窗长归一，固定紧能区内才进一步给出相对误差。定理 1.2 的硬窗口下界要求固定倍数充分大。定理 2.2 的分布函数比较保留了随机方差项。第 9 节说明为何仍需另证固定尺寸中心边界值和微观点过程极限。本稿供数学审阅，相关证明尚未形式化。

## Offline reproduction

Unpack the archive into a writable directory. Start at the directory containing this file. Use a full TeX Live installation with XeLaTeX, `latexmk`, `xeCJK`, `unicode-math`, `amsthm` and the packages in [style.tex](tex/style.tex). The fonts are STIX Two Text and Math, Libertinus Sans, Latin Modern and Fandol. The checks use Python 3.9 or newer with its standard library and Poppler's `pdfinfo`, `pdfdetach`, `pdffonts` and `pdftotext`. A UTF-8 environment with the usual Poppler CJK data is recommended. No private package, online source, proof assistant or numerical data set is needed.

```sh
shasum -a 256 -c SHA256SUMS
sh script/reproduce.sh
```

The [script](script/reproduce.sh) verifies the [manifest](SHA256SUMS), builds the four documents serially under `tex/.aux/`, and checks the new logs and PDFs without replacing the delivered files. It uses `uv run --no-project --offline` when available, otherwise `python3`. On systems with BSD `lockf` one can supply `TEX_LOCK` to share a lock across builds. The lock is taken separately for each document.

The reference build used TeX Live 2025 and `latexmk` 4.87. With a matching typesetting environment, `sh script/reproduce.sh --compare` additionally compares normalized extracted text including page numbers. Font or distribution changes may alter line and page breaks. Binary identity is checked only for the packaged files. For an inspection without typesetting, run `python3 -B script/check.py`.

The [checker](script/check.py) compares inline formulas and cited keys within each pair of language arguments, allowing reordering, and compares numbered labels and citations after compilation. It also checks PDF properties, font embedding, hyperlinks and a few finite combinatorial identities. These tests support editorial review. They cannot certify the mathematical argument or the semantic equivalence of prose.
