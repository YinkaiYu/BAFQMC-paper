# 收敛玻色辅助场权重的时间反演判据

讲义源文件：[ConvergentBosonicTRS_zh.tex](../ConvergentBosonicTRS_zh.tex)。

讲义先处理粒子数守恒情形：
收敛将传播本征值限制在单位圆内，TRS 将非实本征值配成共轭对，
因此玻色权重的行列式直接为正。

随后讨论含配对项的权重，将辅助场从零连续打开。
在整条路径上的实际玻色迹均绝对收敛、零场权重为正的条件下，
共同 TRS 使根号内的行列式为实数，收敛排除行列式零点，
连续性固定平方根的正号。
因此，一个平方为 +I 或 −I 的 TRS 就足以保证正权重。
讲义还给出所有构型均收敛而权重仍为复数的例子，
说明零个 TRS 无法提供普遍的正性保证。

## 编译

从仓库根目录在 Linux 或 WSL 中执行：

~~~sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error note/ConvergentBosonicTRS_zh.tex
~~~

从原生 Windows PowerShell 执行：

~~~powershell
.\scripts\run-in-wsl.ps1 'latexmk -xelatex -interaction=nonstopmode -halt-on-error note/ConvergentBosonicTRS_zh.tex'
~~~

使用 TeX Live 附带的 Fandol 中文字体。
仓库配置将中间文件放在 .build/，
将成品复制到 pdf/ConvergentBosonicTRS_zh.pdf。

## 历史推导的数值核验

本目录的 verify.py 保留了此前研究中具体例子和矩阵恒等式的数值核验。
对应的旧版讲义可从 Git 历史查阅。
这些核验不作为当前中文版行列式证明的依据。

~~~sh
python3 note/convergent_bosonic_trs/verify.py
~~~

原生 Windows PowerShell：

~~~powershell
.\scripts\run-in-wsl.ps1 'python3 note/convergent_bosonic_trs/verify.py'
~~~

该脚本只需 NumPy，核验内容包括：

- 单模式阻尼与配对演化的迹、真空振幅及有限占据数截断。
- 两模式、TRS 平方为 −I 的演化及其高斯积分。
- 热过滤过程与真空振幅的关系。
- 48 个非对易高斯乘积的收缩条件和高斯核恒等式。
- 24 个反射正性生成元的模式变换及物理对易关系。
- 两种 TRS 平方下，从独立谐振子出发的 82 个连续路径点。
- 同时含同味配对、异味配对及相对密度辅助场的两模式乘积。

有限占据数截断用于核验例子的收敛性。

## 参考文献与本地缓存

讲义引用 Jan Dereziński 和 Maciej Karczmarczyk 的
*Quantization of Gaussians*, arXiv:1701.07297 (2017)，
用于高斯迹公式及其平方根分支的背景。
作者、标题、年份及 arXiv 标识于 2026 年 11 月 16 日核对
[arXiv 官方记录](https://arxiv.org/abs/1701.07297)。
正性论证在讲义中完整给出。

[本地 PDF](../../local_reference_pdfs/candidates/derezinski2017.pdf)
保存在候选文献缓存中。讲义独立维护文献列表，不改动稿件的 references.bib。
