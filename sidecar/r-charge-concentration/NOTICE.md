# Review copy and dependencies · 审阅本与许可

This anonymous edition is supplied for private review and local reproduction. It grants no public distribution or sublicensing rights. Public release, attribution and a license for the manuscript and the accompanying source files are reserved for the rights holders. No external permission or publication approval is represented as having been obtained.

本匿名版本供私下审阅和本地重现。本文未授予公开分发或再许可权。论文及配套源文件的公开发布、署名与授权由权利人决定。本文未声称已取得对外发表或分发许可。

## Material in the package · 包内材料

* The mathematical arguments adapt the unpublished texts identified in [EVIDENCE.md](EVIDENCE.md). The earlier theorems, conjectures and published papers are identified in the bibliography and [PRIOR.md](PRIOR.md). The TeX exposition, bilingual notes, finite calculation and verification programs are prepared for this edition. No historical source archive, original problem file, published article, external figure, executable, third-party proof library or third-party program source is included.
* The integer matrices are constructed from formulas printed in the article. The verification programs use the C and Python standard libraries. The auxiliary independent rank calculation used during review is unnecessary for reproduction. No third-party data files are needed.

数学论证沿用[证据表](EVIDENCE.md)中列明的未刊材料。文末参考文献与[查重说明](PRIOR.md)列出先行工作。包中包含为本版编写的排版源文件、双语说明和检验程序。复算时直接按文中公式生成矩阵，无须历史源文件、外部数据或第三方证明库。

## Typesetting · 排版

The source requests externally installed TeX packages and fonts. A standard `amsthm` fallback is included in the typesetting instructions. No package or standalone font files are distributed. The PDFs use embedded subsets of the following font families.

| Font / 字体 | License information / 许可依据 |
| --- | --- |
| [STIX Two Text and Math](https://ctan.org/pkg/stix2-otf), [Libertinus Sans and Mono](https://ctan.org/pkg/libertinus-fonts) | [SIL Open Font License](https://openfontlicense.org/open-font-license-official-text/), [FAQ §§1.10–1.13 on document embedding](https://openfontlicense.org/ofl-faq/) |
| [Fandol Song, Hei and Kai](https://ctan.org/pkg/fandol) | GNU GPL v3 with the font exception in the distribution’s `COPYING` file |

排版调用本地已安装的 TeX 宏包和字体。PDF 嵌入所需的字体子集，包内不另行分发宏包或独立字体文件。上表所列许可适用于对应字体。Fandol 发行包的 `COPYING` 末尾列有文档嵌入例外。
