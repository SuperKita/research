# 科研 IDEA 候选池

本文件记录每日 arXiv 筛选产生的研究课题候选。状态取值：`待查新` / `待最小验证` / `进行中` / `已降级` / `已放弃`。候选均为待验证研究问题，不代表已证明原创或已验证可发表。

## 历史去重参考（只读引用，不计入本库新增）

- `REF-LEGACY-001`（原见只读目录 `E:\IDEA追踪\IDEA候选池.md`）：
  - 去重键：`LLP-spin0-CPmixed-vs-unresolved-CPeven-CPodd-mass-vertex-lifetime`
  - 来源：[Probing CP violation in dark scalar decays at the SHiP experiment](https://arxiv.org/abs/2610.11088)（`2610.11088v1`，2026-10-08）
  - 核心问题：单一 CP 混合长寿命暗标量与两个未分辨 CP 偶/奇本征态在二/三介子计数及质量-boost-衰变顶点联合分布上的可区分区与盲区。
- `REF-LEGACY-BG-001`：[Tau and dark sector searches at Belle and Belle II](https://arxiv.org/abs/2610.11335)（`2610.11335v1`，背景阅读）。

## 候选列表

### `IDEA-001`：HL-LHC 三玻色子末态中 HEFT 四次耦合 $(a_4,a_5)$ 的符号退化破解与非共振 EFT / 显式共振态鉴别

- **状态**：`待最小验证` | **首次记录**：`2026-12-07` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`heft-a4-a5-triboson-wwz-sign-interference-uv-resonance-ml`
- **来源论文**：[Resonance-HEFT complementarity with triboson final states](https://arxiv.org/abs/2612.07879)（`arXiv:2612.07879v1`，Anisha, Christoph Englert, Karim Kandeel, Alexander Oh；公告日 `2026-12-07`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在 HL-LHC 三玻色子（$WWZ$ 及互补的 $WZZ/WWW$）末态中，结合玻色子衰变面角关联与事件级 ML/轮廓似然比，能否在纳入完整 SM 本底与探测器效应后打破 HEFT 四次耦合 $(a_4,a_5)$ 的符号退化，并在幺正化能区直接区分非共振截断 HEFT 与显式托管标量（$IJ=00$）/矢量（$IJ=11$）共振态？
  - *原文事实*：`2612.07879v1` 模拟 $\sqrt{s}=13\,\mathrm{TeV}$、$479\,\mathrm{fb}^{-1}$ 无本底 $pp\to WWZ\to 4\ell+\text{MET}$，仅用 1D $\sum p_T^\ell$ 给出近对称 95% CL 约束 $-0.117<a_4<0.119$、$-0.078<a_5<0.079$，并用逆振幅法（IAM）建立 $(a_4,a_5)$ 与标量（$7a_4+11a_5>0$）、矢量（$a_4-2a_5>0$）及非物理张量（$2a_4+a_5<0$）共振象限映射（99.7% CL 边沿幺正性破坏在 $\sqrt{s}\approx 0.5$–$1\,\mathrm{TeV}$）。
  - *自主物理推断*：1D $\sum p_T^\ell$ 对 $(a_4,a_5)$ 符号近盲区，无法指认 UV 共振自旋/同位旋；高能尾中截断 HEFT 与满足相同低能 $(a_4,a_5)$ 的显式 $S/ \rho$ 共振态在双玻色子质量与轻子角分布上存在可分结构。
  - *待验证假设*：(a) 轻子/半轻子 $WWZ$ 衰变角关联能否在 HL-LHC 统计下恢复可观测 $(a_4,a_5)$ 符号不对称性；(b) 纳入 $ZZ, t\bar t Z, WZ+\text{jets}$ 本底与 `Delphes` 后，事件级多分类 `XGBoost` 区分非共振 HEFT 与 $IJ=00/11$ 共振态的检验统计量是否显著优于 1D $\sum p_T^\ell / M_T$ 基线。
- **有限查新与差异**：arXiv/INSPIRE 检索未发现针对 HEFT $(a_4,a_5)$ 在三玻色子末态下与 IAM 匹配显式共振态做多变量角关联/ML 鉴别的工作（`arXiv:2303.18215` 为部分子级 dim-6 SMEFT，`arXiv:2505.20483` 为 CMS SM $WWZ$ 截面测量，`arXiv:2509.01452` 为 $e^+e^-$ SMEFT 自旋关联）；与用户 ALP 及隐藏 $\mathrm{SU}(2)_D$ 五重态基线完全正交（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`FeynRules`（HEFT $\mathcal{L}_2+\mathcal{L}_4$ 与匹配 $S/\rho$ UFO）+ `MadGraph+Pythia8+Delphes`（$\mathrm{SM/INT/SQ}$ 拆解与主本底）+ `XGBoost`/5-fold OOF 轮廓似然（对比 1D 基线）；`micrOMEGAs` 不适用。工具不能自动解决：低能匹配与幺正化裁剪、高能尾微分 NLO QCD/EW 修正、PU=200 fake 轻子与半轻子喷注本底精细建模。
- **否证条件与最小验证**：若部分子线性干涉检验对符号区分在 $3\,\mathrm{ab}^{-1}$ 下均 $<1\sigma$（则放弃“符号复活”子线），且含本底后多分类 ML 对 HEFT vs 显式共振的中位区分度提升 $<20\%$ 或 $<2\sigma$，则停止。详见 [daily/2026-12-07.md](daily/2026-12-07.md)。

### `IDEA-002`：低 $\tan\beta$ 质量简并区利用重 Higgs 对产生微分运动学区分 $U(1)$ 与 $\mathbb{Z}_2$ 对称性 2HDM

- **状态**：`待最小验证` | **首次记录**：`2026-12-07` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`2hdm-u1-vs-z2-lambda5-trilinear-heavy-higgs-pair-degeneracy-ml`
- **来源论文**：[Distinguishing $U(1)$ from $Z_2$ symmetry in the two-Higgs-doublet model](https://arxiv.org/abs/2612.07755)（`arXiv:2612.07755v1`，Thomas Admiral, Benjamin Lemieux, Heather E. Logan, Zach Saunders, Drona Vatsyayan；公告日 `2026-12-07`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在低 $\tan\beta$ 质量简并的 2HDM“U2HDM+$\lambda_5$”参数区，能否利用树级重 Higgs 对产生过程的微分运动学与多通道 ML 轮廓似然比，同时打破 $(\lambda_5, c_{\beta-\alpha})$ 退化并定量检验 $H_0:\text{U2HDM}\,(\lambda_5=0)$ 与 $H_1:\text{Z2HDM}\,(\lambda_5\neq 0)$？
  - *原文事实*：`2612.07755v1` 提出孤立硬破缺 $U(1)\to\mathbb{Z}_2$ 耦合 $\lambda_5$ 的替代物理基，指出低 $\tan\beta$ 下尽管质量谱与 U2HDM 兼容，仍有 $-6\lesssim\lambda_5\lesssim 0.5$ 被允许，且含至少两个重 Higgs 的三线性耦合（$h^0\Phi\Phi, H^0\Phi\Phi$）对 $\lambda_5$ 敏感最强并与 $c_{\beta-\alpha}$ 呈线性无关依赖；原文未进行任何对撞机模拟或统计灵敏度计算。
  - *自主物理推断*：树级 VBF 重 Higgs 对产生（如 $\mu^+\mu^-\to\nu\bar\nu\Phi\Phi$、高能 $e^+e^-$ 关联产生或 HL-LHC Type-I $pp\to jj\Phi\Phi$）中，$s$ 道 $h^0/H^0$ 交换与规范/接触项的相干干涉会在阈值和高 $m_{\Phi\Phi}$ 处改变微分分布，有望结合多通道比值与 $c_{\beta-\alpha}$ 轮廓拟合约化 $|\lambda_5|$。
  - *待验证假设*：(a) 满足 BFB/幺正性/EWPO 与重 Higgs 直接限制（含 `arXiv:2612.07685`）的允许区，HL-LHC 产率是否足够，还是必须转向多 TeV 轻子/缪子对撞机；(b) 一圈三线性修正（参考 `arXiv:2604.13922`）是否与 $\lambda_5$ 信号严重简并。
- **有限查新与差异**：arXiv/INSPIRE 检索确认 `arXiv:2212.11242` 聚焦双 SM Higgs $hh$、`arXiv:2505.02947`/`2609.04039` 聚焦 FCC-ee 一圈 $Zhh/Zh$、`arXiv:2512.14587` 算 LHC $H^+H^-$ NLO QCD 截面、`arXiv:2602.12454` 研究 6 TeV 缪子对撞机对齐极限重 Higgs 对发现范围，均未在低 $\tan\beta$ 简并区对 $(\lambda_5, c_{\beta-\alpha})$ 做对称性假设检验；与用户已有工作正交（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`FeynRules`（替代物理基 UFO）+ `MadGraph+Pythia8+Delphes` + `XGBoost`/2D 轮廓似然（对比 1D $m_{\Phi\Phi}$ 基线）；`micrOMEGAs` 不适用。工具不能自动解决：理论与实验边界预筛（`2HDMC`/`HiggsTools`）、一/两圈三线性辐射修正与 NLO QCD 误差、LHC 圈图 $gg\to \Phi\Phi$ 与缪子对撞机 BIB 精细建模。
- **否证条件与最小验证**：若第 1 周扫描显示各可行对撞机下 $\lambda_5=-3$ 与 $0$ 的轮廓检验均 $<2\sigma$，或一圈理论修正导致不可解耦的 $\Delta\lambda_5$ 简并，则降级或放弃。详见 [daily/2026-12-07.md](daily/2026-12-07.md)。

