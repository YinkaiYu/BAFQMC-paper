# BAFQMC 全构型玻色迹收敛的充要判据

在连续实辅助场表示下，[收敛玻色辅助场权重的时间反演判据](../../note/ConvergentBosonicTRS_zh.tex)证明了：只要零场参考权重为正（$W(0)>0$）、每个辅助场构型的玻色迹绝对收敛，且各虚时间片共享同一个满足 $\Theta^2=\pm I$ 的物理时间反演对称性（TRS），所有构型的权重就严格为正（$W(\phi)>0$）。本目录研究并完整回答：**无需逐构型计算完整传播矩阵的奇异值，如何直接从哈密顿量与 Hubbard–Stratonovich（HS）分解判断所有辅助场构型的玻色迹都收敛？“辅助场项反厄米”究竟是否必要？**

完整的初等充要性证明、显式化学势界、具体模型与半群分析见 **[理论推导与具体模型（theory_zh.md）](theory_zh.md)**，独立数值核验程序为 **[verify.py](verify.py)**。

## 主要结论

1. **标准厄米平方 HS 分解下，反厄米条件就是严格充要条件（定理 1）。**  
   将相互作用写为厄米二次型算符的平方和 $\hat H=\hat H_0+\sum_\gamma\lambda_\gamma\hat O_\gamma^2$（$\hat O_\gamma^\dagger=\hat O_\gamma$ 非纯标量，允许含配对项）并用标准实高斯场解耦时，在任意给定逆温 $\beta>0$ 与有限切片数 $L_\tau\ge1$ 下，全构型迹收敛**当且仅当**：(i) 零场二次型 $\hat H_0$ 的单粒子（或 Bogoliubov 准粒子）激发能严格为正；(ii) 所有通道 $\lambda_\gamma>0$，即所有辅助场耦合项 $\mathrm i\sqrt{2\Delta\tau\lambda_\gamma}\,\phi_{\gamma\ell}\hat O_\gamma$ 均为反厄米算符。只要出现任何一个 $\lambda_\gamma<0$ 的实厄米辅助场通道，无界的实高斯场总能在大场区压倒固定的自由热衰减，使玻色迹发散。

2. **要求对所有温度均有效时，广义二次型通道也必须反厄米（定理 2）。**  
   即便允许一般复二次型与配对通道 $\hat H=\hat H_0-\frac12\sum_\gamma\hat V_\gamma^2$，只要要求同一分解在任意逆温 $\beta>0$ 下均全构型收敛，每个 $\hat V_\gamma$（除标量常数外）仍必须严格反厄米。

3. **固定温度下允许非厄米二次型通道时，反厄米并非必要，充要条件是“同时相似反厄米化”（定理 3）。**  
   对粒子数守恒的广义通道 $\hat V_\gamma=\hat{\bm a}^\dagger B_\gamma\hat{\bm a}$ 与自由项 $\hat H_0=\hat{\bm a}^\dagger(h_{\rm kin}-\mu I_N)\hat{\bm a}$，固定 $\beta>0$，存在有限化学势区间 $\mu<\mu_c$ 使任意时间切片数 $L_\tau\ge1$ 下全构型迹收敛，**当且仅当存在同一个可逆矩阵 $S$，将所有辅助场单粒子矩阵 $S^{-1}B_\gamma S$ 同时化为反厄米矩阵**（等价于存在正定厄米矩阵 $\eta=(SS^\dagger)^{-1}\succ0$ 满足线性方程组 $B_\gamma^\dagger\eta+\eta B_\gamma=0$）。一旦满足该条件，无需计算构型奇异值，显式条件
   $$
   \mu<\lambda_{\min}-\frac{1}{\beta}\ln\bigl(\|S\|\,\|S^{-1}\|\bigr)
   $$
   （其中 $\lambda_{\min}$ 为 $S^{-1}h_{\rm kin}S$ 厄米部分的最小本征值）直接保证全构型收敛。若不同通道需要不相容的重标度矩阵，交替旋转会在多个时间片之间形成参量泵浦，使单粒子振幅随切片数指数发散。

4. **超出反厄米条件的具体可解模型与 $\Theta^2=\pm I$ 对称性选择定则（定理 4）。**  
   - **纯收敛最简两模例**：排斥模型 $\hat H=(\epsilon+g)(\hat n_b+\hat n_c)+2g\hat n_b\hat n_c$ 可由两个非反厄米通道 $\hat V_1=r\hat b^\dagger\hat c-r^{-1}\hat c^\dagger\hat b$ 与 $\hat V_2=\mathrm i(r\hat b^\dagger\hat c+r^{-1}\hat c^\dagger\hat b)$（$r>1$）精确解耦，全构型收敛充要阈值为 $\beta\epsilon>\ln r$。
   - **$\Theta^2=+I$ 刚性定理**：若粒子数守恒厄米相互作用保持 $\Theta^2=+I$ 的物理 TRS 且满足定理 3，则所有通道必定已经严格反厄米。
   - **$\Theta^2=-I$ 无符号非反厄米四模模型**：两个自旋 $1/2$ Kramers 双重态轨道上的排斥模型 $\hat H=(\epsilon+2g)(\hat n_a+\hat n_b)+2g\hat n_a\hat n_b$，经四个通道 $\hat V_q=r\hat a^\dagger q\hat b-r^{-1}\hat b^\dagger q^\dagger\hat a$（$q\in\{I_2,\mathrm i\sigma_x,\mathrm i\sigma_y,\mathrm i\sigma_z\},\ r>1$）解耦后保持 $\Theta=\mathrm i\sigma_y\mathcal K$（$\Theta^2=-I$）。全构型迹收敛充要条件精确为 $\beta\epsilon>\ln r$；当 $1<r<\mathrm e^{\beta\epsilon}$ 时，四个辅助场通道均带有非零厄米部分，同时所有构型求迹绝对收敛且权重严格为正（$W(\phi)>0$）。

5. **收缩半群构想的核查结论。**  
   结合合作者魏忠超的[收缩半群原稿](references/03_wei_semigroup_conjecture_original.pdf)，[theory_zh.md 第 5 节](theory_zh.md)区分了“逐时间片属于物理收缩半群 $\eta_{\rm ph}$”（等价于反厄米）与“固定温度下完整乘积进入 $\eta_{\rm ph}$ 内部”（允许上述 $1<r<\mathrm e^{\beta\epsilon}$ 的非反厄米分解），并说明了为何系综的 $Z<\infty$ 与正权重允许零测度的半群边界奇点，不能单独推出逐构型迹收敛。

## 目录结构与参考材料归档

| 文件 / 来源 | 主要内容 |
| --- | --- |
| **[theory_zh.md](theory_zh.md)** | 完整的初等充要性证明（定理 1–4）、显式化学势界、具体非反厄米模型与收缩半群分析 |
| **[verify.py](verify.py)** | 全部定理、算符恒等式、精确阈值与四维 Gauss–Hermite 配分函数求积的独立验证程序 |
| 01 · GPT 会话一 · [HS 通道与热衰减](references/01_gpt_hs_channels_zh.md) | 讨论厄米平方通道充要性、四模排斥模型阈值及固定切片数下的单通道谱条件 |
| 02 · GPT 会话二 · [收缩半群与度规](references/02_gpt_semigroup_metrics_zh.md) | 讨论任意细分切片下的共同正定度规条件、Nambu 收缩半群不等式与四模配对变形 |
| 03 · 魏忠超（Zhong-Chao Wei）· [构想与分析](references/03_wei_semigroup_conjecture_zh.md) · [原始 PDF](references/03_wei_semigroup_conjecture_original.pdf) | 探讨从正权重系综 $Z<\infty$ 反推物理收缩半群内部的构想，并分析平均粒子数与零测度奇点 |
| 04 · Gemini 4 Carbon / Gemini 4 Neon 讲解会话 · [反厄米条件的充要性边界、物理度规与材料评析](references/04_gemini_anti_hermitian_criteria_and_review_zh.md) | 按三类设定梳理反厄米条件的充要性边界，展开物理度规与收缩半群分析，并对参考材料 01–03 作逐篇核查与评析 |

## 复现验证

从仓库根目录在 Linux 或 WSL 下运行以下命令即可复现全部代数与数值检验（仅依赖 Python 3 与 NumPy）：

```sh
python3 research/2026-12-04_convergent_condition/verify.py
```
