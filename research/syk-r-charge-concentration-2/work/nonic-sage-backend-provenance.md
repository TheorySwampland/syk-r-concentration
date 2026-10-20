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

## Copy audit

2026-10-20 追加。此次只读检查当前安装的符号、有限地址区间的反汇编及已有 JSON 的维数元数据；没有调用数值运算、运行复制探针、重新计算证书或修改历史元数据。结论限定为：**当前 Sage bundle 的相关 `dcopy` 调用按源地址递增、先读后写，能排除已定位的 `doApplyT/S` 向低地址重叠搬移失效机制。** 这不是 BLAS 接口的一般重叠保证，也不回溯证明历史环境未变，不认证其余 FFLAS 算术。

以下三个实际文件均位于 `SAGE_LOCAL/lib/`，地址均为 Mach-O 未加运行时 slide 的虚拟地址：

| 文件 | SHA256 |
| --- | --- |
| `libopenblas_vortexp-r0.3.34.dylib` | `81a6630fcbd15cf3ff1655104c23d5476c016c805cbd43dc2696d9503a67007a` |
| `libfflas.1.dylib` | `0af21016e450254d6b417c8687296d234df69dc5c94e3fa31c19e61668c2a763` |
| `libffpack.1.dylib` | `94c87024254b4bdcaaf470cdba303ec2490f3e4120726cdf2724ecda8309fc04` |

`nm -m` 将 Sage double 矩阵扩展、`libfflas` 与 `libffpack` 的 `_cblas_dcopy` 绑定到 `libopenblas`。`libffpack` 的 `LC_RPATH=@loader_path`、矩阵扩展的 `@loader_path/../../../..` 及现有 `libopenblas.0.dylib` 链接均指向上表实际库；其 UUID 为 `73E70057-0DD0-3316-97F0-3F557AB466DA`。

最短的实际机器码链如下：

1. OpenBLAS 的 `_cblas_dcopy` 位于 `0x15d58`，在 `0x15d94` 直接跳到 `0x1a6900`。该实现对长度小于 `10001` 的复制直接选择顺序路径；对更长的复制，在 `0x1a6934` 读取地址 `0xbfa780` 的线程数，等于一时也选择相同路径。
2. 单位步长的顺序路径在 `0x1a69a0` 执行 `ldr q0,[x1],#16`，在 `0x1a69a4` 执行 `str q0,[x3],#16`，随后循环。奇数尾项在 `0x1a69b8` 读取、`0x1a69c0` 写入。这里没有对齐分支；每次先读取两个 double，再写入较低的目标地址并递增指针，因此不会覆盖尚未读取的源项。
3. 实际 `libfflas` 的 `fassign<Modular<double>>` 矩阵版本位于 `0x1a600`。连续矩阵展平分支在 `0x1a640` 设置 `w0=1`，`0x1a644` 调用 `_openblas_set_num_threads`，随后 `0x1a66c` 跳到 `_cblas_dcopy`。逐行分支也在每次复制前执行同一设置（`0x1a678/0x1a67c`）。间接符号表确认 `0xe2224` 是 setter 桩、`0xe2128` 是 copy 桩。
4. OpenBLAS setter `0x16ad08` 跳到 `0x16abd8`。参数一经 `0x16ac08–0x16ac18` 得到 `w23=1`，在 `0x16acdc` 以 `stlr` 写入上述同一地址 `0xbfa780`；初始化分支返回后也经过该写入。因此矩阵展平后的长复制仍进入顺序路径。
5. 实际 `libffpack` 的 `Modular<double>` PLUQ 入口 `0x43204` 进入内部函数 `0xa9ccc`，后者在 `0xac1d0` 调用共享 `doApplyT` 机器码 `0x8712c–0x87298`。其五次复制各自先设置单线程；两个重叠搬移分别在 `0x871cc/0x871d0/0x871e8` 和 `0x8720c/0x87210/0x87228` 执行“参数一／setter／copy”。对应桩为 `0xc01e8`、`0xc0128`。

安装源码的 `ffpack_permutation.inl:353` 将 S 的源行块移向较低地址；第 411、413 行对 T 做同方向的行内搬移。`fflas_fassign.inl:171–177` 在连续矩阵时展平，否则按行号递增复制。这与上述已编译路径相符。

已有 `nonic-torus-weight-probe.json` 的 35 个非空记录分为 20、9、6 个，最大原矩阵为 `4916 × 2094`；脚本还使用其转置和选定的方阵，因此行内复制长度的统一上界为 `4916 < 10001`。**这个上界本身不足以处理 S：** 最高矩阵的 `M2=2458 > N=2094`，满列秩并不推出 `R1+R2=M2`；S 可以展平，粗维数上界为 `2458·2094=5147052` 个 double。长 S 的安全结论使用第 3–4 项已编译的单线程链，不使用“最大列数较小”或“满列秩所以没有 S 搬移”的推断。
