# BAFQMC 全构型玻色迹收敛的充要判据与物理实例

在连续实辅助场表示中，若零场参考权重满足 $W(0)>0$，每个辅助场构型 $\phi$ 的玻色迹都绝对收敛，且各虚时间片共享同一个满足 $\Theta^2=\pm I$ 的物理时间反演对称性（TRS），则所有构型的采样权重严格为正，$W(\phi)>0$（见 [ConvergentBosonicTRS_zh.tex](../../note/ConvergentBosonicTRS_zh.tex)）。要将这一结论转化为采样前即可直接检验和用于构造模型的实用无符号判据，关键是从哈密顿量与 Hubbard–Stratonovich（HS）通道本身给出**所有辅助场构型求迹收敛**的充要条件，避免对每个构型计算完整传播矩阵的奇异值。

本文在有限个玻色模式（$N<\infty$）与巨正则系综（化学势 $-\mu\hat N$ 及正规排序产生的一体项已并入自由二次型 $\hat H_0$）下，完整建立这一收敛命题在标准厄米平方 HS 分解与广义非厄米二次型 HS 分解下的初等充要判据，并给出超出反厄米条件的具体可解模型。本文所说的迹收敛均指多体传播算符 $\hat U(\phi)$ 的奇异值之和有限，即 $\operatorname{Tr}|\hat U(\phi)|<\infty$，从而保证迹与基底选取无关，且对应的相干态高斯积分绝对收敛。

## 1. 核心判据总览

根据相互作用平方项的选取方式与温度量词，全构型迹收敛的充要判据分为以下四个层次：

| 物理设定与 HS 分解范围 | 全构型玻色迹收敛的充要条件 | 与反厄米条件的关系 |
|---|---|---|
| **定理 1 · 标准厄米平方 HS 分解**<br>$\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat O_\gamma^\dagger=\hat O_\gamma$ 非纯标量），固定 $\beta>0$ 与任意切片数 $L_\tau\ge1$，允许含配对项 | (1) $\hat H_0$ 的单粒子或 Bogoliubov 准粒子激发能严格为正；<br>(2) 所有通道 $\lambda_\gamma>0$（辅助场项全为反厄米 $\mathrm i\sqrt{2\Delta\tau\lambda_\gamma}\,\phi\hat O_\gamma$） | **反厄米条件既是充分条件，也是严格必要条件** |
| **定理 2 · 广义二次型 HS 的全温区收敛**<br>$\hat H=\hat H_0-\frac12\sum_\gamma\hat V_\gamma^2$（允许一般复二次型与配对），要求对所有逆温 $\beta>0$ 均全构型收敛 | $\hat H_0$ 激发能严格为正，且每个 $\hat V_\gamma$（除常数外）为反厄米算符 | **反厄米条件既是充分条件，也是严格必要条件** |
| **定理 3 · 广义粒子数守恒 HS 的定温收敛**<br>$\hat V_\gamma=\hat{\bm a}^\dagger B_\gamma\hat{\bm a}$，固定 $\beta>0$，要求存在有限化学势区间 $\mu<\mu_c$ 对所有切片数 $L_\tau\ge1$ 全构型收敛 | **存在同一个可逆矩阵 $S$，使所有 $S^{-1}B_\gamma S$ 同时为反厄米矩阵**（等价于存在正定厄米矩阵 $\eta\succ0$ 满足 $B_\gamma^\dagger\eta+\eta B_\gamma=0$） | **严格宽于反厄米条件**（$S=I$ 时退化为反厄米） |
| **定理 4 · $\Theta^2=+I$ 厄米模型的刚性约束**<br>粒子数守恒厄米相互作用 $-\frac12\sum_\gamma(\hat{\bm a}^\dagger B_\gamma\hat{\bm a})^2$，保持 $\Theta^2=+I$ 的物理 TRS 且满足定理 3 | 所有 $B_\gamma$ 在原正交归一基底下必定已经严格反厄米（$B_\gamma^\dagger=-B_\gamma$） | $\Theta^2=+I$ 下无非反厄米例外；**超出反厄米的无符号厄米模型须采用 $\Theta^2=-I$** |

---

## 2. 标准厄米平方 HS 变换：反厄米条件的充要性

最常见的 QMC 辅助场分解将相互作用写成厄米二次型算符的平方和（见补充材料 Sec. I）：
$$
\hat H=\hat H_0+\sum_{\gamma=1}^{M}\lambda_\gamma\hat O_\gamma^2,
\qquad \hat H_0^\dagger=\hat H_0,\quad \hat O_\gamma^\dagger=\hat O_\gamma,
\quad \lambda_\gamma\in\mathbb R\setminus\{0\}.
$$
这里 $\hat H_0$ 与各 $\hat O_\gamma$ 是玻色产生、湮灭算符的二次型（允许包含配对项 $\hat a_i^\dagger\hat a_j^\dagger,\hat a_i\hat a_j$），略去平凡的纯标量通道，且不含一次源项。将逆温 $\beta$ 等分为 $L_\tau$ 个宽度为 $\Delta\tau=\beta/L_\tau$ 的虚时间片。在每个时间片 $\ell$ 中，对排斥型正平方通道（$\lambda_\gamma>0$），标准实高斯恒等式引入反厄米辅助场项：
$$
\mathrm e^{-\Delta\tau\lambda_\gamma\hat O_\gamma^2}
=\int_{-\infty}^{\infty}\frac{\mathrm d\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
\mathrm e^{-\phi_{\gamma\ell}^2/2}\,
\mathrm e^{\mathrm i\sqrt{2\Delta\tau\lambda_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma}.
$$
对吸引型负平方通道（$\lambda_\gamma<0$），实高斯恒等式引入厄米辅助场项：
$$
\mathrm e^{-\Delta\tau\lambda_\gamma\hat O_\gamma^2}
=\int_{-\infty}^{\infty}\frac{\mathrm d\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
\mathrm e^{-\phi_{\gamma\ell}^2/2}\,
\mathrm e^{\sqrt{-2\Delta\tau\lambda_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma}.
$$
固定完整实辅助场构型 $\phi=\{\phi_{\gamma\ell}\}$ 时，多体传播算符为
$$
\hat U(\phi)=\prod_{\ell=1}^{L_\tau}\left(\mathrm e^{-\Delta\tau\hat H_0}\prod_{\gamma=1}^{M}\mathrm e^{\hat v_\gamma(\phi_{\gamma\ell})}\right),
$$
其中 $\hat v_\gamma(\phi_{\gamma\ell})$ 为上述指数中的辅助场耦合项。

### 定理 1（标准厄米平方 HS 分解的充要判据）

对任意给定的 $\beta>0$ 和任意有限时间片数 $L_\tau\ge1$，每个实辅助场构型 $\phi$ 都满足 $\operatorname{Tr}|\hat U(\phi)|<\infty$，**当且仅当**：
1. 零场二次型 $\hat H_0$ 的全部单粒子（或 Bogoliubov 准粒子）激发能严格为正；
2. 所有非纯标量通道的耦合系数满足 $\lambda_\gamma>0$，即 HS 变换引入的所有辅助场项都是反厄米的。

在粒子数守恒情形，$\hat H_0=\hat{\bm a}^\dagger K_0\hat{\bm a}+c_0$，条件 1 就是 $N\times N$ 厄米矩阵 $K_0$ 正定（所有本征值严格大于零）。在含配对情形，用正则坐标与动量 $\hat{\bm r}=(\hat x_1,\dots,\hat x_N,\hat p_1,\dots,\hat p_N)^{\mathsf T}$（其中 $\hat a_j=(\hat x_j+\mathrm i\hat p_j)/\sqrt2$）可将 $\hat H_0$ 写为 $\frac12\hat{\bm r}^{\mathsf T}H_0\hat{\bm r}+c_0$，条件 1 等价于 $2N\times2N$ 实对称矩阵 $H_0$ 正定。

### 充分性证明

当条件 1 成立时，$\hat H_0$ 可经幺正（或正则 Bogoliubov）变换对角化为 $N$ 个频率 $\epsilon_j>0$ 的独立简正谐振子，
$$
\hat H_0=E_0+\sum_{j=1}^{N}\epsilon_j\hat\beta_j^\dagger\hat\beta_j.
$$
对任意 $\Delta\tau>0$，正定厄米算符 $T=\mathrm e^{-\Delta\tau\hat H_0}$ 在其正交归一多体本征基 $\{|a\rangle\}$ 下具有严格正本征值 $t_a>0$，且热迹收敛：
$$
\operatorname{Tr}T=\sum_a t_a=\mathrm e^{-\Delta\tau E_0}\prod_{j=1}^{N}\frac{1}{1-\mathrm e^{-\Delta\tau\epsilon_j}}<\infty.
$$
当条件 2 成立时，每个辅助场因子 $\mathrm e^{\mathrm i\sqrt{2\Delta\tau\lambda_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma}$ 都是幺正算符，同一时间片内各通道的乘积 $V_\ell$ 因而也是幺正算符。幺正性保证 $\sum_a|(V_\ell)_{ab}|^2=\langle b|V_\ell^\dagger V_\ell|b\rangle=1$，尤其每个矩阵元满足 $|(V_\ell)_{ab}|\le1$。在 $\hat U(\phi)=TV_1\cdots TV_{L_\tau}$ 中插入本征基 $\{|a\rangle\}$，各项绝对值之和满足
$$
\sum_{a_1,\dots,a_{L_\tau}}t_{a_1}\cdots t_{a_{L_\tau}}\bigl|(V_1)_{a_1a_2}\cdots(V_{L_\tau})_{a_{L_\tau}a_1}\bigr|
\le\sum_{a_1,\dots,a_{L_\tau}}t_{a_1}\cdots t_{a_{L_\tau}}
=(\operatorname{Tr}T)^{L_\tau}<\infty.
$$
从奇异值角度看，幺正算符不改变算符的奇异值，而两个算符乘积的迹范数满足 $\|\hat A\hat B\|_1\le\|\hat A\|_1\|\hat B\|$（$\|\cdot\|_1$ 为奇异值之和，$\|\cdot\|$ 为最大奇异值）。由于 $\|TV_\ell\|_1=\|T\|_1=\operatorname{Tr}T$ 且 $\|TV_\ell\|=\|T\|\le\mathrm e^{-\Delta\tau E_0}$，逐步相乘直接给出与辅助场无关的一致迹范数上界：
$$
\operatorname{Tr}|\hat U(\phi)|\le(\operatorname{Tr}T)\,\|T\|^{L_\tau-1}<\infty.
$$

### 必要性证明

先取零场构型 $\phi=0$。此时 $\hat U(0)=\mathrm e^{-\beta\hat H_0}$ 为正算符，$\operatorname{Tr}|\hat U(0)|=\operatorname{Tr}\mathrm e^{-\beta\hat H_0}$。引入归一化相干态 $|\bm z\rangle=\mathrm e^{-\frac12|\bm z|^2+\hat{\bm a}^\dagger\bm z}|0\rangle$，利用完备性关系 $I=\int\frac{\mathrm d^{2N}\bm z}{\pi^N}|\bm z\rangle\langle\bm z|$ 以及实指数函数的凸性不等式 $\langle\bm z|\mathrm e^{-\beta\hat H_0}|\bm z\rangle\ge\mathrm e^{-\beta\langle\bm z|\hat H_0|\bm z\rangle}$，可知
$$
\operatorname{Tr}\mathrm e^{-\beta\hat H_0}
=\int\frac{\mathrm d^{2N}\bm z}{\pi^N}\langle\bm z|\mathrm e^{-\beta\hat H_0}|\bm z\rangle
\ge\int\frac{\mathrm d^{2N}\bm z}{\pi^N}\mathrm e^{-\beta\langle\bm z|\hat H_0|\bm z\rangle}.
$$
在正则坐标中，$\langle\bm z|\hat H_0|\bm z\rangle$ 的二次部分正比于实对称矩阵 $H_0$。只要 $H_0$ 存在零本征值或负本征值，上述高斯积分就沿该方向发散。因此条件 1 是必要的。

再证明条件 2 的必要性。设条件 1 已成立，而某个非标量通道具有负系数 $\lambda_\gamma<0$。将其他所有时间片和所有其他通道的辅助场置零，仅在最后一个时间片打开该通道的实辅助场，记 $t=\sqrt{-2\Delta\tau\lambda_\gamma}\,\phi_{\gamma,L_\tau}$。由于 $\phi_{\gamma,L_\tau}$ 可取遍整条实轴，$t$ 也可取任意实数。此时完整传播算符简化为
$$
\hat U(t)=\mathrm e^{-\beta\hat H_0}\mathrm e^{t\hat O_\gamma}.
$$
物理图像在粒子数守恒情形下最为直接：设 $\hat H_0=\hat{\bm a}^\dagger K_0\hat{\bm a}$，$\hat O_\gamma=\hat{\bm a}^\dagger Q\hat{\bm a}$，其中 $Q=Q^\dagger\ne0$。非零厄米矩阵 $Q$ 必有一个非零实本征值 $q\ne0$，记对应的归一化单粒子本征矢为 $\bm u$。固定 $\beta$ 后，$\|\mathrm e^{\beta K_0}\|$ 是有限常数。选取实数 $t$ 的正负与大小，使 $\mathrm e^{tq}>\|\mathrm e^{\beta K_0}\|$，则单粒子传播在该输入态上的放大倍数满足
$$
\|\mathrm e^{-\beta K_0}\mathrm e^{tQ}\bm u\|
\ge\frac{\|\mathrm e^{tQ}\bm u\|}{\|\mathrm e^{\beta K_0}\|}
=\frac{\mathrm e^{tq}}{\|\mathrm e^{\beta K_0}\|}\equiv c>1.
$$
把 $n$ 个玻色子同时放入模式 $\bm u$，构造归一化多体态 $|\Psi_n\rangle=\frac{1}{\sqrt{n!}}(\hat{\bm a}^\dagger\bm u)^n|0\rangle$，则 $\|\hat U(t)|\Psi_n\rangle\|=c^n$。由于不同粒子数扇区彼此正交，当 $n\to\infty$ 时 $c^n\to+\infty$，$\hat U(t)$ 甚至无界，其迹必然发散。

对于一般含配对项的厄米二次型 $\hat O_\gamma$，用简正模相干态同样可以初等地看到高激发态的发散。若 $\hat U(t)=\mathrm e^{-\beta\hat H_0}\mathrm e^{t\hat O_\gamma}$ 为迹类算符，则在 $\hat H_0$ 的正交归一多体本征基 $\{|a\rangle\}$（$\hat H_0|a\rangle=E_a|a\rangle$）中，其对角元级数必须绝对收敛。注意到每一项对角元均为正实数，且等于正定厄米算符 $\hat T(t)=\mathrm e^{-\beta\hat H_0/2}\mathrm e^{t\hat O_\gamma}\mathrm e^{-\beta\hat H_0/2}$ 的对角元：
$$
\langle a|\mathrm e^{-\beta\hat H_0}\mathrm e^{t\hat O_\gamma}|a\rangle
=\mathrm e^{-\beta E_a}\langle a|\mathrm e^{t\hat O_\gamma}|a\rangle
=\langle a|\hat T(t)|a\rangle>0.
$$
正算符的迹大于等于它在任一归一化试探态上的期望值。取 $\hat H_0$ 简正模 $\hat\beta_j$ 的归一化相干态 $|\bm z\rangle$（满足 $\hat\beta_j|\bm z\rangle=z_j|\bm z\rangle$），构造试探态 $|\psi\rangle=\mathrm e^{\beta\hat H_0/2}|\bm z\rangle$。因为相干态中第 $j$ 个模式的粒子数服从平均值为 $|z_j|^2$ 的 Poisson 分布，该试探态的模方有限且可精确求出：
$$
\langle\psi|\psi\rangle
=\langle\bm z|\mathrm e^{\beta\hat H_0}|\bm z\rangle
=\mathrm e^{\beta E_0}\prod_{j=1}^{N}\left(\sum_{n_j=0}^{\infty}\mathrm e^{-|z_j|^2}\frac{|z_j|^{2n_j}}{n_j!}\mathrm e^{\beta\epsilon_j n_j}\right)
=\mathrm e^{\beta E_0}\exp\!\left[\sum_{j=1}^{N}(\mathrm e^{\beta\epsilon_j}-1)|z_j|^2\right]<\infty.
$$
将 $|\psi\rangle$ 代入 $\hat T(t)$ 的期望值，两侧的 $\mathrm e^{\pm\beta\hat H_0/2}$ 恰好抵消。再对厄米算符 $\hat O_\gamma$ 的测量分布使用凸函数 $x\mapsto\mathrm e^{tx}$ 的 Jensen 不等式 $\langle\bm z|\mathrm e^{t\hat O_\gamma}|\bm z\rangle\ge\mathrm e^{t\langle\bm z|\hat O_\gamma|\bm z\rangle}$，得到
$$
\sum_a\langle a|\hat T(t)|a\rangle
\ge\frac{\langle\psi|\hat T(t)|\psi\rangle}{\langle\psi|\psi\rangle}
=\frac{\langle\bm z|\mathrm e^{t\hat O_\gamma}|\bm z\rangle}{\langle\bm z|\mathrm e^{\beta\hat H_0}|\bm z\rangle}
\ge\mathrm e^{tc-\beta E_0}\exp\!\left[t\,\bm x^{\mathsf T}Q\bm x-\sum_{j=1}^{N}(\mathrm e^{\beta\epsilon_j}-1)|z_j|^2\right].
$$
其中 $\bm x=(\operatorname{Re}\bm z,\operatorname{Im}\bm z)^{\mathsf T}\in\mathbb R^{2N}$，将 $\hat O_\gamma$ 按简正模正规排序即给出 $\langle\bm z|\hat O_\gamma|\bm z\rangle=\bm x^{\mathsf T}Q\bm x+c$。对含有非零二次项的 $\hat O_\gamma$，实对称矩阵 $Q\ne0$（纯配对项如 $\hat\beta^2+(\hat\beta^\dagger)^2$ 给出 $2[(\operatorname{Re}z)^2-(\operatorname{Im}z)^2]$，同样具有非零 $Q$）。取 $Q$ 的任一非零本征值方向，选定一个有限实数 $t$ 使指数中的二次型系数 $t\,\bm x^{\mathsf T}Q\bm x$ 严格压过固定的自由热耗散项 $\sum_j(\mathrm e^{\beta\epsilon_j}-1)|z_j|^2$。沿该方向令相干振幅 $\|\bm x\|\to\infty$，右端下界趋于正无穷，从而排除了 $\hat U(t)$ 为迹类的可能。定理 1 证毕。

### 标准 HS 框架下的实用无符号判据

将定理 1 与 [ConvergentBosonicTRS_zh.tex](../../note/ConvergentBosonicTRS_zh.tex) 结合，即可得到标准厄米平方 HS 分解下的完整无符号充分判据（其中收敛部分为充要）：
1. 将相互作用整理为排斥型正平方和 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat O_\gamma^\dagger=\hat O_\gamma$，全部 $\lambda_\gamma>0$），并把正规排序线性项与 $-\mu\hat N$ 收入 $\hat H_0$；
2. 调节化学势或单粒子能隙，使自由二次型 $\hat H_0$ 的单粒子（或 Bogoliubov 准粒子）激发能严格为正；
3. 检验存在一个满足 $\Theta^2=+I$ 或 $\Theta^2=-I$ 的物理反幺正时间反演 $\Theta$，使 $\Theta\hat H_0\Theta^{-1}=\hat H_0$ 且每个通道满足 $\Theta\hat O_\gamma\Theta^{-1}=-\hat O_\gamma$（反幺正性把虚数单位 $\mathrm i$ 同时变号，故每个反厄米耦合 $\mathrm i\phi_{\gamma\ell}\hat O_\gamma$ 保持 $\Theta$ 不变）。

满足这三条时，所有辅助场构型自动具有收敛的玻色迹和严格为正的权重 $W(\phi)>0$。这也是构造新型几何阻挫无符号玻色模型的直接配方。

---

## 3. 广义二次型 HS 变换：全温区普适性与定温充要判据

更一般地，同一个厄米相互作用也可以写成一般二次型算符 $\hat V_\gamma$ 的负平方和：
$$
\hat H=\hat H_0-\frac12\sum_{\gamma=1}^{M}\hat V_\gamma^2,
\qquad
\mathrm e^{\frac12\Delta\tau\hat V_\gamma^2}
=\int_{-\infty}^{\infty}\frac{\mathrm d\phi_{\gamma\ell}}{\sqrt{2\pi}}\,
\mathrm e^{-\phi_{\gamma\ell}^2/2}\,
\mathrm e^{\sqrt{\Delta\tau}\,\phi_{\gamma\ell}\hat V_\gamma},
$$
其中单个 $\hat V_\gamma$ 不再受限于厄米或反厄米算符（标量常数只给权重乘上非零有限因子，不影响逐构型迹是否有限，以下讨论算符的二次部分）。

### 3.1 要求对所有温度均收敛时：反厄米仍是充要条件

在通常的统计物理模拟中，只要 $\hat H_0$ 本身热稳定，人们往往希望同一套 HS 分解在任意温度 $T=1/\beta>0$ 下都保持良定。下面的定理表明，一旦要求全温区普适收敛，即使允许最一般的复二次型与配对通道，反厄米条件依然不可逾越。

**定理 2（全温区收敛充要判据）**  设自由二次型 $\hat H_0$ 的激发能严格为正。对于一般二次型辅助场生成元 $\{\hat V_\gamma\}$（允许含配对项），若对**所有**逆温 $\beta>0$ 和所有实辅助场构型都有 $\operatorname{Tr}|\hat U(\phi)|<\infty$，当且仅当每个 $\hat V_\gamma$（除标量常数外）都是反厄米算符。

**证明。** 充分性已由第 2 节幺正演化与正热因子的乘积界给出。反之，取单时间片（或仅在最后一个时间片打开单个通道 $\gamma$），对任意固定实数 $t\in\mathbb R$，令实辅助场取 $\phi_\gamma=t/\sqrt{\beta}$，其余场置零，得到构型传播 $\hat U_\beta(t)=\mathrm e^{-\beta\hat H_0}\mathrm e^{t\hat V_\gamma}$。在 Nambu 基底 $\hat\chi=(\hat{\bm a},\hat{\bm a}^\dagger)^{\mathsf T}$ 中，记 $-\hat H_0$ 与 $\hat V_\gamma$ 的 $2N\times2N$ 生成矩阵分别为 $A_0$ 与 $A_\gamma$，则传播矩阵为 $M(\beta,t)=\mathrm e^{\beta A_0}\mathrm e^{tA_\gamma}$。由附录 A 的相干态高斯积分判据，迹类收敛要求 $M(\beta,t)$ 对物理度规 $\eta_{\rm ph}=\operatorname{diag}(I_N,-I_N)$ 严格收缩：
$$
\eta_{\rm ph}-M(\beta,t)^\dagger\eta_{\rm ph}M(\beta,t)\succ0
\qquad(\forall\beta>0,\ \forall t\in\mathbb R).
$$
固定 $t\in\mathbb R$，令高温极限 $\beta\to0^+$，由于 $\mathrm e^{\beta A_0}\to I_{2N}$，极限给出非严格收缩不等式
$$
(\mathrm e^{tA_\gamma})^\dagger\eta_{\rm ph}\mathrm e^{tA_\gamma}\preceq\eta_{\rm ph}
\qquad(\forall t\in\mathbb R).
$$
把 $t$ 换为 $-t$，可知逆矩阵 $\mathrm e^{-tA_\gamma}$ 也满足同一收缩不等式。将 $(\mathrm e^{tA_\gamma})^\dagger\eta_{\rm ph}\mathrm e^{tA_\gamma}\preceq\eta_{\rm ph}$ 左右同乘 $(\mathrm e^{-tA_\gamma})^\dagger$ 与 $\mathrm e^{-tA_\gamma}$，得到反向不等式 $\eta_{\rm ph}\preceq(\mathrm e^{-tA_\gamma})^\dagger\eta_{\rm ph}\mathrm e^{-tA_\gamma}\preceq\eta_{\rm ph}$。夹逼给出恒等式
$$
(\mathrm e^{tA_\gamma})^\dagger\eta_{\rm ph}\mathrm e^{tA_\gamma}=\eta_{\rm ph}\qquad(\forall t\in\mathbb R).
$$
在 $t=0$ 处对 $t$ 求导，即得生成元关系
$$
A_\gamma^\dagger\eta_{\rm ph}+\eta_{\rm ph}A_\gamma=0.
$$
将 Nambu 分块 $A_\gamma=\left(\begin{smallmatrix}K&\Delta\\-\overline{\Delta'}&-K^{\mathsf T}\end{smallmatrix}\right)$ 代入上式，立即得到 $K^\dagger=-K$ 以及 $\overline{\Delta'}=-\Delta^\dagger$。代回 $\hat V_\gamma=\hat{\bm a}^\dagger K\hat{\bm a}+\frac12\hat{\bm a}^\dagger\Delta(\hat{\bm a}^\dagger)^{\mathsf T}+\frac12\hat{\bm a}^{\mathsf T}\overline{\Delta'}\hat{\bm a}+c_\gamma$，其算符二次部分严格满足反厄米关系。定理 2 证毕。

### 3.2 固定温度、粒子数守恒下的充要条件：同时相似反厄米化

如果固定有限逆温 $\beta>0$，并通过调节化学势 $\mu$ 来压制高占据态（正如巨正则 BAFQMC 在三角晶格模型中取 $\mu<-3t$ 那样），那么辅助场通道不必在原基底下直接幺正：只要所有辅助场通道共享同一个基底重标度变换 $S$，在 $S$ 变换后的新基底下同时反厄米，中间时间片的 $S$ 与 $S^{-1}$ 就会逐片抵消，只在首尾两端留下有限的放大常数 $\|S\|\,\|S^{-1}\|$，再由整个虚时间长度 $\beta$ 积累的热衰减因子 $\mathrm e^{\beta\mu}$ 一举压过。这给出了严格宽于反厄米条件的充要判据。

考虑粒子数守恒情形：自由项为 $\hat H_0=\hat{\bm a}^\dagger(h_{\rm kin}-\mu I_N)\hat{\bm a}$，辅助场通道为 $\hat V_\gamma=\hat{\bm a}^\dagger B_\gamma\hat{\bm a}$（$\gamma=1,\dots,M$）。在 $L_\tau$ 个时间片（$\Delta\tau=\beta/L_\tau$）下，完整单粒子传播矩阵为
$$
\mathcal B_{L_\tau}(\phi)=\prod_{\ell=1}^{L_\tau}\left(\mathrm e^{-\Delta\tau(h_{\rm kin}-\mu I_N)}\prod_{\gamma=1}^{M}\mathrm e^{\sqrt{\Delta\tau}\,\phi_{\gamma\ell}B_\gamma}\right).
$$
由于 Trotter 分解需要在固定物理参数 $(\beta,\mu)$ 下允许加密时间切片（$L_\tau\to\infty$）以消除时间离散误差，合理的收敛判据要求同一化学势对任意切片数 $L_\tau\ge1$ 均有效。

**定理 3（广义粒子数守恒通道的同时相似反厄米化充要判据）**  固定 $\beta>0$。存在有限阈值 $\mu_c$，使得当 $\mu<\mu_c$ 时，对**任意**时间片数 $L_\tau\ge1$ 及所有实辅助场构型 $\phi$ 都有 $\operatorname{Tr}|\hat U(\phi)|<\infty$，**当且仅当**存在同一个可逆矩阵 $S\in GL(N,\mathbb C)$，将所有辅助场单粒子矩阵同时相似变换为反厄米矩阵：
$$
(S^{-1}B_\gamma S)^\dagger=-(S^{-1}B_\gamma S)\qquad(\gamma=1,\dots,M).
$$
等价的线性检验形式为：存在正定厄米矩阵 $\eta=(SS^\dagger)^{-1}\succ0$，满足线性方程组
$$
B_\gamma^\dagger\eta+\eta B_\gamma=0\qquad(\gamma=1,\dots,M).
$$

此外，只要上述 $S$ 存在，设 $\lambda_{\min}$ 为厄米矩阵 $\frac12\bigl[S^{-1}h_{\rm kin}S+(S^{-1}h_{\rm kin}S)^\dagger\bigr]$ 的最小本征值（特别地，若 $[h_{\rm kin},S]=0$ 且 $h_{\rm kin}$ 厄米，则 $\lambda_{\min}$ 就是裸能带底 $\epsilon_{\min}$），则显式参数区间
$$
\mu<\lambda_{\min}-\frac{1}{\beta}\ln\bigl(\|S\|\,\|S^{-1}\|\bigr)
$$
直接保证任意 $L_\tau\ge1$ 与任意构型 $\phi$ 的玻色迹一致绝对收敛。

#### 先预备单构型的奇异值关系

对任意固定的单粒子矩阵 $\mathcal B$，作奇异值分解 $\mathcal B=U\operatorname{diag}(s_1,\dots,s_N)V^\dagger$（$s_1\ge\dots\ge s_N\ge0$）。单粒子幺正矩阵 $U,V$ 在多体 Fock 空间诱导幺正变换，不改变多体算符的奇异值。在对角基底下，占据数为 $(n_1,\dots,n_N)$ 的 Fock 态获得的奇异值恰好是 $\prod_{j=1}^N s_j^{n_j}$。对全部非负整数占据求和：
$$
\operatorname{Tr}|\hat U|=\sum_{n_1,\dots,n_N\ge0}\prod_{j=1}^{N}s_j^{n_j}=\prod_{j=1}^{N}\frac{1}{1-s_j}\qquad(\text{当且仅当 }s_1=\|\mathcal B\|<1\text{ 时有限}).
$$
这只是证明中用来衔接单粒子与多体空间的桥梁，最终的定理 3 完全不需要对具体构型计算 $\|\mathcal B(\phi)\|$。

#### 充分性与显式化学势界的证明

设 $\widetilde B_\gamma=S^{-1}B_\gamma S$ 满足 $\widetilde B_\gamma^\dagger=-\widetilde B_\gamma$，则对一切实参数 $t$，$\mathrm e^{t\widetilde B_\gamma}$ 均为幺正矩阵，其算符范数（最大奇异值）恒等于 $1$。对完整传播矩阵作相似变换，相邻时间片与相邻通道之间的 $S$ 和 $S^{-1}$ 全部相消：
$$
S^{-1}\mathcal B_{L_\tau}(\phi)S
=\mathrm e^{\beta\mu}\prod_{\ell=1}^{L_\tau}\left(\mathrm e^{-\Delta\tau S^{-1}h_{\rm kin}S}\prod_{\gamma=1}^{M}\mathrm e^{\sqrt{\Delta\tau}\,\phi_{\gamma\ell}\widetilde B_\gamma}\right).
$$
记 $K_S=S^{-1}h_{\rm kin}S$。对任意单粒子向量 $\bm v(0)$，令 $\bm v(\tau)=\mathrm e^{-\tau K_S}\bm v(0)$，求模方对 $\tau$ 的导数：
$$
\frac{\mathrm d}{\mathrm d\tau}\|\bm v(\tau)\|^2
=-\bm v(\tau)^\dagger(K_S+K_S^\dagger)\bm v(\tau)
\le -2\lambda_{\min}\|\bm v(\tau)\|^2.
$$
积分得到 $\|\mathrm e^{-\Delta\tau K_S}\|\le\mathrm e^{-\Delta\tau\lambda_{\min}}$。把各幺正场因子（范数均为 $1$）与 $L_\tau$ 个自由因子依次相乘，利用 $\sum_{\ell=1}^{L_\tau}\Delta\tau=\beta$，有
$$
\|S^{-1}\mathcal B_{L_\tau}(\phi)S\|\le\mathrm e^{\beta(\mu-\lambda_{\min})}.
$$
再左乘 $S$、右乘 $S^{-1}$ 回到原基底，即得与构型 $\phi$ 及切片数 $L_\tau$ 均无关的一致上界：
$$
\|\mathcal B_{L_\tau}(\phi)\|\le\|S\|\,\|S^{-1}\|\,\mathrm e^{\beta(\mu-\lambda_{\min})}\equiv c.
$$
只要 $\mu<\lambda_{\min}-\frac{1}{\beta}\ln(\|S\|\,\|S^{-1}\|)$，就有 $c<1$，从而每个构型的多体迹范数满足 $\operatorname{Tr}|\hat U(\phi)|\le(1-c)^{-N}<\infty$。

#### 必要性证明与非共同相似变换的参量泵浦失稳

为看清为何所有通道必须**共享同一个** $S$，先考察一个直观的两模反例。在两个玻色模式 $\hat b,\hat c$ 上取
$$
\hat V_1=r\hat b^\dagger\hat c-r^{-1}\hat c^\dagger\hat b,\qquad
\hat V_2=r^{-1}\hat b^\dagger\hat c-r\hat c^\dagger\hat b\qquad(r>1).
$$
两者相加给出完全厄米的相互作用 $-\frac12(\hat V_1^2+\hat V_2^2)=2\hat n_b\hat n_c+\hat n_b+\hat n_c-\frac12(r^2+r^{-2})[(\hat b^\dagger)^2\hat c^2+(\hat c^\dagger)^2\hat b^2]$，且每个通道都保持普通时间反演 $\Theta=\mathcal K$（实系数）。单独看每个通道，$B_1=\left(\begin{smallmatrix}0&r\\-r^{-1}&0\end{smallmatrix}\right)$ 与 $B_2=\left(\begin{smallmatrix}0&r^{-1}\\-r&0\end{smallmatrix}\right)$ 各自满足 $B_\gamma^2=-I_2$，单通道指数 $\mathrm e^{tB_\gamma}=\cos t\,I_2+\sin t\,B_\gamma$ 在整条实轴上有界。然而 $B_1$ 需要的重标度矩阵是 $\operatorname{diag}(r^{1/2},r^{-1/2})$，$B_2$ 需要的则是 $\operatorname{diag}(r^{-1/2},r^{1/2})$，二者不相容。在同一个时间片内取两个辅助场使旋转角分别为 $+\pi/2$ 与 $-\pi/2$，单粒子乘积立即给出参量泵浦：
$$
\mathrm e^{(\pi/2)B_1}\mathrm e^{(-\pi/2)B_2}
=\begin{pmatrix}0&r\\-r^{-1}&0\end{pmatrix}
 \begin{pmatrix}0&-r^{-1}\\r&0\end{pmatrix}
=\begin{pmatrix}r^2&0\\0&r^{-2}\end{pmatrix}.
$$
第二步先把 $\hat b$ 模振幅放大 $r$ 倍转入 $\hat c$ 模，第一步再把 $\hat c$ 模放大 $r$ 倍转回 $\hat b$ 模，一个时间片净放大 $r^2$ 倍。重复 $L_\tau$ 个时间片后，$\hat b$ 模本征值达到 $\mathrm e^{\beta\mu}r^{2L_\tau}$。无论化学势 $\mu$ 取多负的有限值，只要加密切片使 $L_\tau\ge|\beta\mu|/(2\ln r)$，该本征值就会穿过 $1$ 并趋于无穷，导致玻色迹发散。

现在给出一般情形的严格必要性证明。设某个有限 $\mu$ 对一切 $L_\tau\ge1$ 保证所有构型满足 $\|\mathcal B_{L_\tau}(\phi)\|<1$。任取有限多个辅助场因子的乘积
$$
g=\mathrm e^{t_1B_{\gamma_1}}\mathrm e^{t_2B_{\gamma_2}}\cdots\mathrm e^{t_kB_{\gamma_k}}\qquad(t_1,\dots,t_k\in\mathbb R).
$$
取 $L_\tau>k$，把这 $k$ 个因子依次安排在最右侧的 $k$ 个时间片（第 $j$ 个对应时间片只打开通道 $\gamma_j$，令实场取 $\phi=t_j/\sqrt{\Delta\tau}$，其余场全取零），前 $L_\tau-k$ 个时间片的辅助场全部置零。对每个 $L_\tau>k$ 都有 $\|\mathcal B_{L_\tau}(\phi)\|<1$。令 $L_\tau\to\infty$（$\Delta\tau=\beta/L_\tau\to0$），最后 $k$ 片之间的自由因子 $\mathrm e^{-\Delta\tau(h_{\rm kin}-\mu I_N)}\to I_N$，前 $L_\tau-k$ 片的自由乘积趋于 $\mathrm e^{-\beta(h_{\rm kin}-\mu I_N)}$，取极限得到
$$
\bigl\|\mathrm e^{-\beta(h_{\rm kin}-\mu I_N)}g\bigr\|\le1
\quad\Longrightarrow\quad
\|g\|\le\bigl\|\mathrm e^{\beta(h_{\rm kin}-\mu I_N)}\bigr\|\equiv C<\infty.
$$
常数 $C$ 与乘积长度 $k$、通道指标及参数 $t_j$ 均无关。由于实辅助场可以反号，所有形如 $g$ 的矩阵构成一个群 $G_{\rm HS}$，每个元素的逆矩阵 $g^{-1}\in G_{\rm HS}$ 同样满足 $\|g^{-1}\|\le C$，故对任意向量 $\bm v$ 有 $C^{-1}\|\bm v\|\le\|g\bm v\|\le C\|\bm v\|$。因此 $G_{\rm HS}$ 在 $GL(N,\mathbb C)$ 中的闭包 $\overline{G_{\rm HS}}$ 是有界闭子群（紧矩阵群）。在紧群 $\overline{G_{\rm HS}}$ 上对正定矩阵 $g^\dagger g$ 取归一化不变平均（Haar 积分），定义
$$
\eta=\int_{\overline{G_{\rm HS}}}g^\dagger g\,\mathrm d\mu_{\rm Haar}(g).
$$
由 $g^\dagger g\succeq C^{-2}I_N$ 可知 $\eta$ 是严格正定的厄米矩阵。不变测度的右平移不变性保证对任意 $u\in G_{\rm HS}$ 都有 $u^\dagger\eta u=\eta$。取 $u=\mathrm e^{tB_\gamma}$ 并在 $t=0$ 处求导，即得 $B_\gamma^\dagger\eta+\eta B_\gamma=0$。最后取正定平方根逆矩阵 $S=\eta^{-1/2}$，两边左乘 $S^\dagger$、右乘 $S$，即证得 $(S^{-1}B_\gamma S)^\dagger=-(S^{-1}B_\gamma S)$。定理 3 证毕。

---

## 4. 超出反厄米条件的具体物理模型与 $\Theta^2=\pm I$ 对称性约束

定理 3 表明，在固定温度下，“辅助场项反厄米”并非全构型迹收敛的必要条件。下面先用最简单的两模系统展示非反厄米通道如何合成厄米排斥相互作用并实现全构型收敛，再证明时间反演对称性对厄米物理模型施加的一条关键选择定则，最后给出同时满足 $\Theta^2=-I$ 时间反演对称性、真正无符号问题的完整物理模型及其精确收敛阈值。

### 4.1 最简两模排斥模型（仅检验迹收敛）

取两个玻色模式 $\hat b,\hat c$，考虑普通的轨道间密度排斥哈密顿量
$$
\hat H=(\epsilon+g)(\hat n_b+\hat n_c)+2g\,\hat n_b\hat n_c,\qquad \epsilon>0,\quad g>0.
$$
固定实参数 $r>1$，引入两个非反厄米的二次型通道：
$$
\hat V_1=r\hat b^\dagger\hat c-r^{-1}\hat c^\dagger\hat b,\qquad
\hat V_2=\mathrm i\bigl(r\hat b^\dagger\hat c+r^{-1}\hat c^\dagger\hat b\bigr).
$$
直接展开两者的平方：
$$
\begin{aligned}
\hat V_1^2&=r^2(\hat b^\dagger)^2\hat c^2+r^{-2}(\hat c^\dagger)^2\hat b^2-(\hat b^\dagger\hat c\hat c^\dagger\hat b+\hat c^\dagger\hat b\hat b^\dagger\hat c),\\
\hat V_2^2&=-r^2(\hat b^\dagger)^2\hat c^2-r^{-2}(\hat c^\dagger)^2\hat b^2-(\hat b^\dagger\hat c\hat c^\dagger\hat b+\hat c^\dagger\hat b\hat b^\dagger\hat c).
\end{aligned}
$$
破坏厄米性的双粒子跃迁项 $\pm r^2(\hat b^\dagger)^2\hat c^2$ 与 $\pm r^{-2}(\hat c^\dagger)^2\hat b^2$ 在两通道求和中精确抵消，而混合项给出 $\hat b^\dagger\hat c\hat c^\dagger\hat b+\hat c^\dagger\hat b\hat b^\dagger\hat c=2\hat n_b\hat n_c+\hat n_b+\hat n_c$。因此该厄米哈密顿量恒等于
$$
\hat H=\epsilon(\hat n_b+\hat n_c)-\frac{g}{2}(\hat V_1^2+\hat V_2^2).
$$
在单粒子基底 $(\hat b,\hat c)^{\mathsf T}$ 中，两个通道的矩阵共享同一个对角变换 $S=\operatorname{diag}(r^{1/2},r^{-1/2})$：
$$
S^{-1}B_1S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
S^{-1}B_2S=\begin{pmatrix}0&\mathrm i\\\mathrm i&0\end{pmatrix},
$$
二者同时反厄米，且 $\|S\|\,\|S^{-1}\|=r$。由定理 3（及下节相同的交换态下界），该分解全构型收敛的精确充要条件为 $\beta\epsilon>\ln r$。当 $1<r<\mathrm e^{\beta\epsilon}$ 时，两个辅助场通道均非反厄米，而所有辅助场构型的玻色迹都绝对收敛。

### 4.2 $\Theta^2=+I$ 厄米模型的反厄米刚性定理

上述两模例子中，$\hat V_1$ 为实系数而 $\hat V_2$ 含纯虚系数 $\mathrm i$，破坏了时间反演对称性。一个自然的问题是：能否在不引入自旋 Kramers 简并、仅使用 $\Theta^2=+I$ 的物理时间反演对称性时，也为厄米相互作用构造非反厄米的收敛 HS 分解？答案是否定的。

**定理 4（$\Theta^2=+I$ 厄米相互作用的反厄米刚性）**  设粒子数守恒的相互作用算符 $\hat H_{\mathrm{int}}=-\frac12\sum_{\gamma=1}^M(\hat{\bm a}^\dagger B_\gamma\hat{\bm a})^2$ 的四次相互作用部分为厄米算符。若所有通道保持同一个满足 $\Theta^2=+I$ 的物理反幺正时间反演 $\Theta$，且满足定理 3 的同时相似反厄米化条件，则每个 $B_\gamma$ 在原正交归一基底下必定已经严格反厄米，$B_\gamma^\dagger=-B_\gamma$。

**证明。** 物理反幺正时间反演在单粒子空间由幺正矩阵 $U\in U(N)$ 表示（$\Theta\hat{\bm a}\Theta^{-1}=U\hat{\bm a}$）。条件 $\Theta^2=+I$ 给出 $U^*U=I_N$，结合幺正性 $U^\dagger U=I_N$ 可知 $U^{\mathsf T}=U$（复对称幺正矩阵）。对 $U$ 的实部与虚部同时实正交对角化后取半相位（Autonne–Takagi 分解），存在单粒子幺正矩阵 $W\in U(N)$ 使 $U=W^{\mathsf T}W$。作保持玻色对易关系与厄米共轭的幺正基变换 $\hat{\bm a}'=W^*\hat{\bm a}$，在该正交归一基底下，$\Theta$ 化为逐分量复共轭 $\mathcal K$。各通道保持 $\Theta$ 不变意味着变换后的矩阵 $B'_\gamma$ 全为**实矩阵**。

由定理 3，存在正定厄米矩阵 $\eta'\succ0$ 使 $(B'_\gamma)^{\mathsf T}\eta'+\eta'B'_\gamma=0$。因为 $B'_\gamma$ 为实矩阵，取该等式的逐元素实部即得 $(B'_\gamma)^{\mathsf T}\operatorname{Re}\eta'+\operatorname{Re}\eta'\,B'_\gamma=0$，其中 $\operatorname{Re}\eta'$ 是实对称正定矩阵（对任意非零实向量 $\bm x$，$\bm x^{\mathsf T}(\operatorname{Re}\eta')\bm x=\bm x^\dagger\eta'\bm x>0$）。再作一次实正交基变换 $O\in O(N)$ 将 $\operatorname{Re}\eta'$ 对角化为 $\operatorname{diag}(d_1,\dots,d_N)$（$d_i>0$）。实正交变换同时保持基底正交归一性（厄米共轭不变）和 $\Theta=\mathcal K$（变换后的矩阵 $\widetilde B_\gamma=O^{\mathsf T}B'_\gamma O$ 仍为实矩阵），且逐分量给出
$$
d_i\widetilde B_{\gamma,ij}+d_j\widetilde B_{\gamma,ji}=0
\quad\Longrightarrow\quad
\widetilde B_{\gamma,ji}=-\frac{d_i}{d_j}\widetilde B_{\gamma,ij}.
$$
另一方面，考察双粒子态 $|2_i\rangle=\frac1{\sqrt2}(\hat a_i^\dagger)^2|0\rangle$ 与 $|2_j\rangle=\frac1{\sqrt2}(\hat a_j^\dagger)^2|0\rangle$（$i\ne j$）之间的矩阵元。正规排序后的一体项至多改变单个模式的占据数 $1$，对 $\langle 2_i|\cdots|2_j\rangle$ 无贡献；四次项中仅有 $(\hat a_i^\dagger)^2(\hat a_j)^2$ 贡献非零矩阵元 $2\sum_\gamma(\widetilde B_{\gamma,ij})^2$。四次相互作用厄米要求 $\langle 2_i|\hat H_{\mathrm{int}}|2_j\rangle=\overline{\langle 2_j|\hat H_{\mathrm{int}}|2_i\rangle}$，即
$$
\sum_{\gamma=1}^{M}(\widetilde B_{\gamma,ij})^2
=\sum_{\gamma=1}^{M}(\widetilde B_{\gamma,ji})^2
=\left(\frac{d_i}{d_j}\right)^2\sum_{\gamma=1}^{M}(\widetilde B_{\gamma,ij})^2.
$$
只要 $d_i\ne d_j$，就有 $(d_i/d_j)^2\ne1$，迫使 $\sum_\gamma(\widetilde B_{\gamma,ij})^2=0$。由于 $\widetilde B_{\gamma,ij}$ 是**实数**，平方和为零推出对所有 $\gamma$ 都有 $\widetilde B_{\gamma,ij}=0$。因此 $\widetilde B_\gamma$ 只能在 $d_i=d_j$ 的等权子空间内有非零元，从而满足 $\widetilde B_{\gamma,ji}=-\widetilde B_{\gamma,ij}$，即 $\widetilde B_\gamma^{\mathsf T}=-\widetilde B_\gamma$。历经的两次基变换 $W^*$ 与 $O$ 均为幺正矩阵，逆变换回原始基底即得 $B_\gamma^\dagger=-B_\gamma$。定理 4 证毕。

### 4.3 满足 $\Theta^2=-I$ 且无符号问题的非反厄米物理模型

定理 4 揭示了为何要得到既是厄米物理模型、又无符号问题、同时严格超出反厄米条件的例子，必须采用 $\Theta^2=-I$ 的 Kramers 时间反演：在四元数配对结构下，不同通道的复相位可以像 4.1 节那样抵消非厄米双粒子跃迁项，同时保持同一个反幺正对称性。

考虑两个轨道 $a,b$，每个轨道包含自旋向上、向下两个分量，组成四模玻色系统：$\hat a=(\hat a_\uparrow,\hat a_\downarrow)^{\mathsf T}$，$\hat b=(\hat b_\uparrow,\hat b_\downarrow)^{\mathsf T}$，轨道粒子数算符为 $\hat n_a=\hat a^\dagger\hat a$，$\hat n_b=\hat b^\dagger\hat b$，总粒子数 $\hat n=\hat n_a+\hat n_b$。取排斥相互作用哈密顿量
$$
\hat H=(\epsilon+2g)\hat n+2g\,\hat n_a\hat n_b,\qquad \epsilon>0,\quad g>0.
$$
固定实参数 $r>1$。对四个四元数基矩阵 $q\in\mathcal Q=\{I_2,\mathrm i\sigma_x,\mathrm i\sigma_y,\mathrm i\sigma_z\}$，定义轨道间跃迁算符 $\hat L_q=\hat a^\dagger q\hat b$，并引入四个非反厄米二次型通道：
$$
\hat V_q=r\hat L_q-r^{-1}\hat L_q^\dagger\qquad(q\in\mathcal Q).
$$
当 $r>1$ 时，$\hat V_q+\hat V_q^\dagger=(r-r^{-1})(\hat L_q+\hat L_q^\dagger)\ne0$，四个通道均非反厄米。

1. **精确恢复厄米排斥相互作用。** 利用 Pauli 矩阵完备关系：
   $$
   \sum_{q\in\mathcal Q}q_{\alpha\beta}q_{\mu\nu}=2(\delta_{\alpha\beta}\delta_{\mu\nu}-\delta_{\alpha\nu}\delta_{\beta\mu}),\qquad
   \sum_{q\in\mathcal Q}q_{\alpha\beta}\overline{q_{\mu\nu}}=2\delta_{\alpha\mu}\delta_{\beta\nu}.
   $$
   将第一个恒等式与玻色算符 $\hat a_\alpha^\dagger\hat a_\mu^\dagger\hat b_\beta\hat b_\nu$ 收缩，由于玻色算符对易（$\hat b_\beta\hat b_\nu=\hat b_\nu\hat b_\beta$），括号内两项精确抵消，故 $\sum_{q\in\mathcal Q}\hat L_q^2=0$，同理 $\sum_{q\in\mathcal Q}(\hat L_q^\dagger)^2=0$。用第二个恒等式计算交叉项，得到 $\sum_{q\in\mathcal Q}\hat L_q\hat L_q^\dagger=2\sum_{\alpha,\beta}\hat a_\alpha^\dagger\hat a_\alpha\hat b_\beta\hat b_\beta^\dagger=2\hat n_a(\hat n_b+2)$，以及 $\sum_{q\in\mathcal Q}\hat L_q^\dagger\hat L_q=2\hat n_b(\hat n_a+2)$。合起来与参数 $r$ 完全无关：
   $$
   -\frac12\sum_{q\in\mathcal Q}\hat V_q^2=2\hat n_a\hat n_b+2\hat n
   \quad\Longrightarrow\quad
   \hat H=\epsilon\hat n-\frac{g}{2}\sum_{q\in\mathcal Q}\hat V_q^2.
   $$

2. **保持 $\Theta^2=-I$ 时间反演对称性。** 在两轨道的自旋内态上定义同一个物理时间反演 $\Theta=\mathrm i\sigma_y\mathcal K$（满足 $\Theta^2=-I$）。四个矩阵 $q\in\mathcal Q$ 均满足 $(\mathrm i\sigma_y)q^*(\mathrm i\sigma_y)^{-1}=q$，所以每个 $\hat L_q$、$\hat L_q^\dagger$ 以及实系数线性组合 $\hat V_q$ 都在 $\Theta$ 下严格不变。用四个独立实高斯辅助场对各通道逐时间片作 HS 变换，每个固定场构型都保持 $\Theta$。

3. **精确收敛阈值与无符号正权重。** 在单粒子基底 $(\hat a_\uparrow,\hat a_\downarrow,\hat b_\uparrow,\hat b_\downarrow)^{\mathsf T}$ 中，四个通道共享变换矩阵 $S=\operatorname{diag}(r^{1/2}I_2,r^{-1/2}I_2)$：
   $$
   B_q=\begin{pmatrix}0&rq\\-r^{-1}q^\dagger&0\end{pmatrix}
   =S\begin{pmatrix}0&q\\-q^\dagger&0\end{pmatrix}S^{-1}.
   $$
   中间矩阵反厄米，故任意切片数 $L_\tau\ge1$ 下的完整单粒子传播矩阵必有形式
   $$
   \mathcal B(\phi)=\mathrm e^{-\beta\epsilon}S\,V(\phi)\,S^{-1},\qquad V(\phi)\in U(4).
   $$
   由于 $\|S\|\,\|S^{-1}\|=r$，对一切构型都有 $\|\mathcal B(\phi)\|\le r\mathrm e^{-\beta\epsilon}$。反之，仅在一个时间片打开 $q=I_2$ 通道，取旋转角为 $\pi/2$、其余场为零，此时 $V(\phi)=\left(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\right)$ 将 $b$ 轨道完全旋入 $a$ 轨道，$\mathcal B(\phi)=\left(\begin{smallmatrix}0&r\mathrm e^{-\beta\epsilon}I_2\\-r^{-1}\mathrm e^{-\beta\epsilon}I_2&0\end{smallmatrix}\right)$ 的最大奇异值恰好达到上界 $c=r\mathrm e^{-\beta\epsilon}$。把 $n$ 个玻色子放入 $b_\uparrow$ 模式，该扇区的迹范数至少为 $c^n$，对 $n\ge0$ 求和在 $c\ge1$（含等号边界 $c=1$）时发散。由此得到对任意 $L_\tau\ge1$ 精确成立的充要阈值：
   $$
   \boxed{\text{全构型玻色迹绝对收敛}\quad\Longleftrightarrow\quad\beta\epsilon>\ln r.}
   $$
   例如固定 $\beta\epsilon=\ln 3$ 并取 $r=2$，则四个辅助场通道均带有非零厄米部分，同时所有辅助场构型的迹一致绝对收敛（$c=2/3<1$），零场权重 $W(0)=(1-1/3)^{-4}>0$，且共同的 $\Theta^2=-I$ 对称性保证所有构型权重严格为正，$W(\phi)>0$。

4. **加入轨道间跃迁以及失稳后的极点发散。** 若在自由项中再加入轨道间跃迁 $-t_{\rm hop}(\hat a^\dagger\hat b+\hat b^\dagger\hat a)$（$0<t_{\rm hop}<\epsilon$），此时 $[h_{\rm kin},S]\ne0$。直接计算 $\frac12[S^{-1}h_{\rm kin}S+(S^{-1}h_{\rm kin}S)^\dagger]$ 的最小本征值得 $\lambda_{\min}=\epsilon-\frac12(r+r^{-1})t_{\rm hop}$。根据定理 3，只要 $\beta\bigl[\epsilon-\frac12(r+r^{-1})t_{\rm hop}\bigr]>\ln r$，所有构型依然严格迹收敛且 $W(\phi)>0$。相反，当 $r$ 增大并越过阈值后，$[h_{\rm kin},S]\ne0$ 使 $\mathcal B(\phi)$ 的 Kramers 简并实本征值对穿过 $+1$，在辅助场空间中形成不可积的二阶实极点面 $|1-\lambda|^{-2}\sim(x-x_0)^{-2}$，此时连形式行列式权重的辅助场积分也会发散。

5. **含显式配对项的推广。** 对上述四模系统整体作保 $\Theta$ 的幺正单模压缩变换 $\hat d_\alpha=\cosh\zeta\,\hat a_\alpha+\sinh\zeta\,\hat a_\alpha^\dagger$（$\zeta\ne0$，对 $b$ 轨道作同样变换），用原算符写出哈密顿量与 $\hat V_q$。此时 $\hat H_0$ 与 $\hat V_{I_2}$ 中均出现显式的玻色子对产生与对湮灭项 $(\hat a^\dagger)^2+\hat a^2$ 和 $\hat a^\dagger\hat b^\dagger+\hat a\hat b$，各通道仍非反厄米，而整个多体演化仅相差一个全局幺正共轭，故迹收敛阈值仍精确为 $\beta\epsilon>\ln r$，且所有构型权重保持严格为正。

---

## 5. 与收缩半群构想的联系

合作者魏忠超在笔记（[原始手稿 PDF](references/03_wei_semigroup_conjecture_original.pdf)）中从物理度规 $\eta_{\rm ph}=\operatorname{diag}(I_N,-I_N)$ 定义的收缩半群出发分析同一问题，包含两条核心命题：
1. **单构型判据**：固定构型 $\phi$ 的完整 Nambu 传播矩阵 $\mc M(\phi)$ 满足严格物理收缩不等式 $\eta_{\rm ph}-\mc M(\phi)^\dagger\eta_{\rm ph}\mc M(\phi)\succ0$ 时权重有限，否则发散。这一定理对良定的无源高斯传播完全成立（初等证明见附录 A），粒子数守恒时即化为完整单粒子传播矩阵最大奇异值 $\|\mc B(\phi)\|<1$。
2. **从系综有限性反推构型收缩性的猜想**：手稿猜测若无符号问题（$W(\phi)>0$）且巨正则物理配分函数 $Z<\infty$，则所有构型都必须落入 $\eta_{\rm ph}$ 收缩半群内部，并进一步猜测加入 $\Theta^2=\pm I$ 后对应两类标准玻色收缩半群（即 [BosonicContractionSemigroups.md](../../note/BosonicContractionSemigroups.md) 中的两类标准型，要求**每个时间片**都满足 $\eta_{\rm ph}$ 收缩）。

将手稿思路与前四节的定理对照，可以清晰分辨其中成立的部分与两处关键边界：
- **单时间片收缩与完整乘积收缩的区别**。要求**每个时间片**对任意实辅助场都留在物理度规 $\eta_{\rm ph}$ 的收缩半群中，等价于定理 2 的 $A_\gamma^\dagger\eta_{\rm ph}+\eta_{\rm ph}A_\gamma=0$，即辅助场项严格反厄米。然而第 4.3 节在 $1<r<\mathrm e^{\beta\epsilon}$ 的可解模型已经证明：在固定温度下，单个辅助场时间片可以离开 $\eta_{\rm ph}$ 半群（改为保持重标度度规 $\tilde\eta=\operatorname{diag}(r^{-1}I_2,rI_2,-rI_2,-r^{-1}I_2)$），而依靠自由热演化的压制，**完整乘积** $\mc M(\phi)$ 依然对每一个构型都严格落入物理度规 $\eta_{\rm ph}$ 的收缩半群内部。
- **零测度边界构型与可积奇点**。正权重积分 $Z=\int\mathcal D\phi\,P_{\rm HS}(\phi)W(\phi)<\infty$ 只能排除**正测度**的发散集合，无法排除零测度的半群边界触碰。具体例子有两个：其一是第 4.3 节模型恰取临界温度 $\beta\epsilon=\ln r$ 时，物理配分函数与平均粒子数均有限，几乎所有构型满足 $\|\mc B(\phi)\|<1$，但轨道完全交换的零测度子流形恰触及半群边界 $\|\mc B(\phi)\|=1$，失去迹类收敛；其二是 [BAFQMC_Renormalizability_zh.tex](../../note/BAFQMC_Renormalizability_zh.tex) 第 2 节的原子极限自旋通道分解 $\hat H=\frac U2\hat N(\hat N+2)=2U(\hat S_x^2+\hat S_y^2+\hat S_z^2)$，所有构型的 $\mc B(\phi)\in SU(2)$ 恒落在半群边界上（裸迹处处发散），行列式权重 $W(\phi)=[4\sin^2(\theta/2)]^{-1}>0$ 在三维旋转群单位元处虽有极点，但极点附近与三维体积元 $\theta^2\,\mathrm d\theta$ 相乘可积，积分后仍精确恢复有限的物理配分函数 $Z<\infty$。

因此，仅靠物理模型的 $Z<\infty$ 与权重非负并不能自动推导出逐构型裸迹收敛；要保证每个构型的实际玻色迹都有限，必须直接检验第 2、3 节给出的生成元判据。

---

## 附录 A：单构型迹类收敛与 Nambu 物理收缩不等式的初等推导

设 $\hat U$ 是有限模式 Fock 空间上良定的非零无源高斯演化算符，其 Nambu 传播矩阵 $M\in Sp(2N,\mathbb C)$ 由 $\hat\chi\hat U=\hat U M\hat\chi$ 定义，分块记为 $M=\left(\begin{smallmatrix}P&Q\\R&S\end{smallmatrix}\right)$。下面用相干态高斯积分证明：
$$
\operatorname{Tr}|\hat U|<\infty
\quad\Longleftrightarrow\quad
\eta_{\rm ph}-M^\dagger\eta_{\rm ph}M\succ0,
\qquad \eta_{\rm ph}=\begin{pmatrix}I_N&0\\0&-I_N\end{pmatrix}.
$$

采用未归一化相干态 $|\bm w)_{\rm un}=\mathrm e^{\hat{\bm a}^\dagger\bm w}|0\rangle$，湮灭算符与产生算符在其上的作用分别为 $\hat{\bm a}|\bm w)_{\rm un}=\bm w|\bm w)_{\rm un}$ 与 $\hat{\bm a}^\dagger|\bm w)_{\rm un}=\partial_{\bm w}|\bm w)_{\rm un}$。记核函数 $K(\bar{\bm z},\bm w)=(\bm z|_{\rm un}\hat U|\bm w)_{\rm un}$，算符关系 $\hat\chi\hat U=\hat U M\hat\chi$ 化为一阶偏微分方程组：
$$
\begin{pmatrix}\partial_{\bar{\bm z}}\\\bar{\bm z}\end{pmatrix}K(\bar{\bm z},\bm w)
=\begin{pmatrix}P&Q\\R&S\end{pmatrix}
 \begin{pmatrix}\bm w\\\partial_{\bm w}\end{pmatrix}K(\bar{\bm z},\bm w).
$$
若 $S$ 不可逆，取非零向量 $\bm v\in\ker(S^{\mathsf T})$ 与第二行作内积，得到 $\bm v^{\mathsf T}(\bar{\bm z}-R\bm w)K(\bar{\bm z},\bm w)=0$，由于非零解析函数不能在全空间与非零线性函数相乘恒为零，$S$ 必然可逆。由第二行解出 $\partial_{\bm w}K=(S^{-1}\bar{\bm z}-S^{-1}R\bm w)K$，代入第一行并利用正则条件 $P-QS^{-1}R=S^{-\mathsf T}$，积分即得高斯核：
$$
K(\bar{\bm z},\bm w)=c_0\exp\!\left[\frac12\begin{pmatrix}\bar{\bm z}\\\bm w\end{pmatrix}^{\mathsf T}F\begin{pmatrix}\bar{\bm z}\\\bm w\end{pmatrix}\right],
\qquad
F=\begin{pmatrix}QS^{-1}&S^{-\mathsf T}\\S^{-1}&-S^{-1}R\end{pmatrix}=F^{\mathsf T}.
$$

若 $\operatorname{Tr}|\hat U|<\infty$，则 Hilbert–Schmidt 范数平方 $\operatorname{Tr}(\hat U^\dagger\hat U)\le(\operatorname{Tr}|\hat U|)^2<\infty$。插入两次归一化相干态完备性关系，有
$$
\operatorname{Tr}(\hat U^\dagger\hat U)
=\int\frac{\mathrm d^{2N}\bm z}{\pi^N}\int\frac{\mathrm d^{2N}\bm w}{\pi^N}
|c_0|^2\exp\!\left[-|\bm z|^2-|\bm w|^2+\operatorname{Re}\!\left(\bm\zeta^{\mathsf T}F\bm\zeta\right)\right]<\infty,
\qquad \bm\zeta=\begin{pmatrix}\bar{\bm z}\\\bm w\end{pmatrix}.
$$
这一 $4N$ 维实高斯积分收敛当且仅当指数中的实二次型严格负定，等价于对称复矩阵 $F$ 的最大奇异值严格小于 $1$，即 $I_{2N}-F^\dagger F\succ0$。引入可逆分块矩阵 $T=\left(\begin{smallmatrix}R&S\\I_N&0\end{smallmatrix}\right)$，利用正则关系 $P^{\mathsf T}S-R^{\mathsf T}Q=I_N$ 与 $P-QS^{-1}R=S^{-\mathsf T}$ 直接相乘，即得恒等式
$$
T^\dagger(I_{2N}-F^\dagger F)T=\eta_{\rm ph}-M^\dagger\eta_{\rm ph}M.
$$
因此 $\operatorname{Tr}|\hat U|<\infty$ 必然推出 $\eta_{\rm ph}-M^\dagger\eta_{\rm ph}M\succ0$。反之，若 $\eta_{\rm ph}-M^\dagger\eta_{\rm ph}M\succ0$，作用在形如 $(0,\bm w)^{\mathsf T}$ 的向量上给出 $S^\dagger S\succ I_N+R^\dagger R\succeq I_N$，故 $S$ 可逆，且由上式知 $\|F\|<1$。选取满足 $\|F\|<u^2<1$ 的常数 $u\in(0,1)$，将 $F$ 的各块按 $\operatorname{diag}(uI_N,uI_N)$ 缩放后的矩阵 $\widetilde F$ 仍满足 $\|\widetilde F\|=\|F\|/u^2<1$，对应平方可积的 Hilbert–Schmidt 算符 $\widetilde U$；而在 $\widetilde U$ 左右两端分别乘上迹类的自由数算符热因子 $u^{\hat N}$ 恰好恢复原核函数 $\hat U=u^{\hat N}\widetilde U u^{\hat N}$。迹类算符与有界算符的乘积仍为迹类，故 $\operatorname{Tr}|\hat U|<\infty$。
