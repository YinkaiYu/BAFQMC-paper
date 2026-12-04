# 三角晶格上满足逐构型迹收敛条件的粒子数上界

在给定温度、尺寸和相互作用下，从下方把化学势提高到带底，BAFQMC 能达到多大的平均粒子数？对于粒子数守恒的两味三角晶格模型，这个上界是端点热平均 $N_*=\lim_{\mu\uparrow-3t}\langle N\rangle$。在 $3\times3$ 晶格上，自由系统的 $N_*$ 发散，任意 $U>0$ 都使它有限。在 $\beta t=4$ 时，BAFQMC 测得 $U/t=1/64,\ 1/8,\ 1$ 对应的端点粒子数分别为 $41.80(20),\ 5.580(12),\ 0.08177(10)$。

[理论分析与推导](theory_zh.md)从[收敛玻色迹的 TRS 笔记](../../note/ConvergentBosonicTRS_zh.tex)出发，给出端点有限性的理由、弱耦合的严格估计和强耦合极限。一般 $U$ 下的端点曲线由以下数值测量给出。关于其他模型如何判断逐构型收敛，可参阅[同日的收敛条件研究](../2026-12-04_convergent_condition/README.md)。

## 从收敛区逼近带底

取正跃迁 $t$、零配对 $\Delta=0$ 和周期边界。令 $\delta=(-3t-\mu)/t$，以 $\delta>0$ 从带底下方趋近端点。下面三组计算均取主时间步 $\Delta\tau\,t=0.01$，以 $0.02$ 作配对核对。图中的误差棒为一个统计标准误。

![不同化学势下粒子数随相互作用的变化，以及相对最近内侧点的偏差](figures/band_edge_boson_number.png)

在 $3\times3$、$\beta t=4$ 下，六个内侧点从 $\delta=0.03$ 排到 $3\times10^{-7}$。弱相互作用处最容易看出接近过程。例如 $U/t=1/64$ 时，$\delta=0.03$ 处为 $15.492(15)$，到最近内侧点已达到 $41.80(20)$。用相同的场比较，直接取 $\delta=0$ 只再增加 $0.000896(15)$ 个粒子。两点各自的统计误差约为 $0.20$，配对差的误差小得多。端点的零场恰有极点，最近内侧点则满足逐构型收敛条件，两种取值在该精度下给出相同的粒子数。[内侧扫描数据](tables/band_edge_scan.csv) · [端点与最近内侧点](tables/band_edge_endpoint.csv)

## 端点曲线以及理论对照

![端点粒子数、零与单粒子扇区近似及解析上下界](figures/band_edge_endpoint_theory.png)

左图对照只保留真空和一个粒子所得的热平均。该值随密度降低而接近测量，例如 $U/t=2$ 时为 $0.00134008$，BAFQMC 给出 $0.0014247(12)$。右图画出连续虚时间理论的严格上下界。它们约束端点的位置，其中弱耦合处的上界与实际粒子数相距很远。[解析界数表](tables/band_edge_bounds.csv)

在相同的 $3\times3$ 系统上，还可以直接对角化固定总粒子数的哈密顿量，并把真空至四粒子扇区合在一起求热平均。逐扇区计算既能取连续虚时间，也能采用与采样相同的 400 个时间片。这样可以分别看到粒子数截断与时间离散的影响。

| $U/t$ | $n\le4$，连续虚时间 | $n\le4$，$\Delta\tau\,t=0.01$ | BAFQMC，$\Delta\tau\,t=0.01$ |
|---:|---:|---:|---:|
| 0.5 | 0.654272 | 0.654288 | 0.6766(13) |
| 1 | 0.0817176 | 0.0817200 | 0.08177(10) |
| 2 | 0.00142563 | 0.00142570 | 0.0014247(12) |

高粒子数扇区只能提高精确热平均。$U/t=0.5$ 时，它们的贡献在统计精度内清楚可见。$U/t=1,2$ 时，四粒子截断值与同时间步的 BAFQMC 测量之差均小于一个标准误。[逐扇区配分函数及截断热平均](tables/sector_check.csv)

## 温度与尺寸

空间边长取 $L=3,6,9$，均为 3 的倍数，使两个带底动量都落在允许的动量网格上。温度扫描固定 $L=3$，尺寸扫描固定 $\beta t=4$，共用 $L=3,\ \beta t=4$ 的七个相互作用点。每格密度 $\rho=N_*/L^2$ 包含两种味。

![温度与尺寸对端点密度和总粒子数的影响](figures/band_edge_scaling.png)

以 $U/t=1/8$ 为例，降温使同一晶格上的总粒子数与密度一起降低。固定温度扩大晶格时，两者的变化方向相反。

| $L$ | $\beta t$ | 端点总粒子数 | 每格密度 |
|---:|---:|---:|---:|
| 3 | 2 | 12.356(77) | 1.3729(86) |
| 3 | 4 | 5.580(12) | 0.61996(129) |
| 3 | 8 | 2.2285(59) | 0.24762(65) |
| 6 | 4 | 5.952(14) | 0.16533(40) |
| 9 | 4 | 8.475(19) | 0.10463(23) |

七个已测相互作用点均呈现相同的温度和尺寸趋势。在表中，$6\times6$ 到 $9\times9$ 的密度仍下降约 $37\%$，有限尺寸效应明显。[温度与尺寸数据，共 35 个参数点](tables/band_edge_scaling.csv)

## 采样与复现

每个样本是一组独立实高斯辅助场。以两味行列式权重 $W$ 重加权，单构型总粒子数为 $2\operatorname{Re}\operatorname{tr}[(I-B)^{-1}-I]$，其中 $B$ 是包含化学势的单味传播矩阵。粒子数由加权分子、分母的样本均值之比估计。两者都减去同一个已知高斯均值为零的控制变量以降低方差。标准误由独立样本块计算，保留分子与分母的相关性。主扫描每个 $U$ 使用 73,728 个场样本，分为 768 块。尺寸和温度扫描的样本数与随机种子逐行记录。

细、粗时间步共用高斯增量，端点与最近内侧点也共用场。以 $U/t=1/64,\ L=3,\ \beta t=4$ 为例，从 $0.02$ 改到 $0.01$ 后总粒子数的配对变化为 $-0.0122(38)$。单点误差棒仅含统计误差，时间步差另列于 CSV。

从仓库根目录在 Linux 或 WSL 下运行以下命令，需要 Python 3、NumPy 和 Matplotlib。三个扫描程序重建 BAFQMC 数表，三个绘图程序生成对应的图，其中端点绘图程序也重建解析界数表。最后一条命令独立重算本目录的扇区核对表。

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 reproducibility/tools/scan_band_edge.py
python3 reproducibility/tools/scan_band_edge.py --endpoint
python3 reproducibility/tools/scan_band_edge_scaling.py
python3 reproducibility/tools/plot_band_edge_endpoint.py
python3 reproducibility/tools/plot_band_edge.py
python3 reproducibility/tools/plot_band_edge_scaling.py
python3 research/2026-12-04_band_edge_particle_number/analysis/verify_sectors.py
~~~

主扫描程序将数据写至 [reproducibility/data/number_conserving](../../reproducibility/data/number_conserving)，绘图程序将图写至仓库根目录的 `pdf/`。本目录的 [tables](tables) 与 [figures](figures) 保存此轮数表和图的快照。图另有矢量版，可下载[内侧扫描 PDF](figures/band_edge_boson_number.pdf)、[端点与理论对照 PDF](figures/band_edge_endpoint_theory.pdf) 和[温度与尺寸 PDF](figures/band_edge_scaling.pdf)。

数值工作的三个来源提交依次为 `2e43abb`（内侧扫描）、`15b212b`（端点与解析界）、`9e93fc1`（温度与尺寸）。[早期试算记录](analysis/pilot/runs.txt)保留了 128、256 片时的输出及原文件名；对应的[时间步比较](analysis/pilot/endpoint_n_20261118.py)和[内侧比较](analysis/pilot/endpoint_left_check.py)程序接受 $U/t$、片数、块数和种子四个参数。早期输出未记录种子。内侧比较输出中的 `coarse` 表示同时间步的 $\delta=10^{-6}$ 对照值。正式曲线使用上面带种子的主扫描。
