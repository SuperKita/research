# 研究能力档案与去重基线

更新时间：`2026-12-07`（`Asia/Shanghai`）。本档案依据 E 盘已有研究材料的只读快照整理（未重跑原工程脚本），仅用于每日 arXiv 选题的能力匹配与严格去重。

## 一、明确掌握的核心工具与能力

- **MadGraph 对撞机唯象计算**：实际工作中已涵盖信号与复杂标准模型多末态本底产生、生成层过滤与分通道权重合并，以及 `Pythia8 + Delphes` 探测器模拟链。
- **micrOMEGAs 暗物质唯象计算**：非阿贝尔隐藏规范模型导入、微扰冻结出丰度、直接/间接探测截面与粒子谱计算。
- **FeynRules 模型编写**：从拉氏量编写新物理模型文件、检查规范不变性与耦合约定，导出 UFO 及 `micrOMEGAs` 等计算后端接口。
- **机器学习数据处理**：事件级特征工程、多分类 `XGBoost`、K-fold OOF 模板构建、统计工作点优化、分箱轮廓似然比检验与 toy 校准。
- **选题开放边界**：不局限于 ALP 和隐藏五重态，优先寻找能发挥上述全部或多项工具组合优势的新模型、新观测量与可证伪唯象问题。

## 二、已有主力工作与去重边界

### 1. ALP 对撞机唯象工作（最新定稿：`2026-12-05`）

- **主入口**：`E:\ALP_revison\ALP_FCCee_Handover\01_manuscript\main.tex`（干净稿 `main_clean.tex`，交接说明 `README.md`，PDF `E:\Discriminating_photophobic_axion_like_particles_through_electron_kinematics_at_FCC_ee.pdf`）。
- **题目**：*Discriminating photophobic axion-like particles through electron kinematics at FCC-ee*。
- **核心设定与已完成内容**：
  - FCC-ee $\sqrt{s}=240\,\mathrm{GeV}$，积分亮度 $10.8\,\mathrm{ab}^{-1}$，过程 $e^+e^-\to e^+e^-a$（ALP 逃逸探测器形成缺失动量）。
  - 对比基准为疏光（photophobic，$C_{BB}=-C_{WW}$）与亲光（photophilic，$C_{BB}=C_{WW}$）；两者共享相同的赝标量洛伦兹张量结构，电弱规范耦合已因子提出，**不是不同 CP 本征态的对比**。
  - 已完成 `MadGraph + Pythia8 + Delphes (IDEA 卡)` 全链路模拟，纳入完整 SM 本底（$e^+e^-\nu\bar\nu$、$e^+e^-\gamma$、$Z$-pole、$W^+W^-$、$\tau^+\tau^-$）。
  - 采用 7 维运动学特征的三分类 `XGBoost`（vs SM `ROC AUC = 0.826`；条件区分疏光 vs 亲光 `ROC AUC = 0.722`），优化工作点 $p_{\rm SM}<0.257$，5-fold OOF 模板，结合 150 质量点轮廓似然比检验（每节点 `2048` 次 toy 校准）；在 $95\%$ CL 下中位排除亲光假设至 $m_a \simeq 0.361\,\mathrm{GeV}$，并在 $m_a\simeq 1\,\mathrm{MeV}$ 探测至 $\Lambda_P^{-1} \simeq 1.53\times 10^{-4}\,\mathrm{GeV}^{-1}$。
- **相关前序工作**：`arXiv:2509.17718`（*Probing Long-Lived Photophobic Axion-Like Particles via Prompt Leptons and Mono-$\gamma$ at FCC-ee and CEPC*）— $Z$ 极点 $Z\to\gamma a$ 结合瞬发/位移轻子衰变与单光子信号。
- **去重硬规则**：
  - 不得将“加入 Pythia8/Delphes”“改用 XGBoost/BDT”“增加前向探测器 cut”“做寿命加权”“补全 $e^+e^-\gamma/\tau^+\tau^-/WW$ 本底”或“在 FCC-ee/CEPC 重复 $Z\to\gamma a$ 瞬发/位移轻子+单光子”作为新 IDEA。
  - 不得将“发现灵敏度”混淆为“耦合结构鉴别能力”，也不得把疏光/亲光耦合比误标为 CP 检验。

### 2. 隐藏 $\mathrm{SU}(2)_D$ 实标量五重态工作（最新稿：`2026-11-16 / 2026-11-25`）

- **主入口**：`E:\SU2quintet\paper2_GW_mono\EN (1).tex`（及 `E:\SU(2)D_quintet修改.pdf`；早期纯唯象稿见 `E:\SU2quintet\paper1_phenomenology`）。
- **题目**：*Hidden $\mathrm{SU}(2)_D$ Broken by a Real Quintet: Vector Dark Matter, Magnetic Monopoles, and Gravitational Waves*。
- **核心设定与已完成内容**：
  - 隐藏规范群 $\mathrm{SU}(2)_D$ 由单个实标量五重态 $\Phi$ 破缺，通过 Higgs portal 与标准模型耦合；**不是标准模型 $\mathrm{SU}(2)_L$ 电弱五重态最小暗物质**，不得套用电弱超荷、电弱带电径迹或电弱寿命约定。
  - 三次标量相互作用 $\lambda_3 I_3(\Phi)$ 选择单轴真空 $\mathrm{SO}(3)_D\to\mathrm{O}(2)_D$（真空流形 $\mathbb{RP}^2$），保留无质量暗光子 $X_3$，给出有质量矢量暗物质 $X^\pm$ 与双暗荷标量 $\Delta_{\pm 2}$。
  - 已研究真空结构、粒子谱、至 Planck 标度的 RG 演化/真空稳定性/微扰论、共同温度微扰冻结出、Sommerfeld 增强、暗区热退耦与 $\Delta N_{\mathrm{eff}}$、直接/间接探测及 Higgs 测量约束。
  - 现稿亦已包含两场有限温一阶相变与随机引力波背景（基准点峰高过 Ultimate DECIGO、低于 BBO），以及 $\mathbb{RP}^2$ 球对称磁单极子（$\pi_2(\mathbb{RP}^2)=\mathbb{Z}$）与直 Alice 弦（$\pi_1(\mathbb{RP}^2)=\mathbb{Z}_2$）解。
- **去重硬规则**：
  - 不得将“重算微扰丰度 + 直接探测 + RG 约束”“再讨论暗光子 $\Delta N_{\mathrm{eff}}$”或“对该同款五重态重做常规相变/引力波/单极子扫描”立为新 IDEA。
  - 不得假定 `micrOMEGAs` 可自动处理非共同温度 Boltzmann 网络、Sommerfeld 增强、束缚态形成或有限温泡壁动力学。

## 三、辅助探索记录（仅作去重与背景参考，不作为主力基线）

- `E:\SU2quintet_AMS`：已验证平滑晕中的 $\mathrm{SU}(2)_D$ 五重态矢量暗物质 $X^\pm$ 湮灭不能用同一组分同时主导解释 AMS-02 正电子与反质子超额；不再重复提议该方向。
- `E:\sachs-wolfe`：基于 `classy` 探索暗光子 $\Delta N_{\mathrm{eff}}$ 对早期 ISW 与 CMB 第一声学峰的影响。
- `E:\2611.28630`：对 `arXiv:2611.28630v1`（PNGB 模型强一阶相变）的独立复现练习。
- `E:\alp-radion`：面向教学的公开 ALP 双光子限制映射 radion 的 MCMC 练习，非科研主力工作。

## 四、历史只读候选去重引用

- `E:\IDEA追踪\IDEA候选池.md`（2026-10-09，保持原样不修改）已记录：
  - `arXiv:2610.11088v1` 衍生候选（去重键：`LLP-spin0-CPmixed-vs-unresolved-CPeven-CPodd-mass-vertex-lifetime`）。
  - `arXiv:2610.11335v1`（Belle/Belle II 暗部门综述，仅作背景阅读）。
