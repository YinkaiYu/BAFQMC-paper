# 辅助场反厄米条件的充要性边界、物理度规与现有材料评析

来源：Gemini 4 Carbon 讲解会话（2026 年 12 月 4 日）；由 Gemini 4 Neon 重写展开（2026 年 12 月 9 日）

在连续辅助场表示中，若从零场到任意目标构型的路径上玻色迹始终绝对收敛，且零场配分函数为正，那么所有时间片共有的一个满足 $\Theta^2=\pm I$ 的物理时间反演对称性（TRS）就足以保证每个构型的采样权重严格为正（见[时间反演判据笔记](../../../note/ConvergentBosonicTRS_zh.tex)）。要把这一结果变成量子蒙特卡洛（QMC）研究中直接可用的模型级判据，需要明确回答：**什么时候所有辅助场构型的玻色迹都收敛？**

[补充材料](../../../SM.tex)已经给出了一条简洁的充分条件：自由二次型 $\hat H_0$ 热稳定，且 Hubbard–Stratonovich（HS）变换引入的辅助场项全为反厄米算符（对应幺正辅助场传播）。本文以完全自包含、初等展开的方式依次回答四个问题：

1. 在平时使用的标准 HS 分解下，反厄米条件为什么就是**充要条件**（以及 $\hat O_\gamma^\dagger=\hat O_\gamma$ 与“单通道各自厄米”的关系）；
2. 如果放宽到允许单个通道非厄米、多通道求和才抵消成厄米相互作用，为什么在固定温度下存在超出反厄米的具体物理模型（完整展开计算双轨道 4 模式模型）；
3. 什么是**物理度规**与**收缩半群**，为什么反厄米条件等价于物理度规收缩半群，以及它与[参考 02](02_gpt_semigroup_metrics_zh.md) 中“保持正定厄米矩阵 $\eta_{\mathrm{sp}}$”条件的精确区别和三个局限；
4. 对本目录下[参考 01](01_gpt_hs_channels_zh.md)、[参考 02](02_gpt_semigroup_metrics_zh.md) 以及魏忠超[手稿原件](03_wei_semigroup_conjecture_original.pdf)与[分析稿 03](03_wei_semigroup_conjecture_zh.md) 的逐篇评析。

全文考虑有限个玻色模式（$N<\infty$）、无一次源项的二次型演化。对固定实辅助场构型 $\phi$ 的完整多体演化算符 $\hat U(\phi)=\prod_{\ell=1}^{L}\mathrm{e}^{\hat h_\ell(\phi_\ell)}$，“求迹收敛”指迹的绝对收敛 $\operatorname{Tr}|\hat U(\phi)|<\infty$（即 $\hat U(\phi)$ 的多体奇异值之和有限），保证求迹结果有限且与所选基底无关。

---

## 1. 标准单通道厄米 HS 分解：反厄米条件的初等充要证明

先明确常规 BAFQMC 的 HS 分解前提。将含化学势和正规排序单体修正的哈密顿量写成自由二次型与若干相互作用通道之和：

$$\hat H = \hat H_0 + \sum_\gamma \hat H_{\mathrm{int},\gamma}, \qquad \hat H_0^\dagger = \hat H_0.$$

在每个时间步 $\Delta\tau = \beta/L_\tau$，对每个通道 $\gamma$ 引入一个独立的实高斯辅助场 $\phi_{\ell\gamma}\in(-\infty,+\infty)$：

$$\mathrm{e}^{-\Delta\tau\hat H_{\mathrm{int},\gamma}}
= \int_{-\infty}^{\infty}\frac{\mathrm{d}\phi_{\ell\gamma}}{\sqrt{2\pi}}\,
  \mathrm{e}^{-\frac12\phi_{\ell\gamma}^2 + \phi_{\ell\gamma}\hat V_\gamma},$$

其中 $\hat V_\gamma$ 为玻色二次型算符，高斯积分给出 $\hat H_{\mathrm{int},\gamma} = -\frac{1}{2\Delta\tau}\hat V_\gamma^2$。

**这里的核心前提是：每个通道各自解耦一个厄米相互作用项，即 $\hat H_{\mathrm{int},\gamma}^\dagger = \hat H_{\mathrm{int},\gamma}$（等价于 $(\hat V_\gamma^2)^\dagger = \hat V_\gamma^2$）。** 例如常见的平方写法 $\hat H_{\mathrm{int}} = \sum_\gamma \lambda_\gamma \hat O_\gamma^2$（$\lambda_\gamma\in\mathbb{R}$，$\hat O_\gamma^\dagger=\hat O_\gamma$）自动满足这一前提：排斥通道 $\lambda_\gamma>0$ 给出反厄米的 $\hat V_\gamma=\mathrm{i}\sqrt{2\Delta\tau\lambda_\gamma}\,\hat O_\gamma$，吸引通道 $\lambda_\gamma<0$ 给出厄米的 $\hat V_\gamma=\sqrt{-2\Delta\tau\lambda_\gamma}\,\hat O_\gamma$。下面第 1.1 节还将说明，只要假定了单通道相互作用各自厄米，$\hat O_\gamma^\dagger=\hat O_\gamma$（或反厄米）本身就能推出来，无需额外假设。

**定理 1（标准单通道厄米 HS 的充要条件）。** 对任意给定的有限逆温 $\beta>0$ 和时间片数 $L_\tau\ge 1$，设每个辅助场通道各自解耦一个厄米相互作用项（$(\hat V_\gamma^2)^\dagger=\hat V_\gamma^2$）。那么所有实辅助场构型都满足 $\operatorname{Tr}|\hat U(\phi)|<\infty$，**当且仅当**：
1. 自由项热稳定，即 $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$（粒子数守恒时一体能量矩阵正定；含配对时所有 Bogoliubov 准粒子激发能严格为正）；
2. 所有非常数通道的辅助场算符严格反厄米，$\hat V_\gamma^\dagger = -\hat V_\gamma$（对平方写法 $\sum_\gamma\lambda_\gamma\hat O_\gamma^2$，即所有非标量通道满足 $\lambda_\gamma\ge 0$）。

下面分三步完整证明。

### 1.1 充分性与零场必要性

- **零场必要性**：令所有辅助场取零（$\phi=0$），所有 HS 因子化为 $\mathrm{e}^0=1$，完整传播算符就是 $\hat U(0)=\mathrm{e}^{-\beta\hat H_0}$。它为正自伴算符，$\operatorname{Tr}|\hat U(0)|=\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$ 是全构型收敛的直接必要条件。
- **充分性**：若 $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$，则单步自由传播 $T=\mathrm{e}^{-\Delta\tau\hat H_0}$ 在其正交归一能量本征基 $|a\rangle$ 下是对角的，本征值 $t_a>0$ 满足 $\sum_a t_a=\operatorname{Tr}T<\infty$ 且最大本征值 $t_{\max}<1$。当所有非常数 $\hat V_\gamma$ 严格反厄米时（纯虚常数仅贡献模长为 $1$ 的相位），每个时间片的辅助场演化算符 $V_\ell(\phi_\ell)$ 都是幺正算符，矩阵元满足 $|(V_\ell)_{ab}|\le 1$，算符范数 $\|V_\ell(\phi_\ell)\|=1$。利用迹范数不等式 $\|AB\|_1\le\|A\|_1\|B\|$，立刻得到与场构型无关的一致上界：
  $$\operatorname{Tr}|\hat U(\phi)|
  = \|T V_1(\phi_1) T V_2(\phi_2)\cdots T V_{L_\tau}(\phi_{L_\tau})\|_1
  \le \|T\|_1\,\|T\|^{L_\tau-1}
  = (\operatorname{Tr}T)\,t_{\max}^{L_\tau-1} < \infty.$$
  在 $|a\rangle$ 基中直接展开求迹同样得到 $|\operatorname{Tr}\hat U(\phi)|\le(\operatorname{Tr}T)^{L_\tau}<\infty$（见[补充材料](../../../SM.tex)式 (S80)）。

### 1.2 第一步必要性：单通道平方 $\hat V^2$ 为厄米 $\Longrightarrow$ 非常数二次型 $\hat V$ 要么严格厄米、要么严格反厄米

任取一个非常数二次型通道 $\hat V$，总可以唯一拆成厄米部分和反厄米部分：

$$\hat V = \hat A + \mathrm{i}\hat B, \qquad
\hat A = \frac{\hat V + \hat V^\dagger}{2}, \quad
\hat B = \frac{\hat V - \hat V^\dagger}{2\mathrm{i}},$$

其中 $\hat A$ 和 $\hat B$ 都是厄米二次型算符（$\hat A^\dagger=\hat A,\ \hat B^\dagger=\hat B$）。直接将 $\hat V$ 平方：

$$\hat V^2 = (\hat A + \mathrm{i}\hat B)^2 = (\hat A^2 - \hat B^2) + \mathrm{i}(\hat A\hat B + \hat B\hat A).$$

括号里的 $\hat A^2-\hat B^2$ 和 $\hat A\hat B+\hat B\hat A$ 都是厄米算符，因此取厄米共轭只改变中间 $\mathrm{i}$ 的符号：

$$(\hat V^2)^\dagger = (\hat A^2 - \hat B^2) - \mathrm{i}(\hat A\hat B + \hat B\hat A).$$

所以单通道厄米性 $(\hat V^2)^\dagger = \hat V^2$ **精确等价于反对易子为零**：

$$\hat A\hat B + \hat B\hat A = 0.$$

用归一化相干态 $|z\rangle$（满足 $\hat a_j|z\rangle = z_j|z\rangle$，$z\in\mathbb{C}^N$）检验上式：
1. 把 $\hat A,\hat B$ 化为正规排序（$\hat a^\dagger$ 在 $\hat a$ 左侧），它们在 $|z\rangle$ 中的期望值为二次多项式加常数：
   $$\langle z|\hat A|z\rangle = A_2(z) + c_A, \qquad \langle z|\hat B|z\rangle = B_2(z) + c_B,$$
   其中 $A_2(z), B_2(z)$ 是关于 $z,z^*$ 的齐次二次函数（例如 $\hat a^\dagger K\hat a + \frac12\hat a^\dagger\Delta(\hat a^\dagger)^\mathsf{T} + \mathrm{h.c.}$ 给出 $z^\dagger K z + \operatorname{Re}(z^\dagger\Delta z^*)$）。
2. 将 $z$ 放大 $R$ 倍，取相干态 $|R z\rangle$（$R>0$）。将乘积 $\hat A\hat B$ 化为正规排序时，四算符项直接就是正规排序乘积，在 $|R z\rangle$ 中的期望值等于 $R^4 A_2(z)B_2(z)$；移动算符时由对易子 $[\hat a_i,\hat a_j^\dagger]=\delta_{ij}$ 收缩出的剩余项最多含两个算符，在 $|R z\rangle$ 中的期望值至多按 $O(R^2)$ 增长。因此，
   $$0 = \langle R z|(\hat A\hat B + \hat B\hat A)|R z\rangle = 2R^4 A_2(z)B_2(z) + O(R^2).$$
   两边除以 $2R^4$ 并令 $R\to\infty$，得到
   $$A_2(z)\,B_2(z) = 0 \qquad (\forall z\in\mathbb{C}^N).$$
3. 若 $\hat A$ 的二次部分非零（$A_2\not\equiv 0$），则存在一点 $z_0$ 使 $A_2(z_0)\ne 0$。由连续性，$A_2(z)$ 在 $z_0$ 附近的一小块区域内处处非零，迫使 $B_2(z)$ 在这整块区域内恒为零。一个二次多项式在一整块区域上恒为零，其所有系数必全为零，即 $B_2\equiv 0$——也就是说 $\hat B$ 不含二次项，只能是实常数 $c_B$。
4. 把 $\hat B = c_B$ 代回 $\hat A\hat B + \hat B\hat A = 0$，得到 $2c_B\hat A = 0$。由于 $\hat A\ne 0$，只能有 $c_B=0$，即 $\hat B=0$，故 $\hat V=\hat A$ **严格厄米**。
5. 同理，若 $B_2\not\equiv 0$，则迫使 $\hat A=0$，故 $\hat V=\mathrm{i}\hat B$ **严格反厄米**。

这一步同时说明：在“每个通道各自解耦一个厄米相互作用项”的前提下，平方形式中的 $\hat O_\gamma^\dagger=\hat O_\gamma$ 是自动推出的（若推得反厄米，提出一个 $\mathrm{i}$ 并把系数 $\lambda_\gamma$ 变号，仍回到厄米算符的平方）。只有放宽到“允许单个通道非厄米、多通道求和才厄米”时，才会出现既非厄米也非反厄米的通道（见第 2 节）。

### 1.3 第二步必要性：任何非常数厄米通道必产生发散构型

设某个非常数通道的辅助场算符 $\hat V$ 是厄米的（$\hat V^\dagger=\hat V$）。因为各时间片、各通道的实高斯场相互独立且取遍整个实轴，只需构造一个具体构型即可说明全构型收敛失败：

> **构造构型**：把最后一个时间片上这个通道的辅助场设为实数 $\phi$，其余所有辅助场全部设为 $0$。

其余通道的 HS 因子全部变为 $\mathrm{e}^0=1$，所有 $L_\tau$ 个自由因子 $\mathrm{e}^{-\Delta\tau\hat H_0}$ 合并为 $\mathrm{e}^{-\beta\hat H_0}$，于是完整演化算符简化为 $\hat U(\phi) = \mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V}$。

**情形 A：粒子数守恒（纯矩阵推导）。**
此时 $\hat H_0 = \hat a^\dagger K_0\hat a$（$K_0$ 为正定厄米矩阵），$\hat V = \hat a^\dagger V\hat a + c$（$V$ 为非零厄米矩阵，实常数 $c$ 只贡献正因子 $\mathrm{e}^{\phi c}$）。完整单粒子传播矩阵为 $\mathcal B(\phi) = \mathrm{e}^{-\beta K_0}\mathrm{e}^{\phi V}$。
1. 做相似变换将其化为正定厄米矩阵（相似矩阵具有完全相同的本征值）：
   $$H(\phi) = \mathrm{e}^{\beta K_0/2}\,\mathcal B(\phi)\,\mathrm{e}^{-\beta K_0/2} = \mathrm{e}^{-\beta K_0/2}\mathrm{e}^{\phi V}\mathrm{e}^{-\beta K_0/2}.$$
   因此 $\mathcal B(\phi)$ 的本征值全为正实数。
2. 因为 $V$ 是非零厄米矩阵，存在非零实本征值 $\nu\ne 0$ 与单位本征向量 $u$：$Vu=\nu u$。
3. 厄米矩阵的最大本征值大于等于它在任意非零向量 $w$ 上的期望值：
   $$\lambda_{\max}\bigl(\mathcal B(\phi)\bigr) = \lambda_{\max}\bigl(H(\phi)\bigr) \ge \frac{w^\dagger H(\phi) w}{w^\dagger w}.$$
4. 选取 $w = \mathrm{e}^{\beta K_0/2}u$ 代入，分子中的 $\mathrm{e}^{-\beta K_0/2}$ 与 $\mathrm{e}^{\beta K_0/2}$ 恰好对消：
   $$\lambda_{\max}\bigl(\mathcal B(\phi)\bigr) \ge \frac{u^\dagger\mathrm{e}^{\phi V}u}{u^\dagger\mathrm{e}^{\beta K_0}u} = \frac{\mathrm{e}^{\phi\nu}}{u^\dagger\mathrm{e}^{\beta K_0}u}.$$
5. 分母 $u^\dagger\mathrm{e}^{\beta K_0}u$ 是与 $\phi$ 无关的正数。选 $\phi$ 的符号使 $\phi\nu>0$ 并增大 $|\phi|$，当 $\mathrm{e}^{\phi\nu} > u^\dagger\mathrm{e}^{\beta K_0}u$ 时，最大本征值严格超过 $1$，不仅占据数求和发散，行列式 $\det[I_N-\mathcal B(\phi)]$ 也会在途中穿过零并变号。

**情形 B：含配对项（把同样的对消技巧搬到多体空间）。**
零场稳定的 $\hat H_0$ 可用 Bogoliubov 变换对角化为一组独立准粒子谐振子：

$$\hat H_0 = E_0 + \sum_{j=1}^N \epsilon_j\hat b_j^\dagger\hat b_j, \qquad \epsilon_j > 0.$$

若 $\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V}$ 迹类收敛，它在 $\hat H_0$ 的正交归一能量本征基 $|m\rangle$ 中的对角元之和必须有限：

$$\sum_m \mathrm{e}^{-\beta E_m}\langle m|\mathrm{e}^{\phi\hat V}|m\rangle
= \operatorname{Tr}\!\left(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}\right).$$

括号内的 $\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}$ 是正厄米算符，其迹大于等于它在任意非零态 $|\Phi\rangle$ 上的归一化期望：

$$\operatorname{Tr}\!\left(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}\right)
\ge \frac{\langle\Phi|\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}|\Phi\rangle}{\langle\Phi|\Phi\rangle}.$$

1. 取准粒子的归一化相干态 $|z\rangle$（满足 $\hat b_j|z\rangle=z_j|z\rangle$），并令 $|\Phi\rangle = \mathrm{e}^{\beta\hat H_0/2}|z\rangle$。代入后分子中的 $\mathrm{e}^{-\beta\hat H_0/2}$ 与 $\mathrm{e}^{\beta\hat H_0/2}$ 再次精确对消：
   $$\operatorname{Tr}\!\left(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}\right)
   \ge \frac{\langle z|\mathrm{e}^{\phi\hat V}|z\rangle}{\langle z|\mathrm{e}^{\beta\hat H_0}|z\rangle}.$$
2. **算分母**：将单模相干态按占据数展开为 $|z_j\rangle = \mathrm{e}^{-|z_j|^2/2}\sum_{n=0}^{\infty}\frac{z_j^n}{\sqrt{n!}}|n\rangle$，直接求和得
   $$\langle z|\mathrm{e}^{\beta\hat H_0}|z\rangle
   = \mathrm{e}^{\beta E_0}\prod_{j=1}^N \left(\mathrm{e}^{-|z_j|^2}\sum_{n=0}^\infty \frac{(\mathrm{e}^{\beta\epsilon_j}|z_j|^2)^n}{n!}\right)
   = \mathrm{e}^{\beta E_0}\exp\!\left[\sum_{j=1}^N(\mathrm{e}^{\beta\epsilon_j}-1)|z_j|^2\right],$$
   对任意有限 $z$ 都是有限正数（这也顺便确认了 $|\Phi\rangle$ 具有有限模长）。
3. **估分子**：$\hat V$ 是厄米算符，按其本征态展开得 $\langle z|\mathrm{e}^{\phi\hat V}|z\rangle = \sum_k p_k\mathrm{e}^{\phi v_k}$（$p_k\ge 0,\ \sum_k p_k=1$）。由实指数函数 $x\mapsto\mathrm{e}^{\phi x}$ 的下凸性，加权平均大于等于平均值的指数：
   $$\langle z|\mathrm{e}^{\phi\hat V}|z\rangle \ge \exp\!\left(\phi\langle z|\hat V|z\rangle\right).$$
4. **合在一起**：将非常数二次型 $\hat V$ 用准粒子 $\hat b_j,\hat b_j^\dagger$ 正规排序，写为 $\langle z|\hat V|z\rangle = V_2(z)+c'$，其中齐次二次型 $V_2(z)$ 不恒为零。选定一个固定向量 $w$ 使 $V_2(w)\ne 0$，令 $z=R w$（$R>0$），得到
   $$\operatorname{Tr}\!\left(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V}\mathrm{e}^{-\beta\hat H_0/2}\right)
   \ge \mathrm{e}^{-\beta E_0+\phi c'}
   \exp\!\left\{R^2\left[\phi\,V_2(w) - \sum_{j=1}^N(\mathrm{e}^{\beta\epsilon_j}-1)|w_j|^2\right]\right\}.$$
   选定有限的实数 $\phi$（取适当符号与足够大的绝对值）使方括号内的系数严格为正，再令 $R\to\infty$，右端趋于 $+\infty$。因此该构型的玻色迹必然发散。定理 1 证毕。

结合[时间反演判据笔记](../../../note/ConvergentBosonicTRS_zh.tex)，由此直接得到面向实际模型的完整无符号充分判据：**对标准平方分解 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat H_0,\hat O_\gamma$ 厄米），若（1）$\hat H_0$ 自由/Bogoliubov 激发能全为正，（2）所有非标量通道 $\lambda_\gamma\ge 0$（辅助场项反厄米），（3）存在 $\Theta^2=\pm I$ 的反幺正时间反演使 $\Theta\hat H_0\Theta^{-1}=\hat H_0$ 且每个非零通道满足 $\Theta\hat O_\gamma\Theta^{-1}=-\hat O_\gamma$，则所有辅助场构型的权重均有限且严格为正。**

---

## 2. 放宽单通道厄米性：固定温度下超出反厄米的具体例子

如果不要求每个通道各自的平方 $\hat X_q^2$ 是厄米的，仅要求多个通道求和后的总相互作用 $-\sum_q\hat X_q^2$ 是厄米的，那么在**固定温度 $\beta$** 下，反厄米条件不再是必要条件。下面完整展开[参考 01](01_gpt_hs_channels_zh.md) 第 2 节（及[参考 02](02_gpt_semigroup_metrics_zh.md) 第 4 节）的双轨道 4 模式模型。

### 2.1 模型与四个非反厄米通道

考虑 4 个玻色子模式：轨道 $a$ 有两个分量 $\hat a=\binom{\hat a_1}{\hat a_2}$，轨道 $b$ 有两个分量 $\hat b=\binom{\hat b_1}{\hat b_2}$，总粒子数为 $\hat n_a=\hat a_1^\dagger\hat a_1+\hat a_2^\dagger\hat a_2$，$\hat n_b=\hat b_1^\dagger\hat b_1+\hat b_2^\dagger\hat b_2$。物理哈密顿量是普通的厄米排斥模型：

$$\hat H = (\epsilon + 4g)(\hat n_a + \hat n_b) + 4g\,\hat n_a\hat n_b, \qquad \epsilon>0,\quad g>0.$$

取四个 $2\times 2$ 矩阵：

$$q_0 = I_2 = \begin{pmatrix}1&0\\0&1\end{pmatrix},\quad
q_1 = \mathrm{i}\sigma_x = \begin{pmatrix}0&\mathrm{i}\\\mathrm{i}&0\end{pmatrix},\quad
q_2 = \mathrm{i}\sigma_y = \begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
q_3 = \mathrm{i}\sigma_z = \begin{pmatrix}\mathrm{i}&0\\0&-\mathrm{i}\end{pmatrix}.$$

把 $\hat L_q = \hat a^\dagger q\hat b$ 四个全部展开写出来：

$$\begin{aligned}
\hat L_0 &= \hat a_1^\dagger\hat b_1 + \hat a_2^\dagger\hat b_2, &
\hat L_1 &= \mathrm{i}(\hat a_1^\dagger\hat b_2 + \hat a_2^\dagger\hat b_1), \\
\hat L_2 &= \hat a_1^\dagger\hat b_2 - \hat a_2^\dagger\hat b_1, &
\hat L_3 &= \mathrm{i}(\hat a_1^\dagger\hat b_1 - \hat a_2^\dagger\hat b_2).
\end{aligned}$$

任取实数 $r>1$，定义四个辅助场通道：

$$\hat X_q = r\hat L_q - r^{-1}\hat L_q^\dagger \qquad (q=0,1,2,3).$$

因为 $\hat X_q^\dagger = r\hat L_q^\dagger - r^{-1}\hat L_q$ 而 $-\hat X_q = r^{-1}\hat L_q^\dagger - r\hat L_q$，当 $r>1$ 时 $r\ne r^{-1}$，四个通道都**不是反厄米的**（也不是厄米的）。

### 2.2 直接展开验证：为什么四个非厄米平方之和还原出厄米哈密顿量？

将单个通道平方展开：

$$\hat X_q^2 = r^2\hat L_q^2 + r^{-2}(\hat L_q^\dagger)^2 - \hat L_q\hat L_q^\dagger - \hat L_q^\dagger\hat L_q.$$

单独看某一个 $q$，$r^2\hat L_q^2 + r^{-2}(\hat L_q^\dagger)^2$ 因为系数 $r^2\ne r^{-2}$ 是非厄米的。但对四个 $q$ 求和时（利用玻色对易性 $\hat b_1\hat b_2=\hat b_2\hat b_1$ 和 $\hat a_1^\dagger\hat a_2^\dagger=\hat a_2^\dagger\hat a_1^\dagger$）：

$$\begin{aligned}
\hat L_0^2 &= (\hat a_1^\dagger\hat b_1)^2 + (\hat a_2^\dagger\hat b_2)^2 + 2\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2, \\
\hat L_3^2 &= -(\hat a_1^\dagger\hat b_1)^2 - (\hat a_2^\dagger\hat b_2)^2 + 2\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2, \\
\hat L_1^2 &= -(\hat a_1^\dagger\hat b_2)^2 - (\hat a_2^\dagger\hat b_1)^2 - 2\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2, \\
\hat L_2^2 &= (\hat a_1^\dagger\hat b_2)^2 + (\hat a_2^\dagger\hat b_1)^2 - 2\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2.
\end{aligned}$$

前两行相加得 $+4\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2$，后两行相加得 $-4\hat a_1^\dagger\hat a_2^\dagger\hat b_1\hat b_2$，四行之和精确为零：

$$\sum_{q=0}^3 \hat L_q^2 = 0, \qquad \sum_{q=0}^3 (\hat L_q^\dagger)^2 = 0.$$

再展开交叉项：

$$\begin{aligned}
\hat L_0\hat L_0^\dagger &= \hat n_{a1}(\hat n_{b1}+1) + \hat n_{a2}(\hat n_{b2}+1) + \hat a_1^\dagger\hat a_2\hat b_1\hat b_2^\dagger + \hat a_2^\dagger\hat a_1\hat b_2\hat b_1^\dagger, \\
\hat L_3\hat L_3^\dagger &= \hat n_{a1}(\hat n_{b1}+1) + \hat n_{a2}(\hat n_{b2}+1) - \hat a_1^\dagger\hat a_2\hat b_1\hat b_2^\dagger - \hat a_2^\dagger\hat a_1\hat b_2\hat b_1^\dagger.
\end{aligned}$$

相加消去非对角项得 $\hat L_0\hat L_0^\dagger + \hat L_3\hat L_3^\dagger = 2\hat n_{a1}(\hat n_{b1}+1) + 2\hat n_{a2}(\hat n_{b2}+1)$；同理 $\hat L_1\hat L_1^\dagger + \hat L_2\hat L_2^\dagger = 2\hat n_{a1}(\hat n_{b2}+1) + 2\hat n_{a2}(\hat n_{b1}+1)$。四项合起来给出 $\sum_q \hat L_q\hat L_q^\dagger = 2\hat n_a(\hat n_b+2)$，互换 $a,b$ 得 $\sum_q\hat L_q^\dagger\hat L_q = 2\hat n_b(\hat n_a+2)$。交叉项中 $r\cdot r^{-1}=1$，于是

$$-\sum_{q=0}^3 \hat X_q^2 = 4\hat n_a\hat n_b + 4(\hat n_a+\hat n_b), \qquad \hat H = \epsilon(\hat n_a+\hat n_b) - g\sum_{q=0}^3 \hat X_q^2.$$

在每个时间片 $\Delta\tau=\beta/L_\tau$ 中，每个平方由独立实高斯场解耦为 $\mathrm{e}^{g\Delta\tau\hat X_q^2} = \int\frac{\mathrm{d}\phi_q}{\sqrt{2\pi}}\mathrm{e}^{-\phi_q^2/2}\mathrm{e}^{\sqrt{2g\Delta\tau}\,\phi_q\hat X_q}$（$\hat X_q$ 守恒总粒子数，在每个固定粒子数的有限维子空间上按幂级数展开即可验证）。同时，在 Kramers 时间反演 $\Theta=\mathrm{i}\sigma_y K$（$\Theta^2=-I$，将两轨道中的分量 $1\mapsto 2,\ 2\mapsto -1$ 并对系数取复共轭）下，逐个检验可见四个 $\hat L_q$ 全部保持不变，故每个辅助场因子都保持同一个 $\Theta$。

### 2.3 精确收敛阈值：$\beta\epsilon > \ln r$

在 4 维单粒子基底 $(\hat a_1,\hat a_2,\hat b_1,\hat b_2)^\mathsf{T}$ 中，$\hat X_q$ 的单粒子矩阵可以借用**同一个**对角矩阵 $S=\operatorname{diag}(r I_2, I_2)$ 写成相似形式：

$$B_q(r) = \begin{pmatrix}0 & r q\\ -r^{-1}q^\dagger & 0\end{pmatrix}
= \begin{pmatrix}r I_2 & 0\\ 0 & I_2\end{pmatrix}
  \begin{pmatrix}0 & q\\ -q^\dagger & 0\end{pmatrix}
  \begin{pmatrix}r^{-1}I_2 & 0\\ 0 & I_2\end{pmatrix}
= S M_q S^{-1}.$$

中间矩阵 $M_q=\begin{pmatrix}0&q\\-q^\dagger&0\end{pmatrix}$ 严格反厄米（$M_q^\dagger=-M_q$），所以 $\mathrm{e}^{t M_q}$ 是幺正矩阵，从而 $\mathrm{e}^{t B_q(r)} = S\,\mathrm{e}^{t M_q}\,S^{-1}$。把所有时间片的自由衰减 $\mathrm{e}^{-\Delta\tau\epsilon}I_4$ 和所有辅助场因子相乘时，相邻的 $S^{-1}$ 与 $S$ 全部对消，完整单粒子传播矩阵必为

$$\mathcal B(\phi) = \mathrm{e}^{-\beta\epsilon}\,S\,V(\phi)\,S^{-1}, \qquad V(\phi)\text{ 幺正}.$$

- **充分性（$\beta\epsilon > \ln r$）**：对任意单位向量 $v$（$\|v\|=1$），依次乘 $S^{-1}=\operatorname{diag}(r^{-1}I_2,I_2)$ 模长不超过 $1$，乘幺正矩阵 $V(\phi)$ 模长不变，乘 $S=\operatorname{diag}(r I_2,I_2)$ 模长最多放大 $r$ 倍，再乘 $\mathrm{e}^{-\beta\epsilon}$，得到 $\|\mathcal B(\phi)v\| \le r\mathrm{e}^{-\beta\epsilon}$。记 $c=r\mathrm{e}^{-\beta\epsilon}$，当 $\beta\epsilon>\ln r$ 时 $c<1$。在 $m$ 粒子子空间（维数 $\binom{m+3}{3}$）中传播算符范数不超过 $c^m$，故对所有构型一致有
  $$\operatorname{Tr}|\hat U(\phi)| \le \sum_{m=0}^\infty \binom{m+3}{3}c^m = \frac{1}{(1-c)^4} < \infty.$$
  例如固定 $\beta\epsilon=\ln 3$ 并取 $r=2$，此时 $c=2/3<1$，辅助场项并非反厄米，但所有构型的迹都收敛且权重严格为正。
- **必要性（$\beta\epsilon \le \ln r$ 必发散）**：只打开最后一个时间片的 $q_0=I_2$ 通道，选实场使指数系数 $t=\sqrt{2g\Delta\tau}\,\phi_0=\frac{\pi}{2}$，其余场取 $0$。由于 $M_0^2=-I_4$，有 $\mathrm{e}^{\frac{\pi}{2}M_0}=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}$，代回得
  $$\mathcal B(\phi) = \begin{pmatrix}0 & r\mathrm{e}^{-\beta\epsilon}I_2\\ -r^{-1}\mathrm{e}^{-\beta\epsilon}I_2 & 0\end{pmatrix}.$$
  它将单粒子态 $b_1$ 精确映成 $c$ 倍的 $a_1$ 态，从而把归一化 $m$ 粒子态 $|0,0,m,0\rangle$ 映成 $c^m|m,0,0,0\rangle$。当 $c\ge 1$（即 $\beta\epsilon\le\ln r$）时，对各粒子数扇区求和 $\sum_{m=0}^\infty c^m=\infty$，多体迹范数发散。

这个模型还顺带揭示了一个关键现象：由于 $\mathcal B(\phi)$ 与 $\mathrm{e}^{-\beta\epsilon}V(\phi)$ 相似，单粒子本征值模长永远等于 $\mathrm{e}^{-\beta\epsilon}<1$，行列式 $\det[I_4-\mathcal B(\phi)]$ 完全不依赖 $r$。在 $\beta\epsilon=\ln 3,\ r=4$ 的交换构型处，单粒子最大奇异值已达 $4/3>1$（多体算符无界、迹发散），形式代入行列式却依然得到有限正数 $100/81$。因此对非正规传播矩阵，仅凭本征值在单位圆内不足以判定多体迹收敛。

---

## 3. 物理度规、收缩半群与 GPT 的正定度规条件

### 3.1 什么是物理度规？为什么它唯一控制多体玻色迹收敛？

把 $N$ 个湮灭算符和 $N$ 个产生算符排成 $2N$ 维 Nambu 列向量 $\hat\chi=(\hat a_1,\dots,\hat a_N,\hat a_1^\dagger,\dots,\hat a_N^\dagger)^\mathsf{T}$。直接写出任意两个分量与其厄米共轭的对易子：$[\hat a_i,\hat a_j^\dagger]=+\delta_{ij}$，$[\hat a_i^\dagger,\hat a_j]=-\delta_{ij}$，其余为零。写成 $2N\times 2N$ 矩阵就是

$$[\hat\chi_\mu, \hat\chi_\nu^\dagger] = \eta_{\mu\nu}, \qquad \eta = \begin{pmatrix}I_N & 0\\ 0 & -I_N\end{pmatrix}.$$

这个厄米矩阵 $\eta$ 满足 $\eta^\dagger=\eta,\ \eta^2=I_{2N}$，称为**物理度规**。物理的幺正 Bogoliubov 变换 $\hat\chi'=T\hat\chi$ 保持上述对易关系，等价于 $T^\dagger\eta T=\eta$。

更重要的是，对任意多体高斯演化 $\hat U$（设其 Nambu 传播矩阵由 $\hat\chi\hat U = \hat U\mathcal M\hat\chi$ 定义），**$\eta = \operatorname{diag}(I_N,-I_N)$ 唯一决定多体玻色迹是否绝对收敛**：

$$\operatorname{Tr}|\hat U| < \infty \quad\Longleftrightarrow\quad \mathcal M^\dagger\eta\mathcal M \prec \eta.$$

**直接证明（利用厄米正算符 $\hat U^\dagger\hat U$）：**
虽然 $\hat U$ 一般非厄米，但 $\hat\rho = \hat U^\dagger\hat U$ 是厄米正算符。记 $C=\begin{pmatrix}0&I_N\\I_N&0\end{pmatrix}$（满足 $(\hat\chi_\mu)^\dagger=(C\hat\chi)_\mu$），$\Omega=\begin{pmatrix}0&I_N\\-I_N&0\end{pmatrix}$（满足 $[\hat\chi_\mu,\hat\chi_\nu]=\Omega_{\mu\nu}$ 及 $\mathcal M^\mathsf{T}\Omega\mathcal M=\Omega\implies\mathcal M^{-1}=-\Omega\mathcal M^\mathsf{T}\Omega$），直接乘开可见 $\Omega C=\eta,\ C\Omega=-\eta$。对 $\hat\chi\hat U = \hat U\mathcal M\hat\chi$ 两端取厄米共轭：

$$\hat U^\dagger(C\hat\chi) = \overline{\mathcal M}(C\hat\chi)\hat U^\dagger
\quad\Longrightarrow\quad
\hat\chi\hat U^\dagger = \hat U^\dagger(C\overline{\mathcal M}^{-1}C)\hat\chi = \hat U^\dagger(\eta\mathcal M^\dagger\eta)\hat\chi,$$

从而

$$\hat\chi(\hat U^\dagger\hat U) = (\hat U^\dagger\hat U)(\eta\mathcal M^\dagger\eta\mathcal M)\hat\chi.$$

非零高斯算符 $\hat U$ 迹类收敛 $\Longleftrightarrow |\hat U|=(\hat U^\dagger\hat U)^{1/2}$ 迹类 $\Longleftrightarrow$ 厄米正算符 $\hat U^\dagger\hat U$ 可写成正温度玻色热态 $c\,\mathrm{e}^{-\sum_{j=1}^N E_j(\hat\beta_j^\dagger\hat\beta_j+1/2)}$（所有准粒子激发能 $E_j>0$）。用物理 Bogoliubov 变换 $\hat\chi=T\hat\chi_{\mathrm{qp}}$（$T^\dagger\eta T=\eta$）把 $\eta\mathcal M^\dagger\eta\mathcal M$ 对角化为 $\operatorname{diag}(\mathrm{e}^{-E_1},\dots,\mathrm{e}^{-E_N},\mathrm{e}^{+E_1},\dots,\mathrm{e}^{+E_N})$，左乘 $T^\dagger\eta=\eta T^{-1}$ 即得

$$T^\dagger(\mathcal M^\dagger\eta\mathcal M - \eta)T
= \operatorname{diag}\bigl(\mathrm{e}^{-E_1}-1,\dots,\mathrm{e}^{-E_N}-1,\ 1-\mathrm{e}^{+E_1},\dots,1-\mathrm{e}^{+E_N}\bigr) \prec 0.$$

反之，若 $\mathcal M^\dagger\eta\mathcal M\prec\eta$，则所有 $E_j>0$，从而 $\operatorname{Tr}|\hat U|=\sqrt{c}\prod_{j=1}^N\frac{\mathrm{e}^{-E_j/4}}{1-\mathrm{e}^{-E_j/2}}<\infty$。

### 3.2 为什么反厄米条件等价于“物理度规的收缩半群”？

给定厄米矩阵 $\eta$，满足矩阵不等式 $M^\dagger\eta M\preceq\eta$ 的传播矩阵在乘法下封闭：

$$(M_1 M_2)^\dagger\eta(M_1 M_2)-\eta = M_2^\dagger(M_1^\dagger\eta M_1-\eta)M_2 + (M_2^\dagger\eta M_2-\eta) \preceq 0,$$

且只要至少一个因子严格收缩（$\prec$），乘积就严格收缩；但逆矩阵不再收缩，因此构成**收缩半群**。对单时间片 $M(t)=\mathrm{e}^{tA}$（$t\ge 0$），在 $t=0$ 处求导可知 $\mathrm{e}^{tA^\dagger}\eta\mathrm{e}^{tA}\preceq\eta$（$\forall t\ge 0$）等价于 $A^\dagger\eta + \eta A \preceq 0$。

设时间片算符为 $\hat h(\phi) = -\Delta\tau\hat H_0 + \sum_a\phi_a\hat V_a$（$\phi_a\in\mathbb{R}$ 独立取遍实轴），对应的 Nambu 生成矩阵为 $A(\phi) = A_0 + \sum_a\phi_a A_a$。要求每个时间片对所有实场 $\phi_a\in\mathbb{R}$ 都属于**物理度规 $\eta=\operatorname{diag}(I_N,-I_N)$ 的收缩半群**，且零场严格收缩：

$$(A_0^\dagger\eta+\eta A_0) + \sum_a\phi_a(A_a^\dagger\eta+\eta A_a) \preceq 0 \qquad (\forall\phi_a\in\mathbb{R}), \qquad A_0^\dagger\eta+\eta A_0\prec 0.$$

左边是关于实数 $\phi_a$ 的一次线性函数。如果某个 $A_a^\dagger\eta+\eta A_a\ne 0$，它必有非零实本征值 $\lambda$，只要把 $\phi_a$ 取成与 $\lambda$ 同号且足够大的实数就会使左端变正。因此上式成立**当且仅当**：
1. **辅助场方向严格保度规**：$A_a^\dagger\eta + \eta A_a = 0$（$\forall a$）；
2. **自由项方向严格收缩**：$A_0^\dagger\eta + \eta A_0 \prec 0$。

现在把一般二次型 $\hat h = \hat a^\dagger K\hat a + \frac12\hat a^\dagger\Delta(\hat a^\dagger)^\mathsf{T} + \frac12\hat a^\mathsf{T}\overline{\Delta'}\hat a$ 对应的 Nambu 矩阵 $A=\begin{pmatrix}K&\Delta\\-\overline{\Delta'}&-K^\mathsf{T}\end{pmatrix}$ 代入这两条条件：

- **辅助场项**：
  $$A_a^\dagger\eta + \eta A_a
  = \begin{pmatrix}K^\dagger&\Delta'\\\Delta^\dagger&K^*\end{pmatrix}
  + \begin{pmatrix}K&\Delta\\\overline{\Delta'}&K^\mathsf{T}\end{pmatrix}
  = \begin{pmatrix}K+K^\dagger & \Delta+\Delta'\\ \overline{\Delta'}+\Delta^\dagger & K^\mathsf{T}+K^*\end{pmatrix} = 0
  \iff K^\dagger=-K,\ \Delta'=-\Delta.$$
  这**精确等价于多体二次型 $\hat V_a$ 严格反厄米**（粒子数守恒与含配对均适用）。
- **厄米自由项** $\hat h_0 = -\Delta\tau\hat H_0$（其中 $\hat H_0=\hat a^\dagger K_0\hat a + \frac12\hat a^\dagger\Delta_0(\hat a^\dagger)^\mathsf{T} + \frac12\hat a^\mathsf{T}\Delta_0^\dagger\hat a$，$K_0^\dagger=K_0,\ \Delta_0^\mathsf{T}=\Delta_0$），其生成矩阵为 $A_0=\Delta\tau\begin{pmatrix}-K_0&-\Delta_0\\\overline{\Delta_0}&K_0^\mathsf{T}\end{pmatrix}$：
  $$A_0^\dagger\eta + \eta A_0
  = -2\Delta\tau\begin{pmatrix}K_0&\Delta_0\\\Delta_0^\dagger&K_0^\mathsf{T}\end{pmatrix} \prec 0
  \iff \begin{pmatrix}K_0&\Delta_0\\\Delta_0^\dagger&K_0^\mathsf{T}\end{pmatrix} \succ 0.$$
  右边正是 $\hat H_0$ 的 BdG 矩阵正定，**精确等价于自由/Bogoliubov 激发能全为正，即 $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$**。

**推论（一般多通道分解在全温度区间上的充要性）：** 即使允许第 2 节那样“单通道非厄米、多通道求和才厄米”的一般分解，只要要求同一套分解在**所有正逆温 $\beta>0$**（包括高温 $\beta\to 0^+$）下都全构型收敛，那么在最后一个时间片单独打开一个通道并保持 $\sqrt{\Delta\tau}\,\phi_\gamma=t\in\mathbb{R}$ 固定，令 $\beta\to 0^+$，零场传播 $\mathcal M_0(\beta)\to I_{2N}$，于是 $\mathcal M_\beta(t)^\dagger\eta\mathcal M_\beta(t)\prec\eta$ 取极限给出 $(\mathrm{e}^{tA_\gamma})^\dagger\eta(\mathrm{e}^{tA_\gamma})\preceq\eta$ 对所有正负 $t\in\mathbb{R}$ 成立。在 $t=0$ 处沿正负方向求导即得 $A_\gamma^\dagger\eta+\eta A_\gamma=0$，也就是说，**要求全温度收敛时，辅助场二次型反厄米依然是充要条件**。

至于使用**其他度规** $\tilde\eta\ne\operatorname{diag}(I_N,-I_N)$ 定义的收缩半群，它虽能排除模长为 $1$ 的本征值（保证行列式不穿过零点），但不自动保证多体玻色迹收敛——因为控制真实迹收敛的度规只有 $\eta=\operatorname{diag}(I_N,-I_N)$ 这一个。

### 3.3 参考 02 的“保持正定厄米矩阵 $\eta_{\mathrm{sp}}$”：完整推导与三个局限

[参考 02](02_gpt_semigroup_metrics_zh.md) 第 2 节讨论了另一个更窄的问题：**粒子数守恒**模型，单粒子自由矩阵 $h=h_{\mathrm{kin}}-\mu I_N$（$h_{\mathrm{kin}}$ 固定，**允许把化学势 $\mu$ 任意往下调**），辅助场单粒子矩阵为 $V_1,\dots,V_m$。固定 $\beta>0$，问何时**存在一个足够负的有限化学势 $\mu$**，使对**所有时间片数 $L\ge 1$** 和所有场取值都有 $\|\mathcal B(\phi)\|<1$？

其充要条件是：存在共同的正定厄米矩阵 $\eta_{\mathrm{sp}}\succ 0$，满足

$$V_a^\dagger\eta_{\mathrm{sp}} + \eta_{\mathrm{sp}}V_a = 0 \qquad (\forall a).$$

**先说明 $S=\eta_{\mathrm{sp}}^{1/2}$ 一定存在且可逆**：正定厄米矩阵 $\eta_{\mathrm{sp}}$ 可用幺正矩阵对角化为 $U\operatorname{diag}(\lambda_1,\dots,\lambda_N)U^\dagger$（所有 $\lambda_j>0$），直接取正平方根定义 $S=U\operatorname{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_N})U^\dagger$，则 $S^\dagger=S$、可逆且 $S^\dagger S=S^2=\eta_{\mathrm{sp}}$。代入 $V_a^\dagger S^\dagger S + S^\dagger S V_a = 0$，两边左乘 $S^{-1}$、右乘 $S^{-1}$，即得

$$(S V_a S^{-1})^\dagger + (S V_a S^{-1}) = 0 \qquad (\forall a).$$

因此“保持共同正定厄米矩阵 $\eta_{\mathrm{sp}}$”完全等价于**存在同一个可逆矩阵 $S$，把所有单粒子辅助场矩阵同时相似变换为反厄米矩阵**（双轨道模型中 $\eta_{\mathrm{sp}}=\operatorname{diag}(r^{-2}I_2, I_2)$）。

- **充分性（顺便导出放大代价）**：令 $\tilde V_a = S V_a S^{-1}$（反厄米，指数为幺正矩阵）、$\tilde h = S h S^{-1} = S h_{\mathrm{kin}}S^{-1}-\mu I_N$。将 $L$ 个时间片的 $\mathrm{e}^{-\Delta\tau h}=S^{-1}\mathrm{e}^{-\Delta\tau\tilde h}S$ 和 $\mathrm{e}^{tV_a}=S^{-1}\mathrm{e}^{t\tilde V_a}S$ 相乘，中间的 $S$ 与 $S^{-1}$ 全部相消：
  $$\mathcal B(\phi) = S^{-1}\Bigl(\mathrm{e}^{-\Delta\tau\tilde h}\mathrm{e}^{t_{1,1}\tilde V_1}\cdots\mathrm{e}^{-\Delta\tau\tilde h}\mathrm{e}^{t_{L,m}\tilde V_m}\Bigr)S.$$
  设 $\frac12[S h_{\mathrm{kin}}S^{-1}+(S h_{\mathrm{kin}}S^{-1})^\dagger]$ 的最小本征值为 $e_{\min}$，令 $\epsilon=e_{\min}-\mu$。对 $v(\tau)=\mathrm{e}^{-\tau\tilde h}v(0)$ 求导得 $\frac{\mathrm{d}}{\mathrm{d}\tau}\|v(\tau)\|^2 = -v(\tau)^\dagger(\tilde h+\tilde h^\dagger)v(\tau)\le -2\epsilon\|v(\tau)\|^2$，故 $\|\mathrm{e}^{-\Delta\tau\tilde h}\|\le\mathrm{e}^{-\Delta\tau\epsilon}$。每个 $\mathrm{e}^{t\tilde V_a}$ 幺正（范数为 $1$），所以括号内整串矩阵的范数不超过 $\mathrm{e}^{-\beta\epsilon}$。乘回两端的 $S^{-1}$ 和 $S$，注意到 $\|S\|=\sqrt{\lambda_{\max}(\eta_{\mathrm{sp}})}$、$\|S^{-1}\|=1/\sqrt{\lambda_{\min}(\eta_{\mathrm{sp}})}$，得到
  $$\|\mathcal B(\phi)\| \le \sqrt{\frac{\lambda_{\max}(\eta_{\mathrm{sp}})}{\lambda_{\min}(\eta_{\mathrm{sp}})}}\,\mathrm{e}^{-\beta(e_{\min}-\mu)}.$$
  把 $\mu$ 调得足够负使 $\beta(e_{\min}-\mu) > \frac12\ln\frac{\lambda_{\max}(\eta_{\mathrm{sp}})}{\lambda_{\min}(\eta_{\mathrm{sp}})}$，即对所有 $L$ 和所有构型成立 $\|\mathcal B(\phi)\|<1$。
- **必要性**：任取有限个辅助场因子的乘积 $g=\mathrm{e}^{t_1 V_{a_1}}\cdots\mathrm{e}^{t_k V_{a_k}}$。当 $L>k$ 时，把这 $k$ 个因子依次放在最后 $k$ 个时间片、其余场全取零，则 $\mathcal B_L = \mathrm{e}^{-(L-k)\Delta\tau h}(\mathrm{e}^{-\Delta\tau h}\mathrm{e}^{t_1 V_{a_1}})\cdots(\mathrm{e}^{-\Delta\tau h}\mathrm{e}^{t_k V_{a_k}})$ 满足 $\|\mathcal B_L\|<1$。固定 $k,t_j$ 令 $L\to\infty$（$\Delta\tau\to 0$），得 $\|\mathrm{e}^{-\beta h}g\|\le 1$，左乘 $\mathrm{e}^{\beta h}$ 即得 $\|g\|\le\|\mathrm{e}^{\beta h}\|$（常数上界与 $k,t_j$ 无关；令 $t_j\mapsto -t_j$ 知 $\|g^{-1}\|\le\|\mathrm{e}^{\beta h}\|$）。所有这类 $g$ 生成的矩阵群有界闭（紧群）。对群中所有元素的 $g^\dagger g$ 取平均记为 $\eta_{\mathrm{sp}}$：因 $\|g^{-1}\|\le C$ 有 $v^\dagger g^\dagger g v\ge C^{-2}\|v\|^2$，故 $\eta_{\mathrm{sp}}$ 严格正定厄米；右乘群中任意元素 $u=\mathrm{e}^{tV_a}$ 不改变群平均，故 $\mathrm{e}^{tV_a^\dagger}\eta_{\mathrm{sp}}\mathrm{e}^{tV_a}=\eta_{\mathrm{sp}}$，在 $t=0$ 求导即得 $V_a^\dagger\eta_{\mathrm{sp}}+\eta_{\mathrm{sp}}V_a=0$。

**虽然这个推导在数学上严密，但“保持正定厄米矩阵 $\eta_{\mathrm{sp}}$”作为一般 BAFQMC 判据有三个硬伤：**
1. **固定温度 $\beta$ 和化学势 $\mu$ 时，它不是充分条件**：非单位的 $\eta_{\mathrm{sp}}$ 会引入放大代价 $\sqrt{\lambda_{\max}(\eta_{\mathrm{sp}})/\lambda_{\min}(\eta_{\mathrm{sp}})}$。如双轨道模型中 $\eta_{\mathrm{sp}}=\operatorname{diag}(r^{-2}I_2,I_2)$，放大代价为 $r$；当 $\beta\epsilon=\ln 3,\ r=4$ 时，通道仍严格保持该正定矩阵，但 $r\mathrm{e}^{-\beta\epsilon}=4/3>1$，交换构型已发散。只有 $\eta_{\mathrm{sp}}=I$（反厄米）时放大代价为 $1$，任何温度下只要自由项稳定就收敛。
2. **含配对项时直接失效**：取最简单的单模**反厄米**配对辅助场 $\hat V=\mathrm{i}(\hat a^2+(\hat a^\dagger)^2)$，它在 Fock 空间是幺正的、完全收敛。由 $[\hat V,\hat a]=-2\mathrm{i}\hat a^\dagger$、$[\hat V,\hat a^\dagger]=2\mathrm{i}\hat a$ 得 Nambu 生成矩阵 $A=\begin{pmatrix}0&2\mathrm{i}\\-2\mathrm{i}&0\end{pmatrix}$，其指数为
   $$\mathrm{e}^{tA} = \begin{pmatrix}\cosh 2t & \mathrm{i}\sinh 2t\\ -\mathrm{i}\sinh 2t & \cosh 2t\end{pmatrix}.$$
   取向量 $v=\binom{1}{-\mathrm{i}}$ 有 $Av=2v$，故 $\mathrm{e}^{tA}v=\mathrm{e}^{2t}v$ 随 $t\to+\infty$ 指数增长。如果存在正定厄米矩阵 $\eta\succ 0$ 使 $(\mathrm{e}^{tA})^\dagger\eta(\mathrm{e}^{tA})=\eta$，则 $\lambda_{\min}(\eta)\|\mathrm{e}^{tA}v\|^2\le v^\dagger\eta v$ 要求 $\|\mathrm{e}^{tA}v\|$ 一致有界，直接矛盾！它实际保持的是**不定**的物理度规 $\eta=\operatorname{diag}(1,-1)$（$A^\dagger\eta+\eta A=0$）。
3. **常规单通道厄米 HS 分解下根本不会出现 $\eta_{\mathrm{sp}}\ne I$**：由第 1.2 节，单通道厄米性已把辅助场限制在严格厄米（发散）或严格反厄米（$\eta_{\mathrm{sp}}=I$）两类。而且一般正定矩阵 $\eta_{\mathrm{sp}}$ 也不满足收缩半群周期表中的 $\eta^2=I$。

---

## 4. 目录中 01–03 三份参考材料的逐篇评析

### 4.1 参考 01：[HS 通道与热衰减](01_gpt_hs_channels_zh.md)（GPT 会话一）

- **第 1 节**：证明了标准厄米平方分解 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$ 全构型收敛的充要条件是自由项稳定且非标量通道 $\lambda_\gamma\ge 0$。**结论正确**，但必要性证明过于绕弯（借用了量子光学热态相干态积分表示和无界算符定义域论证），不如本文第 1.3 节用 $|\Phi\rangle=\mathrm{e}^{\beta\hat H_0/2}|z\rangle$ 直接。
- **第 2 节**：构造了本文第 2 节展开的双轨道 4 模式模型，得出精确阈值 $\beta\epsilon>\ln r$，并指出非正规矩阵中“本征值模长 $<1$ 不足以保证多体迹收敛”。**完全正确且很有价值**，但原稿没有点明单通道相互作用 $-\hat X_q^2$ 本身非厄米这一前提。
- **第 3 节**：讨论“固定有限时间片数 $L$、允许任意压低化学势 $\mu$”时的粒子数守恒收敛条件，得出“每个单通道矩阵可对角化且本征值纯虚”。数学上对**固定 $L$** 成立，但**在连续虚时极限 $L\to\infty$ 下失效**：若两个通道不共享同一个 $S$（例如两模取 $B_1=\left(\begin{smallmatrix}0&r\\-r^{-1}&0\end{smallmatrix}\right)$ 与 $B_2=B_1^\mathsf{T}$），交替作用 $L$ 片会累积放大 $r^L$ 倍，加密时间片 $\Delta\tau=\beta/L\to 0$ 时维持收敛所需的化学势按 $\mu\lesssim -(\ln r)/\Delta\tau\to-\infty$ 发散。

### 4.2 参考 02：[收缩半群与度规](02_gpt_semigroup_metrics_zh.md)（GPT 会话二）

- **第 1 节**：改用相干态试探态 $|\Phi\rangle=\mathrm{e}^{\beta\hat H_0/2}|z\rangle$ 证明标准平方分解的充要性，**正确且简洁**。
- **第 2 节**：修补了参考 01 第 3 节的 Trotter 缺陷，要求同一有限化学势 $\mu$ 对所有时间片数 $L\ge 1$ 有效，证明了充要条件是存在共同正定厄米矩阵 $\eta_{\mathrm{sp}}\succ 0$ 使 $V_a^\dagger\eta_{\mathrm{sp}}+\eta_{\mathrm{sp}}V_a=0$（即所有通道同时相似于反厄米矩阵），并指出要求对所有温度 $\beta>0$ 有效时退回严格反厄米。**数学严密、结论正确**，但在写作上没有直观展开其物理含义与上述三个局限。
- **第 3、4 节及附记**：说明含配对时单构型迹收敛由物理度规 $\eta=\operatorname{diag}(I_N,-I_N)$ 控制，而一般度规收缩半群在固定温度下不自动保证迹收敛。**结论正确**，但附记用高斯核积分推导单构型判据较繁琐，不如本文第 3.1 节对 $\hat U^\dagger\hat U$ 做 Bogoliubov 对角化直观。

### 4.3 参考 03：魏忠超的构想（[原始 PDF](03_wei_semigroup_conjecture_original.pdf) 与 [中文分析稿](03_wei_semigroup_conjecture_zh.md)）

魏忠超手稿试图从“物理配分函数 $Z<\infty$ 且无符号”出发，分三步直接反推出无符号模型必须落在物理度规收缩半群内：

1. **手稿定理 1**（单构型权重 $W(\phi)$ 有限 $\iff \mathcal M(\phi)$ 属于物理度规 $\eta=\operatorname{diag}(I_N,-I_N)$ 收缩半群内部）：
   - **评析**：**结论正确，原稿证明有漏洞**。原稿想用 Bogoliubov 变换把非厄米矩阵 $\mathcal M(\phi)$ 本身对角化并检查本征值模长，但一般非厄米演化不能用幺正 Bogoliubov 变换对角化，只看本征值会漏掉双轨道模型 $\beta\epsilon=\ln 3,\ r=4$ 那种“本征值 $<1$、奇异值 $>1$”的发散。把对角化对象改为厄米正算符 $\hat U^\dagger\hat U$（见本文第 3.1 节）即可彻底修补证明。
2. **手稿定理 2**（若物理系统 $Z=\int P_{\mathrm{HS}}(\phi)W(\phi)\,\mathrm{d}\phi<\infty$ 且无符号，即 $W(\phi)>0$ 或 $+\infty$，则每个构型的 $W(\phi)$ 都有限，从而 $\mathcal M(\phi)$ 处处位于 $\eta$-收缩半群内部）：
   - **评析**：**结论不成立**。中文分析稿 03 用一个辅助场以二次方进入指数的五维例子说明孤立奇点可积；实际上**标准线性 HS 分解**中就有两类直接反例：
     - **三维流形上的可积极点**：[可重整性笔记](../../../note/BAFQMC_Renormalizability_zh.tex)第 2 节的单格点自旋通道 Bose–Hubbard 模型（$\hat H=2U\hat{\boldsymbol S}^2$），物理 $Z<\infty$ 且 $\langle\hat N\rangle<\infty$，单粒子传播属于 $SU(2)$（全部在半群边界上，不在内部），正权重 $W(\phi)=\frac{1}{4\sin^2(\theta/2)}$ 在 $\theta=0$ 处等于 $+\infty$；但在三维球面 $SU(2)\cong S^3$ 上体积元含 $\theta^2\mathrm{d}\theta$，$\int\frac{\theta^2\mathrm{d}\theta}{\theta^2}$ 收敛且精确给出 $Z$。
     - **奇异值越界但行列式权重有界**：本文第 2 节双轨道模型取 $r\ge\mathrm{e}^{\beta\epsilon}$ 时，物理 $Z<\infty$ 且 $\langle\hat N\rangle<\infty$，交换构型已经离开 $\eta$-收缩半群内部（多体迹范数发散），但正规化行列式权重 $W_{\det}(\phi)=\det[I_4-\mathrm{e}^{-\beta\epsilon}V(\phi)]^{-1}$ 在全空间有界、严格为正且精确积分到 $Z$。
   - 此外，中文分析稿 03 第 3 节澄清了魏忠超通信中关于“平均粒子数有限”的讨论：化学势位于 $Z(\mu)$ 收敛域内部可保证 $\langle\hat N\rangle<\infty$；同时即使权重 $W(\phi)>0$，单构型的粒子数分子 $\operatorname{Tr}[\hat N\hat U(\phi)]$ 仍可能为负，不能直接套用“正项无法抵消”。
3. **手稿第 2 节猜想**（在物理度规收缩半群上加入 $\Theta^2=\pm I$，恰好对应半群分类表中的两类物理度规半群）：
   - **评析**：由本文第 3.2 节可知，单时间片属于物理度规收缩半群（加 $\Theta^2=\pm I$）**恰好就是**“$\hat H_0$ 热稳定 + 辅助场项反厄米 + $\Theta^2=\pm I$”。但即使**完整乘积** $\mathcal M(\phi)$ 处处落在物理度规收缩半群内部，单个时间片也未必满足反厄米条件（反例就是第 2 节双轨道模型取 $1<r<\mathrm{e}^{\beta\epsilon}$）。只有附加“单通道相互作用各自厄米”（第 1 节）或“同一分解对所有温度 $\beta>0$ 均收敛”（第 3.2 节推论），单时间片才会严格锁定在反厄米条件上。

---

## 5. 小结：面向论文的实用无符号判据

对 QMC 社区而言，最简洁、初等且可直接用于检验和构造模型的表述如下：

> 考虑标准单通道厄米 HS 分解，将含化学势与正规排序单体修正的哈密顿量写为 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat H_0,\hat O_\gamma$ 为厄米二次型，各平方由独立实高斯场解耦）。
> 1. **全构型玻色迹绝对收敛的充要条件**：$\hat H_0$ 的所有自由（或 Bogoliubov）激发能严格为正（$\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$），且所有非标量通道满足 $\lambda_\gamma\ge 0$（即非零辅助场耦合项 $\mathrm{i}\sqrt{2\Delta\tau\lambda_\gamma}\,\phi_{\ell\gamma}\hat O_\gamma$ 全为反厄米，等价于每个时间片属于物理度规 $\eta=\operatorname{diag}(I_N,-I_N)$ 的收缩半群且自由项严格收缩）。
> 2. **无符号问题的充分判据**：在上述收敛条件下，只要存在一个满足 $\Theta^2=+I$ 或 $\Theta^2=-I$ 的反幺正时间反演对称性 $\Theta$，使 $\Theta\hat H_0\Theta^{-1}=\hat H_0$ 且每个非零通道满足 $\Theta\hat O_\gamma\Theta^{-1}=-\hat O_\gamma$，则所有辅助场构型的权重均有限且严格为正。

在允许“单通道非厄米、多通道求和抵消”的广义分解中，要求全温度区间（$\forall\beta>0$）收敛时反厄米条件仍然充要；固定温度 $\beta$ 时则可通过第 2 节的双轨道模型构造出超出反厄米的具体收敛无符号例子。
