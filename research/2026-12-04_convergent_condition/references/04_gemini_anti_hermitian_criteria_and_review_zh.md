# 辅助场反厄米条件的充要性边界与现有材料评析

来源：Gemini 4 Carbon 讲解会话，2026 年 12 月 4 日

在连续辅助场表示中，若从零场到任意目标构型的路径上玻色迹始终绝对收敛，且零场配分函数为正，那么所有时间片共有的一个满足 $\Theta^2=\pm I$ 的物理时间反演对称性（TRS）就足以保证每个构型的采样权重严格为正（见[时间反演判据笔记](../../../note/ConvergentBosonicTRS_zh.tex)）。要把这一原理变成量子蒙特卡洛（QMC）研究中直接可用的模型级判据，必须进一步回答：**什么时候所有辅助场构型的玻色迹都收敛？**

[补充材料](../../../SM.tex)已经用到一条简洁的充分条件：自由二次型热稳定，且 Hubbard–Stratonovich（HS）变换引入的辅助场项都是反厄米的（对应幺正辅助场传播）。本文首先厘清这条反厄米条件在什么前提下就是**充要条件**、在什么前提下存在超出反厄米的具体物理模型，并给出初等完整的推导；随后逐篇梳理并评析本目录下的[参考 01](01_gpt_hs_channels_zh.md)、[参考 02](02_gpt_semigroup_metrics_zh.md) 以及魏忠超的[手稿原件](03_wei_semigroup_conjecture_original.pdf)与[整理分析稿 03](03_wei_semigroup_conjecture_zh.md)，指明各篇的物理主线、正确结论、隐藏假设与证明漏洞。

全文沿用[时间反演判据笔记](../../../note/ConvergentBosonicTRS_zh.tex)的迹收敛定义：对固定实辅助场构型 $\phi$ 的完整多体演化算符 $\hat U(\phi)=\prod_{\ell=1}^{L}\mathrm{e}^{\hat h_\ell(\phi_\ell)}$，收敛指迹类意义下的绝对收敛 $\operatorname{Tr}|\hat U(\phi)|<\infty$，从而求迹结果有限且不依赖所选多体基底。以下讨论有限个玻色模式（$N<\infty$）、无一次源项的二次型演化。

---

## 1. “辅助场项反厄米”何时充要、何时可放宽？

反厄米条件是否为全构型迹收敛的必要条件，取决于所允许的 HS 分解范围。区分以下三个层次后，充要性边界清晰明确。

| HS 分解与温度范围 | 全构型迹收敛（$\operatorname{Tr}|\hat U(\phi)|<\infty,\ \forall\phi$）的判据 | 反厄米是否必要？ |
| --- | --- | --- |
| **层次一：标准单通道厄米 HS 分解**（每个独立实高斯场各自解耦一个厄米相互作用项，如 $\hat H_{\mathrm{int}}=\sum_\gamma\lambda_\gamma\hat O_\gamma^2,\ \hat O_\gamma^\dagger=\hat O_\gamma$），固定任意 $\beta>0,\ L_\tau\ge 1$ | $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$，且所有非常数通道的辅助场耦合项严格反厄米（即非标量通道 $\lambda_\gamma\ge 0$） | **充要** |
| **层次二：一般二次型 HS 分解**（允许单通道非厄米、多通道求和后厄米），要求对**所有温度 $\beta>0$** 均收敛 | $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$，且所有辅助场耦合项的二次型部分反厄米 | **充要** |
| **层次三：一般二次型 HS 分解**，**固定温度 $\beta>0$** | 存在超出反厄米的收敛模型（见 1.3 节双轨道模型，$\beta\epsilon>\ln r$）；粒子数守恒且允许调节化学势时，充要条件为所有场生成元可由同一基底变换同时化为反厄米矩阵 | **不必要** |

### 1.1 标准单通道厄米 HS 分解：反厄米条件的初等充要证明

在实际 QMC 模拟（如[补充材料](../../../SM.tex)第 I 节）中，通常将含化学势及正规排序单体修正的哈密顿量写为 $\hat H=\hat H_0+\sum_\gamma\hat H_{\mathrm{int},\gamma}$，其中自由二次型 $\hat H_0$ 和每个相互作用通道 $\hat H_{\mathrm{int},\gamma}$ 都是**厄米算符**。对每个时间步 $\Delta\tau=\beta/L_\tau$，各通道分别引入独立的实高斯辅助场 $\phi_{\ell\gamma}\in\mathbb{R}$：

$$
\mathrm{e}^{-\Delta\tau\hat H_{\mathrm{int},\gamma}}
=\int_{-\infty}^{\infty}\frac{\mathrm{d}\phi_{\ell\gamma}}{\sqrt{2\pi}}\,
\mathrm{e}^{-\frac12\phi_{\ell\gamma}^2+\phi_{\ell\gamma}\hat V_\gamma},
\qquad \hat H_{\mathrm{int},\gamma}^\dagger=\hat H_{\mathrm{int},\gamma}.
$$

高斯积分给出 $\hat H_{\mathrm{int},\gamma}=-\frac{1}{2\Delta\tau}\hat V_\gamma^2$。常见写法取厄米二次型 $\hat O_\gamma=\hat O_\gamma^\dagger$ 并令 $\hat H_{\mathrm{int},\gamma}=\lambda_\gamma\hat O_\gamma^2$：排斥通道 $\lambda_\gamma>0$ 给出反厄米的 $\hat V_\gamma=\mathrm{i}\sqrt{2\Delta\tau\lambda_\gamma}\,\hat O_\gamma$，吸引通道 $\lambda_\gamma<0$ 给出厄米的 $\hat V_\gamma=\sqrt{-2\Delta\tau\lambda_\gamma}\,\hat O_\gamma$。

**定理 1（标准厄米通道 HS 的充要条件）。** 对给定的 $\beta>0$ 和 $L_\tau\ge 1$，上述分解的每个实场构型都满足 $\operatorname{Tr}|\hat U(\phi)|<\infty$，当且仅当：
1. 自由项热稳定，即 $\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$（粒子数守恒时一体能量矩阵正定；含配对时 Bogoliubov 准粒子激发能全部严格为正）；
2. 每个非常数通道的辅助场算符严格反厄米，$\hat V_\gamma^\dagger=-\hat V_\gamma$（等价于平方分解中所有非标量通道满足 $\lambda_\gamma\ge 0$）。

**证明。**

**(a) 充分性与零场必要性。** 取全零构型 $\phi=0$，传播算符简化为 $\hat U(0)=\mathrm{e}^{-\beta\hat H_0}$。它为正自伴算符，$\operatorname{Tr}|\hat U(0)|=\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$ 直接给出条件 1 的必要性。反之，条件 1 保证单步自由传播 $T=\mathrm{e}^{-\Delta\tau\hat H_0}$ 为正的迹类算符，本征值 $t_a>0$ 满足 $\sum_a t_a=\operatorname{Tr}T<\infty$ 且最大本征值 $t_{\max}<1$。当所有 $\hat V_\gamma$ 反厄米时，每个时间片的辅助场乘积 $V_\ell(\phi_\ell)$ 都是幺正算符，算符范数 $\|V_\ell(\phi_\ell)\|=1$。利用迹范数不等式 $\|AB\|_1\le\|A\|_1\|B\|$，有

$$
\operatorname{Tr}|\hat U(\phi)|
=\|T V_1(\phi_1) T V_2(\phi_2)\cdots T V_{L_\tau}(\phi_{L_\tau})\|_1
\le \|T\|_1\,\|T\|^{L_\tau-1}
=(\operatorname{Tr}T)\,t_{\max}^{L_\tau-1}<\infty.
$$

这给出与场构型无关的一致迹范数上界（在 $T$ 的本征基中展开同样直接得到 $|\operatorname{Tr}\hat U(\phi)|\le(\operatorname{Tr}T)^{L_\tau}<\infty$，见[补充材料](../../../SM.tex)式 (S80)）。

**(b) 单通道厄米性排除混合二次型。** 下面说明：只要单通道相互作用 $\hat H_{\mathrm{int},\gamma}=-\frac{1}{2\Delta\tau}\hat V_\gamma^2$ 是厄米的，非常数二次型 $\hat V_\gamma$ 就只能严格厄米或严格反厄米。引入厄米正则坐标 $\hat r=(\hat x_1,\dots,\hat x_N,\hat p_1,\dots,\hat p_N)^\mathsf{T}$，对易关系 $[\hat x_j,\hat p_k]=\mathrm{i}\delta_{jk}$ 允许把二次型的反对称部分化为常数，故可唯一写为

$$
\hat V_\gamma=\frac12\hat r^\mathsf{T}(M_R+\mathrm{i}M_I)\hat r+c,
$$

其中 $M_R,M_I$ 为 $2N\times 2N$ 实对称矩阵，$c\in\mathbb{C}$。由于 $\hat r_\mu^\dagger=\hat r_\mu$ 且矩阵对称，直接取伴随得 $\hat V_\gamma^\dagger=\frac12\hat r^\mathsf{T}(M_R-\mathrm{i}M_I)\hat r+\overline{c}$。考察相干态 $|R v\rangle$，其相空间中心取为 $\langle R v|\hat r|R v\rangle=R v$（$v\in\mathbb{R}^{2N}$，$R>0$）。将 $\hat V_\gamma^2$ 化为正规排序时，四次项给出 $\frac14 R^4[v^\mathsf{T}(M_R+\mathrm{i}M_I)v]^2$，由对易子收缩产生的二次项与常数项至多按 $O(R^2)$ 增长。单通道厄米性要求 $(\hat V_\gamma^\dagger)^2=\hat V_\gamma^2$，两端在 $|R v\rangle$ 中取期望、除以 $R^4$ 并令 $R\to\infty$，得到

$$
\bigl[v^\mathsf{T}(M_R+\mathrm{i}M_I)v\bigr]^2
=\bigl[v^\mathsf{T}(M_R-\mathrm{i}M_I)v\bigr]^2
\quad\Longrightarrow\quad
(v^\mathsf{T}M_R v)(v^\mathsf{T}M_I v)=0
\qquad (\forall v\in\mathbb{R}^{2N}).
$$

若 $M_R\ne 0$，存在 $v_0\in\mathbb{R}^{2N}$ 使 $v_0^\mathsf{T}M_R v_0\ne 0$。由连续性，$v^\mathsf{T}M_R v$ 在 $v_0$ 的某个开邻域内处处非零，迫使 $v^\mathsf{T}M_I v$ 在该开邻域内恒为零；对 $v$ 求二阶偏导即得 $M_I=0$。再比较 $\hat V_\gamma^2-(\hat V_\gamma^\dagger)^2=0$ 的 $O(R^2)$ 项：当 $M_I=0,\ M_R\ne 0$ 时得出 $c\in\mathbb{R}$，即 $\hat V_\gamma^\dagger=+\hat V_\gamma$；当 $M_R=0,\ M_I\ne 0$ 时得出 $c\in\mathrm{i}\mathbb{R}$，即 $\hat V_\gamma^\dagger=-\hat V_\gamma$。

**(c) 任何非常数厄米通道必产生发散构型。** 设某通道满足 $\hat V_\gamma^\dagger=+\hat V_\gamma$ 且二次型部分 $M_R\ne 0$。只打开最后一个时间片的该通道场值 $\phi\in\mathbb{R}$，其余所有辅助场置零，完整传播化为 $\hat U(\phi)=\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V_\gamma}$。
- **粒子数守恒情形（直接看到行列式极点与变号）**：此时 $\hat H_0=\hat a^\dagger K_0\hat a$（$K_0\succ 0$），$\hat V_\gamma=\hat a^\dagger V\hat a+c$（$V=V^\dagger\ne 0$）。单粒子传播矩阵 $\mathcal B(\phi)=\mathrm{e}^{-\beta K_0}\mathrm{e}^{\phi V}$ 与正定厄米矩阵 $H(\phi)=\mathrm{e}^{-\beta K_0/2}\mathrm{e}^{\phi V}\mathrm{e}^{-\beta K_0/2}$ 相似（$\mathrm{e}^{\beta K_0/2}\mathcal B(\phi)\mathrm{e}^{-\beta K_0/2}=H(\phi)$），故本征值全为正实数。取 $V$ 的任一非零本征态 $V u=\nu u$（$\|u\|=1,\ \nu\ne 0$），代入向量 $w=\mathrm{e}^{\beta K_0/2}u$ 的 Rayleigh 商下界：
  $$
  \lambda_{\max}\bigl(\mathcal B(\phi)\bigr)
  =\lambda_{\max}\bigl(H(\phi)\bigr)
  \ge \frac{w^\dagger H(\phi) w}{w^\dagger w}
  =\frac{u^\dagger\mathrm{e}^{\phi V}u}{u^\dagger\mathrm{e}^{\beta K_0}u}
  =\frac{\mathrm{e}^{\phi\nu}}{u^\dagger\mathrm{e}^{\beta K_0}u}.
  $$
  选择 $\phi$ 的符号使 $\phi\nu\to+\infty$，最大本征值从零场处小于 $1$ 的正数连续增大至 $+\infty$。途中必在某个有限场值穿过 $+1$，使 $\det[I_N-\mathcal B(\phi)]=0$（权重发散并在越过该点后变号），且在 $\lambda_{\max}\ge 1$ 的整片半轴上玻色迹发散。
- **一般含配对情形**：将稳定的自由项对角化为 $\hat H_0=E_0+\sum_{j=1}^N\epsilon_j\hat b_j^\dagger\hat b_j$（$\epsilon_j>0$）。若 $\mathrm{e}^{-\beta\hat H_0}\mathrm{e}^{\phi\hat V_\gamma}$ 为迹类，它在 $\hat H_0$ 正交归一能量本征基 $|m\rangle$ 中的对角元之和 $\sum_m\mathrm{e}^{-\beta E_m}\langle m|\mathrm{e}^{\phi\hat V_\gamma}|m\rangle=\operatorname{Tr}(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V_\gamma}\mathrm{e}^{-\beta\hat H_0/2})$ 必须有限。取准粒子简正模的归一化相干态 $|\psi_z\rangle=\mathrm{e}^{-|z|^2/2}\mathrm{e}^{\hat b^\dagger z}|0_{\mathrm{qp}}\rangle$。由于相干态的占据数分布 $|z_j|^{2n}/n!$ 快于任意指数衰减，态 $\mathrm{e}^{\beta\hat H_0/2}|\psi_z\rangle$ 范数有限，平方为 $\langle\psi_z|\mathrm{e}^{\beta\hat H_0}|\psi_z\rangle=\mathrm{e}^{\beta E_0}\exp[\sum_j(\mathrm{e}^{\beta\epsilon_j}-1)|z_j|^2]$。用归一化后的 $|\Phi_z\rangle\propto\mathrm{e}^{\beta\hat H_0/2}|\psi_z\rangle$ 估计正算符的迹，并利用实指数函数的凸性 $\langle\psi_z|\mathrm{e}^{\phi\hat V_\gamma}|\psi_z\rangle\ge\mathrm{e}^{\phi\langle\psi_z|\hat V_\gamma|\psi_z\rangle}$，得到
  $$
  \operatorname{Tr}\!\left(\mathrm{e}^{-\beta\hat H_0/2}\mathrm{e}^{\phi\hat V_\gamma}\mathrm{e}^{-\beta\hat H_0/2}\right)
  \ge \frac{\langle\psi_z|\mathrm{e}^{\phi\hat V_\gamma}|\psi_z\rangle}{\langle\psi_z|\mathrm{e}^{\beta\hat H_0}|\psi_z\rangle}
  \ge \mathrm{e}^{-\beta E_0+\phi c'}
  \exp\!\left[\phi\,x^\mathsf{T}Q x-\sum_{j=1}^N(\mathrm{e}^{\beta\epsilon_j}-1)|z_j|^2\right],
  $$
  其中 $x=(\operatorname{Re}z,\operatorname{Im}z)^\mathsf{T}\in\mathbb{R}^{2N}$，实对称矩阵 $Q\ne 0$ 是 $\hat V_\gamma$ 二次型在准粒子相干态下的系数矩阵。取 $Q$ 的一个非零本征方向 $Q x_0=q_0 x_0$（$q_0\ne 0$），选定有限实数 $\phi$ 使 $\phi q_0>\max_j(\mathrm{e}^{\beta\epsilon_j}-1)$，再令 $x=R x_0$（$R\to\infty$），右端无界，故该构型不满足迹类收敛。证毕。

结合[时间反演判据笔记](../../../note/ConvergentBosonicTRS_zh.tex)，这就给出了一条面向实际模型完全初等、可直接检验的无符号充分判据：**将哈密顿量写为 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat H_0,\hat O_\gamma$ 厄米），只需检查（1）$\hat H_0$ 自由激发能严格为正，（2）所有非标量通道 $\lambda_\gamma\ge 0$，（3）存在满足 $\Theta^2=\pm I$ 的反幺正变换 $\Theta$ 使 $\Theta\hat H_0\Theta^{-1}=\hat H_0$ 且每个非零通道满足 $\Theta\hat O_\gamma\Theta^{-1}=-\hat O_\gamma$（反幺正性同时将纯虚系数 $\mathrm{i}$ 变号，保持 $\mathrm{i}\hat O_\gamma$ 不变）。**

---

### 1.2 一般二次型通道在全温度区间上的充要性

若放宽“单通道相互作用各自厄米”的限制，允许辅助场算符写为 $\sqrt{\Delta\tau}\,\phi_{\ell\gamma}\hat W_\gamma$（其中单个 $-\frac12\hat W_\gamma^2$ 可以非厄米，仅要求多通道之和 $-\frac12\sum_\gamma\hat W_\gamma^2=\hat H_{\mathrm{int}}$ 厄米），但要求这套分解对给定的哈密顿量在**所有正逆温 $\beta>0$** 下都满足全构型迹收敛，则二次型反厄米依然是充要条件。

这一点的物理原因非常直接。在第 2.3 节将证明：单个构型 $\hat U$ 迹类收敛，要求其 Nambu 传播矩阵 $\mathcal M$ 对物理粒子-空穴度规 $\eta=\operatorname{diag}(I_N,-I_N)$ 满足严格收缩 $\mathcal M^\dagger\eta\mathcal M\prec\eta$。任取实数 $t\in\mathbb{R}$，在最后一个时间片单独取 $\phi_{L_\tau,\gamma}=t/\sqrt{\Delta\tau}$、其余场取零（对任意 $\beta>0$，实高斯场支撑集为整个实轴，该构型始终允许）。记零场完整 Nambu 传播矩阵为 $\mathcal M_0(\beta)$，该构型的完整 Nambu 矩阵为 $\mathcal M_\beta(t)=\mathcal M_0(\beta)\mathrm{e}^{t A_\gamma}$，收敛性要求对所有 $\beta>0$ 都有 $\mathcal M_\beta(t)^\dagger\eta\mathcal M_\beta(t)\prec\eta$。令高温极限 $\beta\to 0^+$，自由热抑制 $\mathcal M_0(\beta)\to I_{2N}$ 退化为恒等矩阵，连续性给出

$$
(\mathrm{e}^{t A_\gamma})^\dagger\eta(\mathrm{e}^{t A_\gamma})\preceq\eta
\qquad (\forall t\in\mathbb{R}).
$$

因为 $t$ 可取正负两号，在 $t=0$ 处分别沿正负方向求导即得等式

$$
\eta A_\gamma + A_\gamma^\dagger\eta = 0.
$$

将一般 Nambu 生成元 $A_\gamma=\begin{pmatrix}K&\Delta\\-\overline{\Delta'}&-K^\mathsf{T}\end{pmatrix}$（对应多体二次型 $\hat a^\dagger K\hat a+\frac12\hat a^\dagger\Delta(\hat a^\dagger)^\mathsf{T}+\frac12\hat a^\mathsf{T}\overline{\Delta'}\hat a$，见[补充材料](../../../SM.tex)式 (S15)–(S16)）代入上式：

$$
\eta A_\gamma + A_\gamma^\dagger\eta
=\begin{pmatrix}K+K^\dagger & \Delta+\Delta'\\ \overline{\Delta'}+\Delta^\dagger & K^\mathsf{T}+K^*\end{pmatrix}=0
\quad\Longleftrightarrow\quad
K^\dagger=-K,\quad \Delta'=-\Delta.
$$

这恰好等价于多体算符 $\hat W_\gamma$ 的二次型部分严格反厄米！高温下没有热衰减兜底，任何非幺正的辅助场演化在正反两个场方向中至少有一侧会放大玻色态。

---

### 1.3 固定温度下超出反厄米的具体例子（双轨道四元数通道模型）

如果**固定逆温 $\beta>0$**，同时允许多通道非厄米平方相互抵消，则辅助场算符确实可以超出反厄米条件。这一精确可解例子来自[参考 01](01_gpt_hs_channels_zh.md) 第 2 节（及[参考 02](02_gpt_semigroup_metrics_zh.md) 第 4 节）。

考虑两个轨道 $a,b$，每个轨道含自旋 $\uparrow,\downarrow$ 两个玻色分量（共 $N=4$ 个玻色模式），物理哈密顿量为轨道间排斥的厄米模型：

$$
\hat H = (\epsilon+4g)(\hat n_a+\hat n_b) + 4g\,\hat n_a\hat n_b,
\qquad \epsilon>0,\quad g>0.
$$

取实参数 $r>1$ 和四个四元数基矩阵 $q\in\{I_2,\mathrm{i}\sigma_x,\mathrm{i}\sigma_y,\mathrm{i}\sigma_z\}$，构造四个粒子数守恒的一体算符：

$$
\hat L_q = \hat a^\dagger q\hat b,\qquad
\hat X_q(r) = r\hat L_q - r^{-1}\hat L_q^\dagger.
$$

这个构造依赖两条精巧的代数性质：
1. **单通道非厄米，四通道平方和恢复厄米相互作用**：当 $r>1$ 时，$\hat X_q(r)^\dagger = r\hat L_q^\dagger - r^{-1}\hat L_q \ne -\hat X_q(r)$，并非反厄米。展开单个平方得 $\hat X_q(r)^2 = r^2\hat L_q^2 + r^{-2}(\hat L_q^\dagger)^2 - \hat L_q\hat L_q^\dagger - \hat L_q^\dagger\hat L_q$，其中前两项非厄米。但对四个 $q$ 求和时，Pauli 矩阵完备关系给出 $\sum_q q_{\alpha\beta}q_{\gamma\delta}=2(\delta_{\alpha\beta}\delta_{\gamma\delta}-\delta_{\alpha\delta}\delta_{\beta\gamma})$，与玻色算符 $\hat a_\alpha^\dagger\hat a_\gamma^\dagger\hat b_\beta\hat b_\delta$ 收缩后因 $[\hat b_\beta,\hat b_\delta]=0$ 恒为零，故 $\sum_q\hat L_q^2=\sum_q(\hat L_q^\dagger)^2=0$。同时交叉项里的 $r$ 与 $r^{-1}$ 相乘消去，$\sum_q(\hat L_q\hat L_q^\dagger+\hat L_q^\dagger\hat L_q)=4\hat n_a\hat n_b+4(\hat n_a+\hat n_b)$，准确重现 $\hat H=\epsilon(\hat n_a+\hat n_b)-g\sum_q\hat X_q(r)^2$。四个通道还共同保持 Kramers 时间反演 $\Theta=\mathrm{i}\sigma_y\mathcal K$（$\Theta^2=-I$）。
2. **共享相似变换阻止多时间片累积放大**：在 $(a_\uparrow,a_\downarrow,b_\uparrow,b_\downarrow)^\mathsf{T}$ 单粒子基底下，四个通道的一体矩阵具有共同的相似分解
   $$
   B_q(r)=\begin{pmatrix}0 & r q\\ -r^{-1}q^\dagger & 0\end{pmatrix}
   = S\begin{pmatrix}0 & q\\ -q^\dagger & 0\end{pmatrix}S^{-1},
   \qquad S=\operatorname{diag}(r I_2, I_2).
   $$
   中间矩阵严格反厄米，指数化后为幺正矩阵。因此任意 $L_\tau$ 个时间片相乘时，中间所有的 $S^{-1}$ 与 $S$ 逐一抵消，完整单粒子传播必形如
   $$
   \mathcal B(\phi) = \mathrm{e}^{-\beta\epsilon}\,S\,V(\phi)\,S^{-1},
   \qquad V(\phi)\in U(4).
   $$
   物理上，粒子从 $b$ 跳到 $a$ 振幅放大 $r$ 倍，但要想再跳回 $b$ 振幅必须乘 $r^{-1}$ 缩回原大小，任意多次跳跃最多只产生**一次** $r$ 倍放大。单粒子最大奇异值的上界为 $r\mathrm{e}^{-\beta\epsilon}$（当单通道旋转角取 $\pi/2$ 将 $b$ 完全翻到 $a$ 时取到该值）。

由此得到精确充要阈值：**该分解全构型迹收敛当且仅当 $\beta\epsilon>\ln r$**。例如固定 $\beta\epsilon=\ln 3$ 并取 $r=2$，则所有辅助场项均非反厄米，但全构型迹一致绝对收敛且采样权重严格为正。一旦升温至 $\beta\le(\ln 2)/\epsilon$，热衰减压不住单次轨道翻转放大，交换构型的迹即发散，与 1.2 节的全温度结论完全吻合。

---

## 2. 本目录三份参考材料的逐篇讲解与评析

### 2.1 参考 01：[HS 通道与热衰减](01_gpt_hs_channels_zh.md)（GPT 会话一）

**内容主线。** 全文分三节：第 1 节讨论标准厄米平方分解 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$ 的充要条件；第 2 节构造上文 1.3 节的双轨道四元数模型；第 3 节讨论粒子数守恒一般通道在“固定时间片数 $L$、允许调节化学势 $\mu$”下的收敛条件。

**核查与评析：**
1. **第 1 节数学结论正确，但证明路线过于迂回。** 为证明吸引平方项 $\lambda_\gamma<0$ 破坏迹收敛，作者引入了量子光学中的热态 Glauber–Sudarshan 相干态积分表示（引用 Tatsi 等人的附录公式），又在结尾动用无界自伴算符的定义域论证来衔接迹范数。事实上，直接用本文 1.1 节的相干态单态试探界（或粒子数守恒下的正定相似变换与 Rayleigh 商）只需数行初等代数即可完成证明。
2. **第 2 节完全正确，且揭示了“本征值收敛不等于多体迹收敛”。** 在双轨道模型中，$\mathcal B(\phi)=\mathrm{e}^{-\beta\epsilon}SV(\phi)S^{-1}$ 与 $\mathrm{e}^{-\beta\epsilon}V(\phi)$ 相似，因此单粒子本征值模长恒为 $\mathrm{e}^{-\beta\epsilon}<1$，行列式 $\det[I_4-\mathcal B(\phi)]$ 完全不随 $r$ 改变。当取 $\beta\epsilon=\ln 3,\ r=4$ 时，交换构型的单粒子最大奇异值为 $4/3>1$，将 $m$ 个玻色子放入输入模式即放大 $(4/3)^m\to\infty$，多体算符已非有界（更非迹类），但形式代入行列式公式仍会算出有限正数 $100/81$。原稿没有突显使这一构造得以成立的前提是**单通道相互作用 $-\hat X_q^2$ 本身非厄米**。
3. **第 3 节的“固定片数 $L$ 调化学势”判据在连续虚时间极限下失效。** 第 3 节指出：对固定的有限片数 $L$，存在足够低的 $\mu$ 使全构型收敛 $\iff$ 每个通道单粒子生成矩阵 $A_\gamma$ 可对角化且谱在虚轴上（保证单因子 $\sup_{t\in\mathbb{R}}\|\mathrm{e}^{t A_\gamma}\|=M_\gamma<\infty$）。数学上，固定 $L$ 时总放大至多为 $\prod M_\gamma^L$，自然能靠极负的 $\mu$ 压住；但若不同通道不共享同一个相似变换矩阵 $S$（例如两模系统取 $B_1=\left(\begin{smallmatrix}0&r\\-r^{-1}&0\end{smallmatrix}\right)$ 与 $B_2=B_1^\mathsf{T}$），交替作用 $L$ 片会产生 $r^L$ 倍累积放大。加密时间片取 Trotter 极限 $\Delta\tau=\beta/L\to 0$ 时，维持收敛所需的化学势按 $\mu\lesssim -(\ln r)/\Delta\tau\to-\infty$ 发散（上述 $B_1,B_2$ 对应的连续哈密顿量本身也没有下界）。因此物理上合理的量词必须要求同一有限 $\mu$ 对任意细切片都成立，这正是参考 02 第 2 节解决的问题。

---

### 2.2 参考 02：[收缩半群与度规](02_gpt_semigroup_metrics_zh.md)（GPT 会话二）

**内容主线。** 第 1 节用简洁的相干态试探界重证标准平方分解的充要条件；第 2 节对粒子数守恒模型给出“同一有限化学势对所有切片数 $L\ge 1$ 有效”的充要条件；第 3、4 节及附记讨论含配对演化的收缩半群条件与物理度规的关系。

**核查与评析：**
1. **第 2 节的“共同正定度规”翻译成直观语言就是“同时相似于反厄米矩阵”。** 命题指出：固定 $\beta>0$，存在对任意切片数 $L\ge 1$ 都有效的有限负化学势，当且仅当存在共同正定厄米矩阵 $\eta_{\mathrm{sp}}\succ 0$ 满足
   $$
   V_a^\dagger\eta_{\mathrm{sp}}+\eta_{\mathrm{sp}}V_a=0\qquad (\forall a).
   $$
   原稿将其表述为半正定规划可行性问题，略显抽象。令可逆矩阵 $S=\eta_{\mathrm{sp}}^{1/2}$，上式直接化为 $(S V_a S^{-1})^\dagger + (S V_a S^{-1})=0$，物理含义一目了然：**在单粒子空间做一次固定的非幺正基底重标度 $\hat{\tilde a}=S\hat a$ 后，所有辅助场通道同时变为严格反厄米算符**。必要性证明利用任意大 $L$ 将有限串辅助场脉冲压缩到 $\beta$ 末端（使中间自由演化趋于恒等），推出辅助场生成的矩阵群一致有界，再对紧群取 Haar 不变平均 $\eta_{\mathrm{sp}}=\int\mathrm{d}g\,g^\dagger g\succ 0$，数学上完全严密。这也表明，在粒子数守恒且允许连续细分时间片的前提下，任何能靠化学势稳定的非反厄米分解本质上都只是反厄米通道的相似变换。
2. **第 3、4 节澄清了“一般半群度规”与“物理迹度规”的差别。** 在 Nambu 空间中，若给定任意厄米矩阵 $\eta$，线性辅助场生成元 $A(\phi)=A_0+\sum_a\phi_a A_a$ 在所有正时间和所有实场上保持收缩 $\mathrm{e}^{tA(\phi)^\dagger}\eta\mathrm{e}^{tA(\phi)}\preceq\eta$，充要条件是 $A_0^\dagger\eta+\eta A_0\preceq 0$ 且 $A_a^\dagger\eta+\eta A_a=0$。但**控制真实多体玻色迹是否有限的是唯一确定的物理伴随度规 $\eta_{\mathrm{ph}}=\operatorname{diag}(I_N,-I_N)$**（由 1.2 节推导已知，在该度规下 $A_a^\dagger\eta_{\mathrm{ph}}+\eta_{\mathrm{ph}}A_a=0$ 就是多体二次型反厄米）。若换用其他加权度规 $\eta$（如双轨道模型中的 $\eta=\operatorname{diag}(r^{-1}I_2,rI_2,-rI_2,-r^{-1}I_2)$），虽然每个时间片对任意 $\omega>0$ 都满足该 $\eta$ 的收缩不等式，但在 $\beta\omega\le\ln r$ 时真实玻色迹依然发散。因此脱离 $\eta_{\mathrm{ph}}$ 的一般度规半群不能在固定温度下自动保证物理迹收敛。

---

### 2.3 参考 03：魏忠超的半群构想（[原始 PDF](03_wei_semigroup_conjecture_original.pdf) 与 [中文分析稿](03_wei_semigroup_conjecture_zh.md)）

#### 魏忠超手稿的整体三步构想

魏忠超手稿提出了一条非常漂亮的逆向思路，试图直接从**物理配分函数有限性**推导出无符号模型的半群结构：
1. **手稿定理 1**：取物理度规 $\eta=\begin{pmatrix}I_N&0\\0&-I_N\end{pmatrix}$，单个构型 $W(\phi)$ 有限当且仅当完整 Nambu 传播矩阵 $\mathcal M(\phi)$ 位于 $\eta$-收缩半群的内部（即 $\mathcal M(\phi)^\dagger\eta\mathcal M(\phi)\prec\eta$）。
2. **手稿定理 2**：假设无符号问题（对每个 $\phi$，$W(\phi)>0$ 或 $+\infty$），且物理哈密顿量在巨正则系综下有下界、配分函数 $Z=\int\mathcal D\phi\,P_{\mathrm{HS}}(\phi)W(\phi)<\infty$。手稿认为若某个 $W(\phi_0)=+\infty$，其邻域对积分的贡献必为 $+\infty$，从而反推对**每一个** $\phi$ 都有 $W(\phi)<\infty$，故 $\mathcal M(\phi)$ 处处位于 $\eta$-收缩半群内部。
3. **手稿第 2 节猜想**：在物理度规 $\eta$ 的收缩半群上分别加入 $\Theta^2=+I$ 或 $\Theta^2=-I$ 的时间反演对称性，猜测恰好对应[收缩半群分类笔记](../../../note/ContractionSemigroupsQMC.tex)中的两类玻色半群——在[分类数据表](../../../note/contraction_semigroups_qmc/reference/time_reversal_subgroups.csv)中即为 **B05**（$\Theta_1^2=+I$）和 **B13**（$\Theta_1^2=-I$）。

值得指出的是，分类表中 B05 和 B13 正是用产生湮灭交换矩阵 $J_2=C=\begin{pmatrix}0&I_N\\I_N&0\end{pmatrix}$ 构造出物理度规 $\eta=Cg_{\mathrm{B}}=\operatorname{diag}(I_N,-I_N)$ 的那两类半群。如果要求线性 HS 分解的**每个时间片**都落在 B05 或 B13 中，其场方向条件 $\eta A_a+A_a^\dagger\eta=0$ **精确等价于辅助场二次型反厄米**！因此，魏忠超手稿的最终目标，实质上就是想从物理稳定性 $Z<\infty$ 出发证明“辅助场反厄米（物理度规收缩半群）”的必要性。

#### 三个环节的核查、证明修补与反例

1. **手稿定理 1：结论正确，原稿证明有漏洞，可用 $\hat U^\dagger\hat U$ 的 Bogoliubov 对角化初等修补。**
   - **原稿证明的问题**：原稿试图用 Bogoliubov 变换把 $\mathcal M(\phi)$ 对角化，通过前 $N$ 个本征值模长小于 $1$、后 $N$ 个大于 $1$ 来判定迹有限。但一般非厄米演化 $\mathcal M(\phi)$ 无法用保持 $\eta$ 的物理（幺正）Bogoliubov 变换对角化；若使用非幺正相似变换，就会像双轨道模型（$\beta\epsilon=\ln 3,\ r=4$）那样本征值仍在单位圆内而多体迹发散。
   - **五步初等修补证明**（也比[参考 02](02_gpt_semigroup_metrics_zh.md) 附记的高斯核 Takagi 分解直观得多）：虽然 $\hat U$ 非厄米，但正算符 $\hat\rho=\hat U^\dagger\hat U$ 严格厄米！利用 $(\hat\chi_\mu)^\dagger=(C\hat\chi)_\mu$、$\mathcal M^{-1}=-\Omega\mathcal M^\mathsf{T}\Omega$ 以及 $\Omega C=\eta,\ C\Omega=-\eta$，对算符演化关系 $\hat\chi\hat U=\hat U\mathcal M\hat\chi$ 两端取厄米共轭，立即得到
     $$
     \hat\chi\hat U^\dagger = \hat U^\dagger(C\overline{\mathcal M}^{-1}C)\hat\chi = \hat U^\dagger(\eta\mathcal M^\dagger\eta)\hat\chi,
     \qquad
     \hat\chi(\hat U^\dagger\hat U) = (\hat U^\dagger\hat U)(\eta\mathcal M^\dagger\eta\mathcal M)\hat\chi.
     $$
     非零高斯算符 $\hat U$ 迹类收敛 $\iff |\hat U|=(\hat U^\dagger\hat U)^{1/2}$ 迹类 $\iff \hat U^\dagger\hat U$ 是可归一化的厄米玻色热密度算符 $c\,\mathrm{e}^{-\sum_{j=1}^N E_j(\hat\beta_j^\dagger\hat\beta_j+1/2)}$（准粒子激发能 $E_j>0$）。对这个**厄米**二次型做标准物理 Bogoliubov 变换 $\hat\chi=T\hat\chi_{\mathrm{qp}}$（满足 $T^\dagger\eta T=\eta$），将 $\eta\mathcal M^\dagger\eta\mathcal M$ 对角化为 $\operatorname{diag}(\mathrm{e}^{-E_j},\mathrm{e}^{+E_j})$，左乘 $T^\dagger\eta=\eta T^{-1}$ 即得
     $$
     T^\dagger(\mathcal M^\dagger\eta\mathcal M-\eta)T
     =\operatorname{diag}(\mathrm{e}^{-E_1}-1,\dots,\mathrm{e}^{-E_N}-1,\ 1-\mathrm{e}^{+E_1},\dots,1-\mathrm{e}^{+E_N})\prec 0.
     $$
     反之，若 $\mathcal M^\dagger\eta\mathcal M-\eta\prec 0$，则所有 $E_j>0$，从而 $\operatorname{Tr}|\hat U|=\sqrt{c}\prod_{j=1}^N\frac{\mathrm{e}^{-E_j/4}}{1-\mathrm{e}^{-E_j/2}}<\infty$。把对角化对象从非厄米的 $\hat U$ 换成厄米正算符 $\hat U^\dagger\hat U$，手稿定理 1 就完全严密了。

2. **手稿定理 2：结论不成立——物理 $Z<\infty$ 且无符号并不能排除边界构型或局部迹类发散。**
   - [中文分析稿 03](03_wei_semigroup_conjecture_zh.md) 指出了“几乎处处有限推不出逐点有限”，并构造了一个辅助场以二次方 $|\phi-a|^2$ 进入指数的五维玩具例子来说明孤立奇点可积。其实无需借助非线性的玩具模型，标准**线性 HS 分解**中就有两类直接反例：
     - **反例 A（正权重极点在三维流形上可积）**：[可重整性笔记](../../../note/BAFQMC_Renormalizability_zh.tex)第 2 节的单格点双分量排斥 Bose–Hubbard 模型，在 $\mu=-3U/2$ 处写为自旋平方 $\hat H=2U(\hat S_x^2+\hat S_y^2+\hat S_z^2)$ 并作标准虚系数实高斯 HS 分解。物理配分函数 $Z<\infty$ 且平均粒子数有限；每个构型的单粒子矩阵属于 $SU(2)$，本征值 $\mathrm{e}^{\pm\mathrm{i}\theta}$ 全在单位圆上（均不在 $\eta$-收缩半群内部），正规化行列式权重 $W(\phi)=\frac{1}{4\sin^2(\theta/2)}>0$ 在 $\theta=0$ 子流形上发散到 $+\infty$。但由于 $SU(2)\cong S^3$ 在恒等元附近是三维流形，体积元 $\theta^2\mathrm{d}\theta$ 抵消了 $\theta^{-2}$ 奇点，极点邻域的积分完全有限且精确恢复物理 $Z$！
     - **反例 B（奇异值触及或越过半群边界，但行列式权重有界且积分精确）**：在 1.3 节的双轨道线性 HS 模型中取临界值 $r=\mathrm{e}^{\beta\epsilon}$（甚至取 $r>\mathrm{e}^{\beta\epsilon}$）。原哈密顿量有下界、$Z<\infty$ 且 $\langle\hat N\rangle<\infty$；在交换构型处单粒子最大奇异值达到或超过 $1$，$\mathcal M(\phi)$ 离开了 $\eta$-收缩半群内部（迹范数 $\operatorname{Tr}|\hat U(\phi)|=+\infty$），但正规化行列式权重 $W_{\det}(\phi)=\det[I_4-\mathrm{e}^{-\beta\epsilon}V(\phi)]^{-1}$ 在全空间有界、严格为正，且高斯积分精确等于 $Z$。
   - 此外，[中文分析稿 03](03_wei_semigroup_conjecture_zh.md) 第 3 节还澄清了魏忠超后续通信中关于“平均粒子数 $\langle\hat N\rangle<\infty$”的讨论：化学势 $\mu$ 位于 $Z(\mu)<\infty$ 收敛域内部可保证物理 $\langle\hat N\rangle<\infty$；同时需注意，即使采样权重 $W(\phi)>0$ 处处为正，粒子数分子 $\operatorname{Tr}[\hat N\hat U(\phi)]$ 在部分构型上仍可能取负值（例如两模相对密度通道在相位 $\pi$ 处为负），不能直接对粒子数分子套用正项不抵消的论证。

3. **手稿第 2 节猜想：完整乘积 $\mathcal M(\phi)$ 属于 B05/B13 内部，并不强制单个时间片也属于 B05/B13。**
   - 双轨道模型取 $1<r<\mathrm{e}^{\beta\epsilon}$ 时，所有构型的**完整乘积** $\mathcal M(\phi)$ 均满足 $\mathcal M(\phi)^\dagger\eta\mathcal M(\phi)\prec\eta$ 并保持 $\Theta^2=-I$，即完整演化矩阵处处落在 B13 内部；但单个辅助场时间片并不满足 $\eta A_q+A_q^\dagger\eta=0$，不属于 B13。只有补充“单通道相互作用各自厄米”（1.1 节）或“同一分解对任意正温度 $\beta>0$ 均收敛”（1.2 节），才能从完整乘积收敛严格推回单时间片属于 B05/B13（即辅助场项反厄米）。

---

## 3. 小结：面向论文的实用无符号判据表述

综合以上分析，若希望在论文与补充材料中给出既严谨自洽、又便于凝聚态与量子蒙特卡洛同行直接套用和构造模型的表述，最自然的落点是**针对标准厄米平方 HS 分解给出充要收敛判据，并与单 TRS 定理合成为完整的无符号充分判据**：

> 将玻色哈密顿量（含化学势与单体修正）写为 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$，其中 $\hat H_0$ 和各非标量通道 $\hat O_\gamma$ 均为厄米二次型，并对每个平方通道引入独立的实高斯辅助场。
> 1. **全构型玻色迹收敛的充要条件**是：$\hat H_0$ 的自由（或 Bogoliubov）激发能全部严格为正（$\operatorname{Tr}\mathrm{e}^{-\beta\hat H_0}<\infty$），且所有非标量通道均满足 $\lambda_\gamma\ge 0$（即非零辅助场项 $\mathrm{i}\sqrt{2\Delta\tau\lambda_\gamma}\,\phi_{\ell\gamma}\hat O_\gamma$ 全为反厄米）。
> 2. **无符号问题的充分判据**：在上述收敛条件下，只要存在一个满足 $\Theta^2=+I$ 或 $\Theta^2=-I$ 的反幺正时间反演对称性 $\Theta$，使 $\Theta\hat H_0\Theta^{-1}=\hat H_0$ 且每个非零通道满足 $\Theta\hat O_\gamma\Theta^{-1}=-\hat O_\gamma$，则所有辅助场构型的采样权重均有限且严格为正。

若需在补充材料或后续长文中讨论更一般的非厄米多通道分解，则可进一步指出：要求对所有温度 $\beta>0$ 收敛时反厄米条件仍然充要；固定温度 $\beta$ 时则可用 1.3 节的双轨道模型展示收敛域如何通过共享基底重标度而适度拓宽。
