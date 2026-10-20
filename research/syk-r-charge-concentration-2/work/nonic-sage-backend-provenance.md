# Sage rank backend provenance

2026-10-20。范围为本机源码、安装元数据、符号绑定及轻量导入；没有构造数值矩阵、调用 `rank()`、重新生成证书或复测任何已接受证明。

当前证据支持：`nonic-torus-weight-probe.py` 的 `GF(32003)` 稠密矩阵使用 Sage 的 `Matrix_modn_dense_double`，其 FFPACK rank 路径进入 **PLUQ**。Sage 的目标矩阵模块和 FFLAS/FFPACK 库绑定 App 自带的 **OpenBLAS**，当前原生 wall 引擎则使用 Homebrew 构建和系统 **Accelerate**。两条链共享 FFLAS/FFPACK 2.5.0 的算法家族，不能称算法完全独立；构建、补丁版本、域表示和 BLAS 二进制链也不能混为同一实现。

## Probe

[nonic-torus-weight-probe.py](nonic-torus-weight-probe.py) 的 `rank_block` 在第 259 行创建 `matrix(GF(prime), row_count, column_count)`，第 270 行调用无参数 `operator.rank()`。现存 [JSON](nonic-torus-weight-probe.json) 的素数为 32003。该脚本随后在满列秩情形调用 `transpose().pivots()` 与选定方阵的 `determinant()`；本次没有执行其中任何运算。

轻量导入取得的当前运行环境为：

```text
SageMath version 10.9, Release Date: 2026-05-04
sys.executable = /var/tmp/sage-10.9-current/local/bin/python3
MatrixSpace(GF(32003), 1, 1).element_class
    = sage.matrix.matrix_modn_dense_double.Matrix_modn_dense_double
```

这里只创建了矩阵空间父对象，没有创建矩阵元素。`/usr/local/bin/sage` 选择 `/var/tmp/sage-10.9-current`，该路径指向 `/Applications/SageMath-10-9.app/Contents/Frameworks/Sage.framework/Versions/10.9`。

## Dispatch

下文路径中的 `SAGE_LOCAL` 表示 `/var/tmp/sage-10.9-current/local`，`SAGE_PKG` 表示其 `lib/python3.14/site-packages` 子目录。

* `SAGE_PKG/sage/matrix/matrix_space.py` 第 236–244 行按模数选择 float 或 double 类；`matrix_modn_dense_double.pyx` 的上限为 94906266。
* `SAGE_PKG/sage/matrix/matrix_modn_dense_double.pyx` 第 25–35 行导入 `Modular_double`、`Rank`、`pRank` 等接口；`SAGE_PKG/sage/libs/linbox/givaro.pxd` 第 88 行把 `Modular_double` 定义为 `Givaro::Modular<double>`。
* 对实际 `matrix_modn_dense_double.cpython-314-darwin.so` 执行 `nm -m` 并经 `c++filt` 解码，得到未定义外部符号 `FFPACK::Rank<Givaro::Modular<double, double, void>>(...) (from libffpack)`。同次符号检索没有 `FFPACK::pRank`。这是本机构建的绑定证据。
* `SAGE_LOCAL/include/fflas-ffpack/ffpack/ffpack.inl` 第 33–39 行的 `Rank` 使用 `Sequential` helper；第 58–70 行的通用 `Rank` 分配置换数组后调用 `PLUQ(F, FFLAS::FflasNonUnit, M, N, A, lda, P, Q, psH)`。因此该 rank 接口的顶层算法为 PLUQ。文件第 76 行后的 `IsSingular` 才另行使用 `LUdivine`。

本机安装没有提供 `matrix_modn_dense_template.pxi` 正文；以上结论使用实际扩展的外部符号与同一安装的 FFPACK 头文件相互衔接，没有把缺失的 Sage 模板正文冒充为已读源码。

## Linkage

| 项目 | 当前 Sage | 当前原生 wall 引擎 |
| --- | --- | --- |
| 安装来源 | `SageMath-10-9.app` | `/opt/homebrew/Cellar/fflas-ffpack/2.5.0_2`，`macaulay2/tap` arm64 bottle |
| FFLAS/FFPACK 标记 | `2.5.0+sage-2024-05-18b` | `2.5.0_2` |
| Givaro 标记 | `4.2.1.p1` | `4.2.2` |
| 目标 BLAS | App 自带 OpenBLAS，实际库版本 0.3.34 | 系统 Accelerate |
| 当前域表示 | `Givaro::Modular<double>` | `Givaro::ModularBalanced<float/double>` |
| rank 入口 | `FFPACK::Rank` → PLUQ | 直接 `FFPACK::PLUQ` |

Sage 版本依据为 `SAGE_PKG/sage/version.py`；FFLAS/FFPACK 与 Givaro 安装标记位于 `SAGE_LOCAL/var/lib/sage/installed/`。OpenBLAS 的安装标记和 `include/openblas_config.h` 仍写 0.3.31，但实际 `lib/libopenblas.0.dylib` 指向同目录的 `libopenblas_vortexp-r0.3.34.dylib`，该二进制的版本字符串为 `OpenBLAS 0.3.34 NO_AFFINITY USE_TLS VORTEX`。不能仅用安装标记代替实际库版本。

`otool -L` 显示 Sage double 扩展链接 `@rpath/libopenblas.0.dylib`、`libfflas.1.dylib`、`libffpack.1.dylib` 和 `libgivaro.9.dylib`。`nm -m` 对 double 扩展与 `libffpack.1.dylib` 均把 `cblas_dgemm`、`cblas_dtrsm` 标为 `from libopenblas`。轻量导入后的 dyld 图像路径确认这些库实际落在上述 App 的 `10.9/local/lib` 中，三个 `DYLD_LIBRARY_PATH`、`DYLD_FALLBACK_LIBRARY_PATH`、`DYLD_INSERT_LIBRARIES` 覆盖变量均为空。

`sage.all` 也加载系统 Accelerate；因此这里只判断目标 FFPACK/矩阵符号绑定，不声称整个 Sage 进程从不加载 Accelerate。

Homebrew 侧的具体来源为 `/opt/homebrew/Cellar/fflas-ffpack/2.5.0_2/INSTALL_RECEIPT.json` 和 `/opt/homebrew/Library/Taps/macaulay2/homebrew-tap/Formula/fflas-ffpack.rb`；formula 第 57 行指定 macOS 使用 `-framework Accelerate`，`otool -L` 对该安装的 `libffpack.1.dylib` 也列出系统 Accelerate。本单元 [原生包装器](nonic-wall-rank-engine.py) 第 33–45 行读取该 Homebrew config 并显式链接 Accelerate；[C++ 引擎](nonic-wall-rank-engine.cpp) 第 416 行直接调用 PLUQ。

## Scope

截至这次源码与链接调查，**没有把当前 mixed/native 数值 validation hold 扩张到 `nonic-torus-weight-probe` 这组 Sage 证书的具体失败证据**。本记录不复核或重新认证任何秩值，也不解除已经设置的 mixed/native hold。

Sage 与 Homebrew 的共同 PLUQ 家族仍需计入诊断范围：如果根因位于共用算法路径，影响范围可能跨构建；如果根因限于数据复制、域表示、特定构建或 BLAS，范围可能更窄。哪种解释成立应由当前故障的 trace 定位，不由“库名相同”或“BLAS不同”单独推断。现存 probe JSON 没有完整的历史环境和链接快照，因此本机当前来源不能自动证明每次历史运行的环境均相同。
