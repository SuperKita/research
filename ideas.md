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

### `IDEA-003`：压缩倒置 Type-I C2HDM 中与 $h_{125}$ 重叠的近简并中性标量在 $\tau^+\tau^-$ CP 观测量上的退化畸变、HL-LHC 多通道诊断与 FCC-ee 反冲分辨

- **状态**：`待最小验证` | **首次记录**：`2026-12-08` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`inverted-c2hdm-near-degenerate-h125-tautau-cp-depolarization-lhc-fccee`
- **来源论文**：[Large CP violation and ultraviolet consistency in the inverted Type-I complex two-Higgs-doublet model](https://arxiv.org/abs/2612.08328)（`arXiv:2612.08328v1`，Dongjoo Kim, Seongbin Park, Jeonghyeon Song；公告日 `2026-12-08`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在倒置 Type-I C2HDM 大规范 CP 破缺压缩区（$\xi_V>0.1$，$M_{H_n}\simeq 120$–$130\,\mathrm{GeV}$，$|\alpha_\tau^{H_n}|\gtrsim 40^\circ$），(i) 在 HL-LHC 能否通过 $\tau^+\tau^-$ 衰变面角分布的调制深度阻尼（去极化因子 $D<1$）、ggF 与 VBF 通道间 $(\alpha_{\mathrm{eff}}, D)$ 张力及 $m_{\tau\tau}$ 分窗相移区分单态 CP 混合 $h_{125}$ 与多标量叠加态；(ii) 在 FCC-ee $\sqrt{s}=240\,\mathrm{GeV}$ 能否借助 $c^2(H_nVV)>0.015$ 下界通过 $Z H_n(\to\tau^+\tau^-)$ 反冲质量直接分辨 $H_n$ 并无偏测定 $\alpha_\tau^{H_n}$？
  - *原文事实*：`2612.08328v1` 扫描倒置 Type-I C2HDM（$H_2=h_{125}$ 或 $H_3=h_{125}$），要求 $\xi_V>0.1$ 将整个 BSM 标量谱压至 $\lesssim 185\,\mathrm{GeV}$ 并强制 $0.015<c^2(H_n VV)\le 0.19$；$|\alpha_\tau^{H_n}|\gtrsim 40^\circ$ 的点聚集在 $120$–$130\,\mathrm{GeV}$ 且总宽 $\lesssim 80\,\mathrm{MeV}$，14 TeV LHC $\sigma(gg\to H_n)\times\mathrm{BR}(\tau\tau)\simeq 0.1$–$1\,\mathrm{pb}$（$\mathrm{VBF}\in[0.0829,0.913]\,\mathrm{pb}$）。原文在 Sec. VII.2 留待后续研究 LHC 非相干重叠对表观 CP 角的偏移，未讨论去极化阻尼、ggF vs VBF 张力或 FCC-ee 反冲分辨。
  - *自主物理推断*：窄宽多态非相干叠加满足 $\sum_i w_i \cos(\varphi^*_{\mathrm{CP}}-2\alpha_i)=A_{\mathrm{eff}}\cos(\varphi^*_{\mathrm{CP}}-2\alpha_{\mathrm{eff}})$，必伴随调制深度阻尼 $D\equiv A_{\mathrm{eff}}/\sum w_i < 1$，且 ggF 与 VBF 的相对混合权重不同；FCC-ee $240\,\mathrm{GeV}$（$10.8\,\mathrm{ab}^{-1}$）下由 $c^2(H_nVV)\in[0.015,0.19]$ 估算可产生 $\sim 2.1\times 10^3$–$2.7\times 10^4$ 个 $ZH_n(\to\tau\tau)$ 事例（参考 `2602.06635` 粗估 $c^2\sim 0.10$ 处 $\Delta\alpha_\tau^{H_n}\sim 8^\circ$）。
  - *待验证假设*：(a) 纳入 HL-LHC $Z\to\tau\tau$/假 $\tau$ 本底后，去极化与 ggF-vs-VBF 差异能否达 $>2$–$3\sigma$；(b) 现有 Run-2 $\alpha_\tau^{h_{125}}$（`2212.05833`, `2110.04836`）对扫描样本的先行限制；(c) FCC-ee $|M_{H_n}-125|\sim 1$–$5\,\mathrm{GeV}$ 扣除 $h_{125}$ 尾与 $ZZ$ 本底后的真实测量精度。
- **有限查新与差异**：arXiv/INSPIRE 检索比对 `2512.17002`（正序）、`2601.15227`（ML eEDM）、`2602.06635`（FCC-ee 单态 $h_{125}\to\tau\tau$）、`2611.05685`（95 GeV C2HDMS）、`2507.05942`（VBF/$VH$ 衰变至 $Zh_{125}$）与 `1705.05757`（MSSM 相干传播子干涉），确认去极化深度+分产生道诊断+FCC-ee 反冲解混均未被研究（*注：未查到重复不等于证明原创；且原作者已预告 HL-LHC 非相干重叠研究，需警惕抢发风险*）。与用户 ALP FCC-ee 及隐藏 $\mathrm{SU}(2)_D$ 五重态工作完全正交。
- **工具映射与边界**：`FeynRules`（倒置 Type-I C2HDM UFO）+ `MadGraph+MadSpin/TauSpinner+Pythia8+Delphes`（HL-LHC 与 FCC-ee `IDEA` 卡）+ 极化角 ML/2D $(m_{\tau\tau}/m_{\mathrm{recoil}},\varphi^*_{\mathrm{CP}})$ 轮廓似然（对比 1D 余弦基线）；`micrOMEGAs` 不适用。工具不能自动解决：默认 `Pythia8` 不保留 CP 混合 $\tau$ 横向自旋关联（须用 `MadSpin`/`TauSpinner`）、eEDM/RGE/`HiggsTools` 预筛、极近简并区混合传播子干涉（`1610.06193`）及 `Delphes` $\pi^0$ 角分辨近似。
- **否证条件与最小验证**：若 HL-LHC 纳入 $Z\to\tau\tau$ 后 $(\alpha_{\mathrm{eff}},D)$ 区分 $<2\sigma$，则放弃 HL-LHC 诊断子线；若 FCC-ee `IDEA` 卡在 $c^2=0.10, |\Delta M|=3\,\mathrm{GeV}, |\alpha_\tau^{H_n}|=45^\circ$ 基准点上 $\Delta\alpha_\tau^{H_n}>25^\circ$，则整体停止。详见 [daily/2026-12-08.md](daily/2026-12-08.md)。

### `IDEA-004`：前向质子双标记超外围光-光散射（$pp \to p\,\gamma\gamma\,p$）中利用线偏振光子方位角关联打破四光子反常耦合 $(\zeta_1,\zeta_2)$ 的椭圆退化

- **状态**：`待最小验证` | **首次记录**：`2026-12-08` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`upc-double-tagged-proton-polarized-lbl-aqgc-zeta1-zeta2-degeneracy`
- **来源论文**：[Bounds on anomalous neutral quartic gauge couplings via light-by-light scattering in ultraperipheral p-p, p-Pb, and Pb-Pb collisions at the LHC and FCC-hh](https://arxiv.org/abs/2612.09099)（`arXiv:2612.09099v1`，M. Tekin, A. Senol, H. Denizli, M. Köksal, D. d'Enterria；公告日 `2026-12-08`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在 HL-LHC 与 FCC-hh 的双标记前向质子 $pp\to p\,\gamma\gamma\,p$ 中，利用弹性反冲质子固定的光子线偏振轴与双质子方位角差 $\Delta\phi_{pp}$ 及 $(p_{T,p_1}, p_{T,p_2}, \Delta\phi_{pp}, \cos\theta^*, m_{\gamma\gamma})$ 事件级推断，能否打破非偏振光-光散射在 dim-8 $(\zeta_1,\zeta_2)$ 平面的严格椭圆退化，区分纯标量、纯赝标量、Born-Infeld 与费米子/标量 QED 圈 UV 完成并检验 CP 奇算符 $(F^2)(F\tilde F)$？
  - *原文事实*：`2612.09099v1` 用非偏振 `gamma-UPC + MG5_aMC + Delphes` 给出最灵敏 p-p 95% CL 限（HL-LHC $6\,\mathrm{ab}^{-1}$：$|\zeta_1|<1.43\times 10^{-3}, |\zeta_2|<2.99\times 10^{-3}\,\mathrm{TeV}^{-4}$；FCC-hh $30\,\mathrm{ab}^{-1}$：$2.71\times 10^{-6}/5.64\times 10^{-6}\,\mathrm{TeV}^{-4}$），其非偏振截面 Eq. (3) 中 $(48\zeta_1^2+40\zeta_1\zeta_2+11\zeta_2^2)$ 与运动学完全因子化，使形状无区分力、轮廓恒为倾斜椭圆。原文未使用线偏振、$\Delta\phi_{pp}$ 或 CP 奇算符。
  - *自主物理推断*：在正定性基 $(c_S,c_P)=(\zeta_1+\frac{1}{2}\zeta_2,\frac{1}{4}\zeta_2)$ 下，非偏振截面关于 $c_S\leftrightarrow c_P$ 对称；而树级极化振幅验算显示线偏振态产生强 $\cos(2\Delta\phi_{pp})$ 调制（$|\cos\theta^*|<0.8$ 窗口：$c_S=1,c_P=0$ 得 $A_2=+0.827$，Born-Infeld $c_S=c_P$ 得 $0.000$，Dirac QED $4:7$ 得 $-0.589$，$c_S=0,c_P=1$ 得 $-0.827$），辅以 $\cos(2\phi_{p_1}+2\phi_{p_2}-4\phi_\gamma)$（$\propto (c_S+c_P)^2$）及 $\sin(2\Delta\phi_{pp})$ 可彻底打破椭圆退化。
  - *待验证假设*：(a) HL-LHC 低 $\beta^*$ 光学下 CMS-TOTEM PPS / ATLAS AFP 对质子 $(p_x,p_y)$ 的真实分辨率（束流发散、色散混叠与堆叠偶然符合稀释）后是否仍保留足够 $|A_2^{\mathrm{obs}}|$；(b) $N_S\sim 20$–$100$ 发现区统计下多变量事件权重相比全局矩的真实区分度。
- **有限查新与差异**：arXiv/INSPIRE 检索比对 `2608.05034v2`（仅研究 $2\to 1$ 共振自旋-0 态 $\gamma\gamma\to a$）、`2410.13781v2`（重离子 Pb-Pb SM LbL $\cos 2\phi$）、`1701.07375v3`（低能纯理论极化振幅）、`2211.05795`（正定性界）与 `2311.02725v2`（CMS+TOTEM 13 TeV 搜索），未发现针对双标记质子 dim-8 LbL $(\zeta_1,\zeta_2)$ 退化破解的同类工作（注：未查到重复不等于证明原创）；与用户已有工作完全正交。
- **工具映射与边界**：`FeynRules`（$(\zeta_1,\zeta_2,\zeta_{\mathrm{CP}})$ UFO）+ `MadGraph`（振幅与非偏振对账）+ `Delphes`（中心光子接收度）+ Python 弹性双质子光子密度矩阵/软存活偏振产生器 + `XGBoost`/无分箱似然（对比不加权 $\langle\cos 2\Delta\phi_{pp}\rangle$ 基线）；`micrOMEGAs` 不适用。工具不能自动解决：`gamma-UPC+MG5` 各向同性 $k_T$-smearing 会抹除线偏振、标准 `Delphes` 无 Roman Pot 磁光学传输矩阵、$S^2(b_\perp)$ 与堆叠偶然符合稀释须独立建模、高能区 EFT 幺正性截断须手工校验。
- **否证条件与最小验证**：若公开 HL-LHC PPS/AFP 光学分辨率导致 $|A_2^{\mathrm{obs}}|<0.15$ 使 $N_S=50$ 下仍 $<2\sigma$，则 HL-LHC 路线被否证；若多变量 ML 相对不加权矩提升 $<15\%$，则放弃 ML 复杂化直接采用无分箱解析似然或降级。详见 [daily/2026-12-08.md](daily/2026-12-08.md)。

### `IDEA-005`：单态复标量+矢量类顶夸克（$S+T$）紫外模型中 $345\,\mathrm{GeV}$ 近阈值赝标量的 $T$-圈主导检验：$\gamma\gamma/Z\gamma$ 与 $t\bar t$ 干涉量子层析联合约束

- **状态**：`待最小验证` | **首次记录**：`2026-12-25` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`singlet-vlq-345gev-pseudoscalar-tloop-diphoton-ttbar-threshold-tomography`
- **来源论文**：[A pseudoscalar coupling to the top quark near the $t\bar t$ threshold in a model with a complex singlet and a vector-like quark](https://arxiv.org/abs/2612.38623)（`arXiv:2612.38623v1`，Yoshiki Matsuoka；投稿日 `2026-12-23`，公告日 `2026-12-24`；全文状态：`HTML 全文已精读（正文 Sec. 1–6 全文已读，附录 B 末尾截断）`）
- **核心物理问题**：
  - *问题*：在可重整化 $S+T$（复单态 + 单态 VLQ $T$）模型给出的 $345\,\mathrm{GeV}$ 近阈值赝标量 $\phi_a$ 中，考虑重夸克 $T$-圈主导胶子融合与复相位 $\arg(y_T)/R_{as}$ 诱导的 $(c_g,\tilde c_g)$ 后，HL-LHC 下该模型会先被 $\gamma\gamma/Z\gamma$ 窄共振排除/发现，还是能在近阈值 $t\bar t$ 干涉线型与量子层析极化不对称 $B_i-\bar B_i$ 上区分纯 QCD toponium $\eta_t$、$T$-圈主导窄单态 $\phi_a$ 与 $y_t$-主导赝标量 $A$？
  - *原文事实*：`2612.38623v1` 展示仅 $T$ 与 $S$ 耦合时，经 $t$–$T$ 混合诱导的 $|y^P_{\phi_a tt}|$ 可达 $2.54\times 10^{-3}$（独立 $y_t$）至 $3.70\times 10^{-3}$（固定 $m_t=172.1\,\mathrm{GeV}$），通过 $S,T,U$、$B_s^0\to\mu^+\mu^-$、$\alpha_{\rm eff}$、$\kappa_t^S$、CMS $M_T\ge 1.48\,\mathrm{TeV}$、$m_t$、$d_{e,n,p}$ 与标量势极小约束；原文未计算 $T$-圈 $gg\to\phi_a$、$\phi_a$ 衰变宽度/$\gamma\gamma$ 限制及 $t\bar t$ 阈值线型。
  - *自主物理推断*：解析核算显示 Table 4 基准（$M_T=1.585\,\mathrm{TeV}, y_T=1.0, |y^P_{\phi_a tt}|=3.704\times 10^{-3}$）下 $T$-圈振幅约为顶夸克混合圈的 $8.46$ 倍（等效 $|y^P_{tt,\mathrm{eff}}|\simeq 0.0313$），$\beta_t=0.0681$ 使 $\Gamma(\phi_a\to t\bar t)\simeq 0.038\,\mathrm{MeV}$ 低于 $\Gamma(\phi_a\to gg)\simeq 0.102\,\mathrm{MeV}$，粗估直共振 $\sigma(gg\to\phi_a\to t\bar t)\sim 2.4\text{--}16\,\mathrm{fb}$（远低于 $\sim 7\text{--}9\,\mathrm{pb}$ 阈值超额）而 $\sigma(\gamma\gamma)\sim 0.002\text{--}0.5\,\mathrm{fb}$（逼近 Run-2/HL-LHC 边界）；同时复 $y_T$ 残余相位 $\delta_T\sim 0.06\text{--}0.24\,\mathrm{rad}$ 与 $R_{as}$ 混合自然生成 `2612.29523` 中的胶子 CP 相位 $\xi_g$。
  - *待验证假设*：(a) 纳入真实 $R_{ah}$ 稀释、NLO $K$ 因子与 $N_T=1,2$ 后，Run-2/HL-LHC $\gamma\gamma/Z\gamma$ 与 $t\bar t$ 量子层析的相对覆盖关系；(b) $m_t^{\mathrm{pole}}$ 定义不确定度对 $\phi_a\to t\bar t$ 开闭及干涉线型的影响。
- **有限查新与差异**：INSPIRE/arXiv 比对 `2612.29523`（$m_S>2m_t$ 重标量 EFT 层析）、`2612.35682`（$m_S<2m_t$ 单圈虚修正层析）、`2611.27704`（仅读摘要：2HDM 类赝标量与 $\eta_t$ 干涉）、`2512.08807`（2HD+a）与 Matsuoka 前作 `2410.04672`/`2510.16828`/`2608.19651`，未见对 $S+T$ 紫外模型做 $T$-圈 $\gamma\gamma/Z\gamma$ vs 近阈值 $t\bar t$ 层析联合约束的同类工作（注：未查到重复不等于证明原创）；与用户已有工作完全正交。
- **工具映射与边界**：`FeynRules`（$S+T$ 与 dim-5 有效 UFO）+ `MadGraph+Pythia8+Delphes`（$\gamma\gamma, Z\gamma$ 与含自旋关联 $t\bar t$）+ `XGBoost`/轮廓似然（对比 1D $m_{\gamma\gamma}/m_{t\bar t}$ 基线）；`micrOMEGAs` 不适用。工具不能自动解决：近阈值 QCD toponium $\eta_t$ 非微扰波函数/库仑重求和（须外部 NRQCD 模板）、8 项低能/电弱预筛与 $m_t^{\mathrm{pole}}$ 阈值离壳细节。
- **否证条件与最小验证**：若单一代 $N_T=1$ 在 Eq. (25) 及 Run-2 $\gamma\gamma$ 上限内，HL-LHC $\gamma\gamma$ 均 $<2\sigma$ 且 $t\bar t$ 干涉与 $B_i-\bar B_i$ 均 $<1\sigma$，则转化为简短 no-go 或扩展至 $N_T\ge 2$/放弃；若 ML 层析较 1D $m_{\gamma\gamma}$ 增益 $<10\%$ 则放弃 ML。详见 [daily/2026-12-25.md](daily/2026-12-25.md)。

### `IDEA-006`：HL-LHC $M_W$ 精密测量中轻 BSM 与 $\Delta M_W$ 退化的多观测量破解：高反冲 $u_T$（$W+j$）、$p_T^\gamma / m_T(\ell\gamma,\mathrm{mET})$ 与 $e/\mu$ 味比联合轮廓似然

- **状态**：`待最小验证` | **首次记录**：`2026-12-25` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`hl-lhc-mw-bsm-degeneracy-recoil-ut-ptgamma-mt-flavor-ratio-ml`
- **来源论文**：[Enlightening BSM in $W$ boson mass measurements](https://arxiv.org/abs/2612.37817)（`arXiv:2612.37817v1`，Kaustubh Agashe, Roberto Franceschini, Shufang Su, Xing Wang；投稿日 `2026-12-22`，公告日 `2026-12-24`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：针对 `2612.37817v1` 中仍受 $\Delta M_W$ 退化困扰或遗漏关键运动学维度的轻 BSM（压缩辐射衰变弱规范微子 $\tilde\chi_2^0\to\tilde\chi_1^0\gamma$、亲中微子标量 $W\to\mu\nu\phi$ 与暗矢量/重子数 $pp\to WZ'_B$），在引入相关 PDF/QCD/$p_T^W$ 系统误差协方差后，联合高反冲 $u_T>30\,\mathrm{GeV}$（$W+j$）、$p_T^\gamma/m_T(\ell\gamma,\mathrm{mET})$、$e/\mu$ 味比与轻量化 ML 似然比能否显著超越原文 1D $p_T^\ell$ 与 2D $p_T^\ell\times\Delta R(\gamma,\ell)$ 基线？
  - *原文事实*：`2612.37817v1` 用 `MG5_aMC@NLO + Pythia8 + Delphes`（HL-LHC $3\,\mathrm{ab}^{-1}$，非相关常数 $\epsilon_{1D}=0.5\%,\epsilon_{2D}=1.0\%$，固定 `u_T ≤ 30 GeV`）给出 2-dof 68% CL 轮廓：$m_{\nu_4}=10\,\mathrm{GeV}$ 联合 $|U_{4\mu}|^2\le 0.030$；压缩 pMSSM（`SPheno v4.0.7`，`SModelS 3.1.1` 未排除）2D $W\gamma$ 将 $\mu$ 从 $\le 9.3$ 收紧至 $\le 0.20$；亲中微子标量 $\lambda_{\mu\mu}\le 2.29$ 与 $Z'_B$ $g_{Z'_B}\le 0.065$ 仍由包容性 1D 拟合主导。原文未使用 $p_T^\gamma$、$m_T(\ell,\mathrm{mET})$、$m_T(\ell\gamma,\mathrm{mET})$、高 $u_T$ 或 $e/\mu$ 味比，亦未建模相关 nuisance 误差。
  - *自主物理推断*：级联光子集中在 $p_T^\gamma\gtrsim 30\text{--}40\,\mathrm{GeV}$；$pp\to WZ'_B$ 在高 $u_T$ 处 $S/B$ 升高且 $m_T$ 对反冲一阶不敏感而 $p_T^\ell$ 展宽可拆解 $(\Delta M_W, g_{Z'_B})$；$e/\mu$ 味比可抵消味特定 $W\to\mu\nu\phi$ 的共同理论误差；同时须警惕最小 HNL 下 $m_{\nu_4}=10\,\mathrm{GeV}, |U_{4\mu}|^2\sim 0.03$ 早已受 LEP/LHC 排除（仅作模板）。
  - *待验证假设*：(a) 纳入随 $u_T$ 增大的真实 QCD/PDF 相关系统误差后，高 $u_T$ 是否仍净改善 $Z'_B$ 轮廓；(b) $p_T^\gamma/m_T(\ell\gamma,\mathrm{mET})$ 与 $e/\mu$ 味比对压缩 pMSSM/亲中微子标量的收紧幅度；(c) ML 相对简单 2D 解析模板的真实增益。
- **有限查新与差异**：arXiv/INSPIRE 检索未发现将高 $u_T$ 反冲、$p_T^\gamma/m_T(\ell\gamma,\mathrm{mET})$、$e/\mu$ 味比及真实相关 nuisance 矩阵结合破解 $M_W$-BSM 退化的同类文献（注：未查到重复不等于证明原创；且 `2612.37817v1` 作者刚发文并预告 $WW/WZ$，须警惕撞车）；与用户已有工作完全正交。
- **工具映射与边界**：`FeynRules`（$\phi, Z'_B, \nu_4$ UFO）+ `SPheno v4.0.7`（避开 $\le 4.0.6$ 标量圈 bug）+ `MadGraph+Pythia8+Delphes`（$W+0,1j, W\gamma$ 及电弱ino）+ `XGBoost`/相关矩阵 $\chi^2$ 轮廓拟合；`micrOMEGAs` 可选仅用于验证 pMSSM 丰度背景。工具不能自动解决：达 $10\,\mathrm{MeV}$ 绝对精度所需的 NNLO+N$^3$LL $p_T^W$ 与 EW 重求和、高堆叠 `Delphes` 粗糙的 $\mathrm{mET}$/假光子建模及介子/LEP 外部限制。
- **否证条件与最小验证**：若加入相关系统误差后高 $u_T$ 对 $Z'_B$ 联合轮廓面积改善 $<20\%$，则停止 $W+j$ 子线；若 ML 较简单 2D 解析分箱提升 $<15\%$，则舍弃 ML。详见 [daily/2026-12-25.md](daily/2026-12-25.md)。

### `IDEA-007`：多 TeV 缪子对撞机中 $h/H \to XX$ 中性长寿命粒子的 BIB 飞行时间窗口截断、有限宽度离壳效应与 1-DV / 2-DV 联合重建

- **状态**：`待最小验证` | **首次记录**：`2026-12-26` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`muc-higgs-heavy-higgs-neutral-llp-bib-timing-delay-offshell-1dv-2dv`
- **来源论文**：[Long-lived particles from Higgs decays at multi-TeV muon colliders](https://arxiv.org/abs/2612.40298)（`arXiv:2612.40298v1`，Ye Lu, Ying-nan Mao, Kechen Wang；公告日 `2026-12-25`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在 $\sqrt{s}=3, 10\,\mathrm{TeV}$ 缪子对撞机 $WW$ 融合 $h/H\to XX$ 中性 LLP 搜寻中，IMCC 名义 BIB 击中时间窗（$-3\sigma_t < t_{\rm corr} < +5\sigma_t$）会多大程度截断慢速 TeV 级 $X$（$\Delta t_{\rm flight}$）与大角度位移产物（$\Delta t_{\rm geom}$）？叠加近阈值有限宽度 $\Gamma_H$/离壳干涉后，放宽时间窗并结合 1-DV/2-DV 与 $\Delta t_{\rm DV}$ 能否重构 $\beta_X$ 并打破 $(m_H, m_X, c\tau_X)$ 退化？
  - *原文事实*：`2612.40298v1` 仅做零本底、$\mathrm{BR}_{\rm vis}=1$、$\epsilon_{\rm rec}=1$、$N_X^{\rm obs}=3$ 纯几何估计（未含 `Delphes`、BIB 时间窗或 1-DV/2-DV），给出 $h\to X(10)X(10)$ 最优 $\mathrm{BR}=4.11\times 10^{-6}$（3 TeV）/$3.00\times 10^{-7}$（10 TeV），以及 $H\to XX$ 的 Table 1 最优 $\mathcal{R}_{\min}$：$(0.8,0.175), (1.5,0.6), (2.5,1.0)\,\mathrm{TeV}$ 与 $(5,1.6), (7,2.6)\,\mathrm{TeV}$。原文在 Sec. 5 与 App. B.2 指出有限宽度、BIB 残余本底与 1-DV/2-DV 留待后续。
  - *自主物理推断*：对照 `arXiv:2512.10097v2` 名义窗（Vertex `+150 ps`、IT/OT `+300 ps`），$H$ 静止系下 `2612.40298v1` 多数重 LLP 基准（如 `(1.5,0.6)`、`(2.5,1.0)`、`(5,1.6)`、`(7,2.6)` TeV）的 $\Delta t_{\rm flight}$ 在 $L=0.3\text{--}1.0\,\mathrm{m}$ 处已达 **`0.49–2.22 ns`**（近阈值达 `2.6–10.7 ns`）；且大角度位移产物 $\Delta t_{\rm geom}$ 在 $\psi=60^\circ\text{--}90^\circ$ 叠加 `0.30–2.05 ns`（注：$h\to X(10)X(10)$ 准直于 $\psi\sim 10^\circ$，受影响主要在大 $m_X$ 与重 $H$ 区）。
  - *待验证假设*：(a) 计入实验室系 boost 后名义窗与 `1–5 ns` 放宽窗的真实存活率；(b) 基于 `2512.10097v2` BIB 占有率标度的 1-DV/2-DV 权衡；(c) 阈值离壳 $h^*/H^*$ 干涉修正与 ML/似然重构 $\beta_X$ 的净增益。
- **有限查新与差异**：arXiv/INSPIRE 确认 `2512.10097v2` 仅研究带电亚稳态 $\tilde\tau$ 径迹（未研究中性 LLP 位移顶点或 $\Delta t_{\rm geom}$），其余 `2409.17243v2`/`2609.17530v1`/`2602.02308v2`/`2310.17406v2`/`2306.12480v2` 均不重叠（注：未查到重复不等于证明原创；原作者已预告探测器/1-DV vs 2-DV/有限宽度，须紧扣时间窗截断+延迟重建核心切入点）；与用户现有工作完全正交。
- **工具映射与边界**：`FeynRules`（$h/H+X$ 宽共振 UFO）+ `MadGraph+Pythia8`（含离壳干涉与完整强子化）+ 独立 Python `MuColl_v1` 命中/飞行时间模块 + `XGBoost`/似然重构（对比 $(r_{\rm DV},\Delta t_{\rm DV})$ 简单基线）；`micrOMEGAs` 不适用。工具不能自动解决：标准 `Delphes` 无 `FLUKA+GEANT4` BIB 簇射与 `ACTS` 假顶点率，须借公开参数化作保守边界。
- **否证条件与最小验证**：若含实验室 boost 后 `2612.40298v1` Table 1 基准在名义窗内存活率损失均 $<20\%$，则否证主假设；若 ML 较简单 $(r_{\rm DV},\Delta t_{\rm DV})$ 分箱提升 $<15\%$，则舍弃 ML。详见 [daily/2026-12-26.md](daily/2026-12-26.md)。

### `IDEA-008`：双马约拉纳 Higgs 门户放热暗物质（`LZ230616`）中 `micrOMEGAs` 的非微扰失效审计：非对角耦合道 Yukawa Sommerfeld 增强与 $f_2$ 共振耗尽缺口

- **状态**：`待最小验证` | **首次记录**：`2026-12-26` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`two-majorana-higgs-portal-exothermic-dm-coupled-sommerfeld-f2-depletion`
- **来源论文**：[Exothermic inelastic scattering in two-fermion Higgs-portal dark matter](https://arxiv.org/abs/2612.40034)（`arXiv:2612.40034v1`，Parsa Ghorbani；公告日 `2026-12-25`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在以微扰 `micrOMEGAs` 解释 `LZ230616`（`248 keV`）的双马约拉纳 Higgs 门户放热暗物质模型（`2612.40034v1`）中，重质量区（$m_1\simeq 500\text{--}926\,\mathrm{GeV}, m_s\simeq 65\text{--}115\,\mathrm{GeV}, y_{12}\simeq 1.0\text{--}1.42$）的非对角 Yukawa 参数已进入非微扰 Sommerfeld 区（$D\equiv \alpha_s m_1/m_s\simeq 1.30\text{--}1.90$，跨越首个 $s$ 波共振 $D_1\simeq 1.68$）；求解双通道耦合薛定谔方程与晚期转换 Boltzmann 方程后，共振增强的 $\chi_2\chi_2\to\chi_1\chi_1$ 是否会击穿 $f_2\simeq 0.47\text{--}0.50$ 平台、挖出耗尽缺口并改写 `926 GeV` 允许上限？
  - *原文事实*：`2612.40034v1` 仅含非对角 Yukawa $-(s_\theta h+c_\theta s)y_{12}\bar\chi_1\chi_2$，用微扰 `micrOMEGAs` 得 61 个接受点（$m_1\in[66.1, 926.0]\,\mathrm{GeV}, \delta\in[246,780]\,\mathrm{keV}, f_2\in[0.466,0.50]$），`BP6–BP9` 为 $(500.4,107.8,1.045)$, $(829.0,91.35,1.354)$, $(843.3,65.51,1.362,f_2=0.4691)$, $(926.0,114.9,1.425)$；未包含任何 Sommerfeld、BSF 或热质量修正。
  - *自主物理推断*：树级马约拉纳核算在 `BP8` 得 $s$ 波 $\langle\sigma v\rangle_{\rm thr}\simeq 1.2\times 10^{-22}\,\mathrm{cm^3/s}$，对应 $T_d\sim 4.6\text{--}6\,\mathrm{MeV}$ 完美复现 `f_2=0.4691`；在 $m_s\gg 2\delta$ 下 $|+\rangle$ 通道吸引 Yukawa 势得 `BP6–BP9` $D=0.403, 1.323, 1.900, 1.302$。单通道 RK4 初估（*待补 $2\delta$ 劈裂、$|+\rangle$ 投影、严格分波匹配、$m_s(T)$ 与 BSF*）得 $v=10^{-2}$ 处 `BP7/BP8/BP9` $S_0\simeq 63.7 / 220 / 57.0$，可能将 `BP8` 退耦压至 $T_d\lesssim 2\delta$ 而严重耗尽 $f_2$。
  - *待验证假设*：(a) 严格双通道薛定谔方程下的真实 $f_2(m_1,m_s)$ 缺口深度与宽度；(b) $p$ 波 $S_1$ 对冻出 $y_{12}(m_1)$ 带的修正与 $D>1.68$ 束缚态效应；(c) FCC-ee $Zs$ 对 $m_s\in[65.5,114.9]\,\mathrm{GeV}$ 的互补覆盖。
- **有限查新与差异**：`LZ230616` 极其拥挤（INSPIRE 命中 14–20 篇以上，含 `2611.01158`/`2612.13677`/`2609.15782`/`2610.06756` 等），故**绝不重造常规模型轮子**，仅锁定 `2612.40034v1`（INSPIRE 同类仅此 1 篇）中微扰 `micrOMEGAs` 的非微扰失效审计（注：未查到重复不等于证明原创）；与用户隐藏 $\mathrm{SU}(2)_D$ 实标量五重态完全不同模型，仅正交复用 Sommerfeld 技能。
- **工具映射与边界**：`FeynRules` + `micrOMEGAs`（仅用于树级对账，**绝不**假定其自动算 Sommerfeld/BSF/非平衡转化）+ 独立 Python 双通道薛定谔与 Boltzmann 积分器（无需强行引入 ML）；辅助线可选 `MadGraph+Pythia8+Delphes` 核查 $Zs$。工具不能自动解决：双通道刚性共振数值、严格马约拉纳非相对论势与 $D>1.68$ 束缚态动力学。
- **否证条件与最小验证**：若严格双通道薛定谔方程在全部 61 个接受点上使 $f_2$ 下降均 $<15\%$ 且 $y_{12}$ 位移 $<5\%$，则立即放弃。详见 [daily/2026-12-26.md](daily/2026-12-26.md)。

### `IDEA-009`：FCC-ee Tera-$Z$ 双位移暗矢量衰变（$Z\to CD\to (f_1\bar f_1)(f_2\bar f_2)$）的联合自旋关联与 CP 相位层析：突破一维 $|\cos\theta|$ 对 dim-6 $(c_B,\tilde c_B)$ 的完全盲区

- **状态**：`待最小验证` | **首次记录**：`2026-12-30` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`fccee-teraz-z-to-cd-double-dv-spin-correlation-cp-phase-cs-vs-dim6`
- **来源论文**：[Long-lived dark vectors from $Z$ decays through a Chern–Simons portal at FCC-ee](https://arxiv.org/abs/2612.44276)（`arXiv:2612.44276v1`，Duong Van Loi, Van Que Tran；投稿日 `2026-12-28`，公告日 `2026-12-29`；全文状态：`HTML 全文已精读`）
- **核心物理问题**：
  - *问题*：在 FCC-ee Tera-$Z$ 双位移顶点信号 $Z\to CD\to(f_1\bar f_1)(f_2\bar f_2)$（及级联拓扑 B：$D\to C'\gamma$）中，联合四体角观测量 $(\cos\theta, |\cos\theta^*_C|, |\cos\theta^*_D|, \Delta\phi_{CD})$（无需末态电荷区分）与似然比/ML 分类器，能否：(i) 显著提升维度四 CS 与一般维度六 $(c_B,\tilde c_B)$ 场强门户的鉴别力，并打破 1D $|\cos\theta|$ 完全盲区的 dim-6 CP 相位 $\delta=\arg(c_B+i\tilde c_B)$ 退化；(ii) 区分 $Z\to CD$ 与 $Z\to sV$（标量+矢量），并量化拓扑 B（$D\to C'\gamma$）的极化/相位传递能力？
  - *原文事实*：`2612.44276v1` 半解析估算 Tera-$Z$（$6\times 10^{12}\,Z$）`SR2`（$r_{xy}>6\,\mathrm{cm}$、`HAD1.2`/`LL0.25`、瞬发径迹与探测层否决、$\epsilon_v=0.6$，估本底 `2.1`、取 `2`）可探 $|\kappa|/M_C\simeq 7\times 10^{-8}\text{--}1.1\times 10^{-7}\,\mathrm{GeV}^{-1}$；Sec. 7 仅对比固定 $c_B=\tilde c_B=1$ 的 dim-6 基准且仅用单顶点 4 箱 $|\cos\theta|$（50 事例得 $\mathcal{Z}=2.6\text{--}3.3$），Sec. 3.2 丢弃衰变角 $\theta^*$，Sec. 8 将一般 Wilson 系数与 $C'$ 角分布留作后续。其最小 UV（Eq. (20)）要求 50 事例强信号在 $\Delta/M_C\le 0.5$ 时 $M_C\gtrsim 9\,\mathrm{GeV}$。
  - *自主物理推断*：纯 Python 显式螺旋度核算显示 `(5.0, 7.5) GeV` 处 CS 为 `LL=0, LT=0.6834, TL=0.3083, TT=0.0083`（$\alpha=+0.967$），而 dim-6 为 `TT=0.9903`（`even`/`odd`/`mix` 均 $\alpha=-0.990$，1D $|\cos\theta|$ 完全盲区）；双衰变面方位角 $2\Delta\phi_{CD}$ 分别受 `even`（$+\cos 2\Delta\phi$）、`odd`（$-\cos 2\Delta\phi$）与 `mix(1,1)`（$-\sin 2\Delta\phi$）近 `99%` 调制。电荷盲 4D 理想无分箱似然比（`N=50`，无截断/无本底上限）给出 `(5.0, 7.5)`/`(10,13)`/`(20,22)` GeV：`CS vs dim6_mix` 从 `6.04/5.57/4.41σ` 升至 `7.43/6.87/5.49σ`；`dim6_even vs dim6_odd` 从 `0.00/0.03/0.18σ` 跃升至 **`3.89/3.70/3.29σ`**；`dim6_even vs dim6_mix` 从 `0.01/0.02/0.07σ` 跃升至 **`2.71/2.59/2.36σ`**。在 UV 允许的小劈裂 `(10.0, 10.5) GeV`（$\Delta/M_C=0.05$）处 $f_\gamma\simeq 0.319$（`68%` 为直接拓扑 A）。
  - *待验证假设*：(a) 纳入完整 `SR2` 几何、探测层否决、`IDEA` 方向/动量分辨与 `2–10` 本底后 `4D` 显著性的真实保留比；(b) 拓扑 B（$f_\gamma>0.8$）下 `C'` 衰变面与非指向光子传递 CP 相位的能力；(c) 强子喷注错配与算符混杂下 `XGBoost` 相对 4D 矩阵元似然比的净增益。
- **有限查新与差异**：arXiv/INSPIRE 检索比对 `2606.06607v2`（LHC 瞬发 $\gamma+\text{jets}+\mathrm{MET}$）、`2202.06968`（dim-6 矢量 DM EFT）与 `2509.04031`（HL-LHC $W$ 伴随单暗矢量），未发现对 Tera-$Z$ 双位移暗矢量做四体自旋关联与 dim-6 CP 相位层析的同类工作（注：未查到重复不等于证明原创；原作者在 Sec. 8 已提及一般 Wilson 系数与 $C'$ 角分布待究）；与用户 FCC-ee $240\,\mathrm{GeV}$ 逃逸 ALP（`2612.30029`）及 `2509.17718`（$Z\to\gamma a$）完全正交。
- **工具映射与边界**：`FeynRules`（CS + 一般 dim-6 $(c_B,\tilde c_B)$ + $Z\to sV$ UFO）+ `MadGraph+Pythia8+Delphes (IDEA 卡)`（聚焦 $M_C\ge 2\,\mathrm{GeV}$ 或纯轻子通道，避开低能强子夸克级近似）+ 4D 矩阵元轮廓似然比与 `XGBoost`（严格对比原文 4 箱 $|\cos\theta|$ 基线）；`micrOMEGAs` 不适用。工具不能自动解决：`Delphes IDEA` 不含极近位移双径迹击中级重建效率与真实核相互作用本底（须参数化 $\epsilon_v$ 与本底），$<2\,\mathrm{GeV}$ 排他介子通道须借助 `DarkCast` 表格。
- **否证条件与最小验证**：若纳入完整 `SR2`+`IDEA` 涂抹后 `N=50` 下 `dim6_even vs dim6_odd` 跌破 `<2σ` 且 CS vs dim-6 增益 $<10\%$，则证伪主假设；若拓扑 B 彻底抹平 $\Delta\phi$ 调制则严格限定于拓扑 A；若 ML 较解析 4D 似然比提升 $<15\%$ 则舍弃 ML。详见 [daily/2026-12-30.md](daily/2026-12-30.md)。

### `IDEA-010`：FCC-ee Tera-$Z$ 耦合五维/六维偶极 $\nu$SMEFT 双 Majorana HNL（$Z\to N_1 N_2$）的位移非指向单光子探测与 CP 相位 $\xi$ 层析

- **状态**：`待最小验证` | **首次记录**：`2026-12-31` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`fccee-teraz-nusmeft-dim5-dim6-dipole-hnl-displaced-photon-cp-phase`
- **来源论文**：[Probing Dipole Interactions of Heavy Neutral Leptons in Beam-Dump and Forward Experiments](https://arxiv.org/abs/2612.46768)（`arXiv:2612.46768v1`，ShivaSankar K. A., Arindam Das, Sanjoy Mandal；投稿日 `2026-12-29`，公告日 `2026-12-30`；全文状态：`HTML 全文已精读（130,019 / 141,082 字符；正文 Sec. I–VI 及 App. A–C 完整已读，参考文献截断于 [27]）`）
- **核心物理问题**：
  - *问题*：在无活性–无菌混合的 $\nu$SMEFT 双 Majorana HNL 耦合偶极框架（五维 $\alpha_{NB}^{21}/\Lambda$ + 六维 $d_{\mathcal{W},\mathcal{B}}/\Lambda^2$）下，FCC-ee Tera-$Z$（$6\times 10^{12}\,Z$）上的 $e^+e^-\to Z\to N_1 N_2$ 随后级联 $N_2\to N_1\gamma$（及大 $d_\gamma/\alpha_{NB}$ 区开启 $N_1\to\nu\gamma$ 双位移光子），能否跨越介子衰变 $m_{N_1}\le 4.6\,\mathrm{GeV}$ 运动学墙覆盖 $m_{N_1}\simeq 5\text{--}45\,\mathrm{GeV}$、在位移非指向单光子道触及 $\Lambda\sim 10^8\,\mathrm{GeV}$，并借助 $\alpha(\xi)$、产率与极化光子谱测定五维 CP 相位 $\xi=\arg(\alpha_{NB}^{21})$？
  - *原文事实*：`2612.46768v1` 固定 $\xi=0$ 且仅研究 SHiP/NA62/FASER2/FACET 介子产生（$m_{N_1}\le 4.6\,\mathrm{GeV}$），SHiP 三事例零本底达 $\Lambda\simeq 1.0\times 10^6$ ($\delta_N=0$)、$2.3\times 10^7$ ($\delta_N=0.1$)、$6.8\times 10^7\,\mathrm{GeV}$ ($\delta_N=1$)；原文未涉及 FCC-ee、Tera-$Z$、$Z\to N_1 N_2$ 或 CP 相位 $\xi$。
  - *自主物理推断*：纯 Python $4\times 4$ 狄拉克矩阵迹（核对 Eq. (18) 误差 $<10^{-15}$、Eq. (9) $Z$ 推广吻合 `1.0000`）显示：Tera-$Z$ 上 $Z\to N_1 N_2$ 胜过 $Z\to\nu N_i$ 约 $9$ 个量级（LEP $\Delta\Gamma_Z$ 仅限 $\Lambda\gtrsim 2.2\text{--}4.2\,\mathrm{TeV}$）；`r_xy ∈ [0.05, 2.0] m` 零本底 `N_sig=3` 理想上限在 `(10, 0.30)` 达 `1.38/1.55×10^8 GeV`、`E_γ∈[0.38,18.4] GeV`（$>2\,\mathrm{GeV}$ 保留 `91%`），在 `(20, 0.10)` 达 `1.23/1.74×10^8 GeV`（`α=-1.00/-0.65`），在 `(30, 0.05)` 达 **`8.71×10^7 / 1.86×10^8 GeV`**（**`α=-1.00` vs `-0.37`**，$2.14\times$ 标度 / $4.6\times$ 产率增益；$\Lambda=10^8\,\mathrm{GeV}$ 处 $L_2=0.17\,\mathrm{m}$、$N_{\rm prod}=3.6/12.6$）；HL-LHC 在壳 $Z$ 约少 $36\times$ 而在 $m_{N_1}>45\,\mathrm{GeV}$ 以离壳 $Z^*/\gamma^*$ 互补。
  - *待验证假设*：(a) 极化 $N_2\to N_1\gamma$ 光子谱的额外 $\xi$ 区分度；(b) 参数化 ECAL 指向角/时间分辨与 $e^+e^-\to\nu\bar\nu\gamma$/$K_L^0$/宇宙线本底压力测试后的真实 95% CL 边界；(c) 分离 $(\Lambda_5,\Lambda_6)$ 下双位移光子窗口及 ML 相对 2D `(E_γ, |cos θ_γ|)` 的增益。
- **有限查新与差异**：arXiv/INSPIRE 检索确认 `inspire_2`（`sterile-sterile + dipole + Z/LHC/FCC/CEPC`）仅命中 `2612.46768`；`2301.06050v3`、`2301.08592v2`（仅六维活性–无菌）与 `2611.05501v2`（仅六维一圈 EWPO）均不重叠（注：未查到重复不等于证明原创）；本日 `replace` `2511.10733`（CPC）刚好提供多代 RHN $\nu$SMEFT UFO。与用户逃逸 ALP（`2612.30029`）、$Z\to\gamma a$（`2509.17718`）及 `IDEA-009`（双位移暗矢量费米子对）完全正交。
- **工具映射与边界**：`FeynRules`（基于 `2511.10733` 扩展复相位 $\xi$）+ `MadGraph+Pythia8+Delphes (IDEA)`（结合位移抽样与 ECAL 指向/时间涂抹）+ `XGBoost`/2D 轮廓似然（对比 `(E_γ, cos θ)` 基线）；`micrOMEGAs` 不适用。工具不能自动解决：标准 `Delphes IDEA` 不含非指向光子 ECAL 纵向指向分辨率、$\Delta t_\gamma$ 与 $K_L^0$/宇宙线/束流气体伪非指向本底，须参数化压力测试。
- **否证条件与最小验证**：若保守指向分辨与本底下 $m_{N_1}\in[10,35]\,\mathrm{GeV}$ 95% CL 上限跌破 $\Lambda<3\times 10^7\,\mathrm{GeV}$ 则降级；若 `N_sig=30–50` 下无法以 $\ge 2\sigma$ 区分 $\xi=0$ 与 $\pi/2$ 则舍弃 CP 相位子线；若 ML 增益 $<15\%$ 则舍弃 ML。详见 [daily/2026-12-31.md](daily/2026-12-31.md)。

### `IDEA-011`：Inert C3HDM 暗区 CP 破缺在 FCC-ee `240/365 GeV` 的树级多轻子级联检验：突破单圈 $f_4$ 盲区与区分偶然简并 CP 守恒假说（$m_3\simeq m_4$）

- **状态**：`待最小验证` | **首次记录**：`2026-12-31` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`inert-c3hdm-dark-cpv-symplectic-triangle-fccee-240-365-vs-cpc-degeneracy`
- **来源论文**：[Probing Dark CPV in the Inert C3HDM with Machine Learning](https://arxiv.org/abs/2612.46922)（`arXiv:2612.46922v1`，Rafael Boto, T. P. Rebelo, Jorge C. Romão, João P. Silva；投稿日 `2026-12-29`，公告日 `2026-12-30`；全文状态：`HTML 全文已精读（128,692 字符，truncated: false）`）
- **核心物理问题**：
  - *问题*：在不附加 dark democracy/hierarchy 的一般 $\mathbb{Z}_2\times\mathbb{Z}_2$ Inert C3HDM 中，能否绕过比 HL-LHC 低逾百倍的单圈 $f_4$ 瓶颈（$|f_4^{ZZZ}|\le 2.5\times 10^{-6}$），直接利用 FCC-ee `240/365 GeV` 树级 $e^+e^-\to Z^*\to h_i h_j$ 多末态级联（`2l`, `4l`, `2l2j`, `4l2j`, `2l4j` + MET）与完整 SM 本底下的 ML 轮廓似然比确立奇数环 $f_{123}=g_{Z12}g_{Z13}g_{Z23}\neq 0$，并与最难区分的 CP 守恒（CPC）偶然简并假说（$m_{H_2}\simeq m_{A_2}\equiv m_3$）分离？
  - *原文事实*：`2612.46922v1` 以 `FeynMaster + micrOMEGAs-7.17.1 + HiggsTools-1.1.3 + CMA-ES` 扫描一般 $\mathbb{Z}_2\times\mathbb{Z}_2$ Inert C3HDM，声称无法直接探测暗标量，仅算单圈 $|f_4^{ZZZ}|\sim 2.5\times 10^{-6}$（ATLAS 2025 为 $5.7\times 10^{-4}$，HL-LHC 预期 $(3\text{--}4)\times 10^{-4}$）与 $|f_4^{ZWW}|\sim 2.4\times 10^{-5}$（未评估对撞机灵敏度）；未给出完整 $m_{h_2,h_3,h_4}$ 基准表，未算树级 $e^+e^-\to h_i h_j$。
  - *自主物理推断*：由 Eq. (109) 导出的辛正交恒等式 $G=R\Omega R^T\in\mathrm{SO}(4)$ 强制 $|g_{Z12}|=|g_{Z34}|$, $|g_{Z13}|=|g_{Z24}|$, $|g_{Z14}|=|g_{Z23}|$ 且 $g_{Z12}^2+g_{Z13}^2+g_{Z14}^2=1$，使全部 $|f_{ijk}|=|g_{Z12}g_{Z13}g_{Z14}|\le 1/(3\sqrt{3})\simeq 0.19245$。在 CPC（含 $m_3=m_4$ 偶然简并）下 `g_{Z13}=g_{Z24}=0`，严格禁止真 CPV 中 `h_2 h_3` 产生的 **`2Z* (\Delta_{31},\Delta_{21})`** 与 **`3Z* (\Delta_{32},\Delta_{21},\Delta_{21})`** 端点拓扑（并额外在 $2m_3$ 处开启 `H_2 A_2` 的 `(\Delta_{31},\Delta_{32})`）。通过 LEP2 Eq. (101) 检验的示例点 `BM2 (82,108,140,280) GeV`（`g_{Z12}=0.45, g_{Z13}=0.25, g_{Z23}=0.8573`, $|f_{123}|=0.0964$，离壳宽度积分 `BR(h_3->h_1 Z*)=0.8378`, `BR(h_3->h_2 Z*)=0.1622`）在 `240 GeV (10.8 ab^-1)` 产 `N12=141,901, N13=9,798`，在 `365 GeV (2.7 ab^-1)` 产 `N23=80,802` → `67,696` `2Z*`（`306.6` `4l` + `6,370` `2l2j`）与 `13,106` `3Z*`（`124.5` `4l2j` + `1,293` `2l4j`）。
  - *待验证假设*：(a) 在全套理论/实验约束（含 $S,T,U$、`micrOMEGAs` 丰度 + LZ 2025 与 $m_{H_{1,2}^\pm}\gtrsim m_{h_3}$）下存在 $m_{h_1}+m_{h_3}<240$、$m_{h_2}+m_{h_3}<365\,\mathrm{GeV}$、$|f_{123}|\ge 0.05$ 合规点；(b) 纳入 FCC-ee 完整 SM 本底与 `IDEA` 涂抹后，`240+365 GeV` 组合可否以 $>3\sigma$ 排斥 CPC-简并（$m_3=m_4$）。
- **有限查新与差异**：对比 `1812.00820v2`（dark democracy 下纯部分子总截面 6 vs 4 阈值计数，无模拟/本底/CPC 简并检验）、`2002.04616v1`（单圈 $f_4^{ZZZ}$）、`2310.06593v1`（CPC LHC 单圈 $H_2\to H_1\ell^+\ell^-$）与 `2611.38193v1`（dark democracy 下无本底部分子级 `2l+MET` 三乘积，将 `WW/ZZ`/探测器/扫描留作后续），均未在一般 Inert C3HDM 下用多轻子/半强子级联 + SM 本底 + ML 破解 $m_3\simeq m_4$ 偶然简并（注：未查到重复不等于证明原创）；与用户逃逸 ALP 及隐藏 $\mathrm{SU}(2)_D$ 实五重态完全正交。
- **工具映射与边界**：`FeynRules`（CPV/CPC 对照 UFO）+ `micrOMEGAs`（合规基准丰度与 LZ 2025 核验）+ `MadGraph+Pythia8+Delphes (IDEA)`（`2l, 4l, 2l2j, 4l2j, 2l4j` + 完整 SM 本底 `WW, ZZ, Zh, WWZ`）+ `XGBoost`/轮廓似然（对比简单端点 cut-and-count 基线）。工具不能自动解决：原文未公开扫描点集，需自行以 `HiggsTools`+BFB/幺正性/$S,T,U$ 预筛，并谨慎校验喷注配对误归属与 $H_1^\pm W^{\mp*}$ 竞争分支。
- **否证条件与最小验证**：若第 1 周无满足全约束且 $|f_{123}|\ge 0.03$ 的合规点则转至 `500 GeV` 或放弃；若含 SM 本底 `240+365 GeV` 无法以 $\ge 3\sigma$ 排斥 CPC-简并（$m_3\simeq m_4$）则否证主结论；若 ML 增益 $<15\%$ 则舍弃 ML。详见 [daily/2026-12-31.md](daily/2026-12-31.md)。

### `IDEA-012`：10 TeV 缪子对撞机 Type-II Seesaw `|ΔL|=2` 通道的味分辨与 `τ_h` 找回、助推 $W_L$ 喷注子结构去污（排除 `2ℓ2τ` 伪装者）及三重态质量劈裂 `Δm` 边界审计

- **状态**：`待最小验证` | **首次记录**：`2027-01-01` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`muc-10tev-type2-seesaw-lnv-flavor-tau-wl-substructure-mass-splitting`
- **来源论文**：[Lepton Number Violation in the Type-II Seesaw Model at a Muon Collider](https://arxiv.org/abs/2612.48922)（`arXiv:2612.48922v1`，K. S. Babu, Rahool Kumar Barman, Dorival Gonçalves；投稿日 `2026-12-30`，公告日 `2026-12-31`；全文状态：`HTML 全文已精读（57,876 字符，truncated: false）`）
- **核心物理问题**：
  - *问题*：在 $\sqrt{s}=10\,\mathrm{TeV}$、$10\,\mathrm{ab}^{-1}$ 缪子对撞机 $\mu^+\mu^-\to\delta^{++}\delta^{--}\to\ell^\pm\ell^{\prime\pm} W^\mp W^\mp$（强子 $W$ 衰变）中，联合 (i) 兼容 DESI 的层次 NO（$m_{\nu_1}\to 0$）/IO 与 Majorana 相位 $(\Phi_1,\Phi_2)$ 味分辨及单强子 $\tau_h$ 找回、(ii) 助推 $W_L$ 喷注质量/2-prong 子结构与 $m_{\rm had}\simeq m_{\rm recoil}$ 闭合去污（排除满足相同 $A_m=0$ 对角线的 `2ℓ2τ` 伪装者与 SM `2ℓ2W/4W`），及 (iii) 三重态质量劈裂 $\Delta m=m_{\delta^{++}}-m_{\delta^+}$ 级联边界审计，能否恢复轻中微子质量区灵敏度、在 `|ΔL|=2` 通道内区分 NO/IO 与相位，并划定 `4.8 TeV` 上限对 $\Delta m$ 的真实存活边界？
  - *原文事实*：`2612.48922v1` 固定 $\Delta m=0$、NO、$m_{\nu_1}=0.05\,\mathrm{eV}$（$\sum m_\nu\simeq 0.17\,\mathrm{eV}$）、$\Phi_1=\Phi_2=0$，对 $ee+e\mu+\mu\mu$ 求和并丢弃 $\tau$；仅施加 $N_j\ge 2, m_{\rm had}>500\,\mathrm{GeV}, |A_m|<0.2$，给出 $v_\Delta=3\times 10^{-5}\,\mathrm{GeV}$ 下 `4.8 TeV` 95% CL 边界。原文承认 `ΔL=0` 伪装者 `2ℓ2τ` 与信号共享 $A_m=0$，且 `W` 助推张角 $\Delta R_{jj}\sim 0.06$、$\Gamma_{TT}/\Gamma_{LL}\simeq 8(m_W/m_\delta)^4$，但未使用 $m_J$、$\tau_{21}$ 或 $m_{\rm had}/m_{\rm recoil}$ 闭合。
  - *自主物理推断*：Python 核算（近似 NuFit-6.0）显示层次 NO（$m_{\nu_1}=0.001\,\mathrm{eV},\ \sum m_\nu\simeq 0.060\,\mathrm{eV}$）下 $ee$ 从 `25.5%` 暴跌至 `0.7%`、`ee+eμ+μμ` 从 `63.3%` 降至 `38.1%`（$\Phi_2=\pi$ 时 `27.9%`），而 `eτ+μτ` 从 `2.0%` 升至 **`38.5%`**（$\Phi_2=\pi$ 时 **`58.9%`**）；在 `NO(0.001, Φ_2=π)` 下 `2/3/4/4.8 TeV` 的 `e/μ` 事例从 `304/168/47/3.0` 跌至 `134/74.0/20.7/1.3`，补入单 $\tau$ 理论上限达 `417/230/64.4/4.1`。借 `2408.00833v2` Eq. (11) 核算显示正劈裂仅需 **`Δm≃1.4–3.0 GeV`**（远小于 EWPT 的 `~40 GeV`）即可腰斩 $\sigma_{\rm LNV}$（`1.7–3.6 GeV` 降至 $1/4$），而负劈裂 $\Delta m<0$ 则通过 $\delta^+\delta^-/\delta^{++}\delta^-/\delta^0\chi_\Delta$ 级联增强 $\delta^{++}\delta^{--}$ 产率。
  - *待验证假设*：(a) 晶胞角分辨涂抹下 $m_J,\tau_{21},m_{\rm had}/m_{\rm recoil}$ 压制 `2ℓ2τ` 与 SM 本底的真实效率；(b) 计入 $\tau_h$ 效率与假 $\tau$ 本底后的真实净增益；(c) $W_L W_L$ vs $W_T W_T$ 极化区分度与 $\Delta m<0$ 外推幅度。
- **有限查新与差异**：arXiv/INSPIRE 确认 `2612.48922v1` 为目前唯一 10 TeV 缪子对撞机 Type-II LNV 论文；`2408.00833v2`（全文已读）已在 **LHC** 研究味比与 `Δm≠0` 并明确将 `τ` 末态留作展望；`2607.15356v1`（读前 60k 字符）为 `μ+μ+ 8j` 守恒轻子数信道（`2301.07274` 抓取失败未读全文）。与用户 ALP、隐藏 $\mathrm{SU}(2)_D$ 五重态及 `IDEA-001..011` 完全正交（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`FeynRules`（复用 `1912.08975` UFO，开启 $\lambda_{h\Delta 2}$ 与复 Yukawa）+ `MadGraph+Pythia8+Delphes`（缪子对撞机卡）+ `XGBoost`/分味轮廓似然（对比原文基线）；`micrOMEGAs` 不适用。工具不能自动解决：标准 `Delphes` 无晶胞级 `τ_21` 分辨率与 BIB 假 $\tau_h$ 污染（须做晶胞涂抹与保守效率扫描），$\Delta m<1\,\mathrm{GeV}$ 软 $\pi^\pm$ 不可用夸克级近似。
- **否证条件与最小验证**：若保守晶胞涂抹下 `m_J+τ_21+m_had/m_recoil` 未能压制 `2ℓ2τ >5×` 或 SM 本底 `>3×` 则弃去子结构线；若计入效率后 `τ_h` 增益 $<20\%$ 则弃去 `τ_h` 线；若 ML 较矩形 cut 增益 $<15\%$ 则舍弃 ML。详见 [daily/2027-01-01.md](daily/2027-01-01.md)。

### `IDEA-013`：FCC-ee 可见强子 ALP 味标记中 $a\to gg$ 假阳性对 $c_s/c_b$ 质量正比检验的污染审计与 $(c_b,c_c,c_s,c_{\tilde G})$ 四类联合解耦

- **状态**：`待最小验证` | **首次记录**：`2027-01-01` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`fccee-visible-alp-gg-mistag-ss-flavor-bias-cg-cs-joint-fit`
- **来源论文**：[Flavour Signatures of Axion-like Particles at FCC-$ee$](https://arxiv.org/abs/2612.48773)（`arXiv:2612.48773v1`，Tisa Biswas；投稿日 `2026-12-30`，公告日 `2026-12-31`；全文状态：`HTML 全文已精读（152,016 字符，truncated: false）`）
- **核心物理问题**：
  - *问题*：在 FCC-ee 可见强子 ALP 频道（`94/163/240/365 GeV`，$a\to$ 双喷注/合并喷注）中，非零 $c_{\tilde G}$ 或导数基一圈 $\Delta c_{\tilde G}^{\rm eff}$ 诱导的共振伪装态 $a\to gg$ 会多大程度穿透仅用 SM `γqq̄` 训练的 `ss`-BDT 并扭曲 `c_s/c_b` 与 $n$（$g_q\propto m_q^n$）测定？添加显式 `a→gg` 第四标记类并跨质量/能量（利用 $\Gamma(gg)/\Gamma(ss)\propto m_a^2$）联合拟合 $(c_b,c_c,c_s,c_{\tilde G})$，能否破解 `(c_G~, c_s)` 简并？
  - *原文事实*：`2612.48773v1` 全程固定 $c_{\tilde G}=0$，不含 `a→gg` 样本或第四类似然；Sec. II.2 忽略手征翻转一圈 $\Gamma(gg)<2\%$（并提及导数基 $100\,\mathrm{GeV}$ 处达 `16%`）；Table 3 显示 `240 GeV` 下 `P_s>0.5` 对 `s` 为 `53.7%`、对 `g` 错标 **`32.5%`**（`94 GeV` 为 `52.3%` vs **`55.3%`**）；Table 13 显示 `ss`-BDT 包含 `max(P_g)` 但未在 `a→gg` 共振信号上训练；Fig. 14 给出 `m_a=30 GeV, f_a=3 TeV` 处 `c_s/c_b<3.3` (`BP1`, `n>0.70`) / `<2.0` (`BP2`, `n>0.82`)。
  - *自主物理推断*：Python 核算给出 $\Gamma(gg)/\Gamma(bb)=\frac{16}{3}(c_{\tilde G}/c_b)^2(m_a/m_b)^2$（`m_a=100, m̄_b=2.8 GeV` 时 `c_G~/c_b=0.00485≈α_s/(8π)` 复现原文 `16%`）。双喷注 `P_s>0.5` 裸效率 `ss=0.2884`、`gg=0.1056`，故即便手征翻转一圈 `2%` 也带来 `15.9×` 于真 `ss` 的裸假阳性；`m_a=30 GeV` 导数基一圈 `c_G~^eff/c_b=0.0047` 给出裸 `k_fake=12.35`（表观 `c_s/c_b=3.65, n=0.67`），即便假设原文 `max(P_g)` 额外压制 `5×` 仍有 `k_fake=2.47`（表观 `1.86, n=0.84`），而树级 `|c_G~/c_b|=0.0052–0.0094`（`f_a=3 TeV` 下 `1.7–3.1×10^-6 GeV^-1`）即触及 BP2/BP1 95% CL 边界。
  - *待验证假设*：(a) 复现原文 `ss`-BDT 后实测 `a→gg` 穿透率是否确实高于 `1/30`；(b) 4 类 `(bb,cc,ss,gg)` 分类器在 `Pythia8` tune 误差下能否跨 `m_a=12–100 GeV` 解耦 `(c_G~, c_s)`；(c) 补核 LHC 低质量双喷注/$\gamma+j$ 对 `c_G~/f_a` 的真实上限。
- **有限查新与差异**：arXiv/INSPIRE 未见针对 FCC-ee `b/c/s/g` 四类联合拟合与 `a→gg` 污染 `c_s` 审计的文献（`2612.16884v1` 为 mALm `Z→ff̄a`，`Meena et al. 2025` FCC Note 未读原文仅据 `[65]` 知其专注 `γa→γgg`）。**严格区分于**用户逃逸 ALP（`2612.30029v2`）与 `2509.17718`（$Z\to\gamma a$ 轻子+单光子），不违背任何去重规则（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`FeynRules`（含 `c_G~, c_b, c_c, c_s, c_W~, c_B~` 线性 ALP UFO）+ `MadGraph+Pythia8+Delphes (IDEA)` + 4 分类 `XGBoost` 与 4 参数轮廓似然（对比原文 3 类 BDT 基线）；`micrOMEGAs` 不适用。工具不能自动解决：需挂载公开 `IDEA` 味标记网络权重或透明代理参数化、核验不同强子化 tune 的 `s/g` 差异及 `94 GeV` QED ISR 辐射回退。
- **否证条件与最小验证**：若复现原文 `ss`-BDT 后对 `a→gg` 额外压制 `>30×`（一圈 `k_fake<0.5`）则撤回“一圈污染危机”说法，转评估树级四耦合联合测定；若计入 tune 误差无法以 $\ge 2\sigma$ 分离 `c_G~/c_b=0.03` 与 `c_s/c_b=10` 则否证；若 ML 较矩形 `(P_s, P_g)` cut 增益 $<15\%$ 则舍弃 ML。详见 [daily/2027-01-01.md](daily/2027-01-01.md)。

### `IDEA-014`：压缩质量热遗迹缪子门户暗物质在未来缪子对撞机上的互补解耦与暗 $U(1)$ 赝狄拉克检验：单光子 $\chi_1\chi_2\gamma$、软双缪子 $\eta^+\eta^-(\gamma)$ 与同号 $\mu^\pm\mu^\pm\to\eta^\pm\eta^\pm$ 零点

- **状态**：`待最小验证` | **首次记录**：`2027-01-02` | **类型**：`独立新课题` | **优先级**：`高`
- **去重键**：`muon-collider-compressed-muon-portal-pseudo-dirac-dm-soft-dimuon-same-sign`
- **来源论文**：[High-energy xenon recoils from thermal Majorana dark matter in the muon portal](https://arxiv.org/abs/2612.50169)（`arXiv:2612.50169v1`，Da Huang, Jia-Jun Wu, Chao-Qiang Geng；投稿日 `2026-12-31`，公告日 `2027-01-01`；全文状态：`HTML 全文已精读（81,914 字符，truncated: false）`）
- **核心物理问题**：
  - *问题*：避开已拥挤的 `LZ230616` 直接探测重述（见 `IDEA-008`），针对 `2612.50169v1` 导出的紧凑热遗迹缪子门户切片（$m\in[0.5,5]\,\mathrm{TeV}$、$\Delta_\eta=m_\eta-m\in[0.7,14]\,\mathrm{GeV}$、$g\simeq 0.91\sqrt{m/1\,\mathrm{TeV}}$、单味右旋 $\eta^+$），在 `3/10 TeV` 缪子对撞机上联合单光子 $\mu^+\mu^-\to\chi_1\chi_2\gamma$（测 $m,g$）、$t$ 道主导的压缩软双缪子 $\mu^+\mu^-\to\eta^+\eta^-(\gamma)$（测 $\Delta_\eta$ 与审计 BIB/$p_T^\mu$ 阈值盲区）与同号 $\mu^\pm\mu^\pm\to\eta^\pm\eta^\pm$ 暗 $U(1)$ 零点判决（区分赝狄拉克 $\chi_{1,2}$ 与单 Majorana $\chi_1$），能否破解 $(m,\Delta_\eta,g)$ 退化并闭环检验热遗迹起源？
  - *原文事实*：`2612.50169v1` 用 `LanHEP+micrOMEGAs`（含规范、$p$ 波与单独 $s$ 波 Coulomb 修正）固定 $h_1=g, h_2=ig$ 赝狄拉克对热遗迹耦合 $g\simeq 0.91\sqrt{m/1\,\mathrm{TeV}}$，结合双光子极化率与 IceCube 太阳中微子得允许隙 $\Delta_\eta\gtrsim 1.8\,\mathrm{GeV}$（$\le 1\,\mathrm{TeV}$）至 $\gtrsim 0.7\,\mathrm{GeV}$（$5\,\mathrm{TeV}$）。原文 Sec. IV.2 仅一句话提及 `2301.12524`，未做任何对撞机模拟或同号检验。
  - *自主物理推断*：Python 树级验算确认 Eq. (13)/(14) 比值 `1.056`、Table 1 $\tau_{\chi_2}=0.869\,\mathrm{ms}$，且沿热遗迹线 $\eta^+\to\mu^+\chi_{1,2}$ 瞬发宽度仅依赖 $\Delta_\eta$（$\Gamma\simeq 6.4\times 10^{-5}\text{--}1.3\times 10^{-2}\,\mathrm{GeV}$, $c\tau\simeq 15\text{--}3100\,\mathrm{fm}$）。`10 TeV` 缪子对撞机下 `μ+μ-→χ1χ2` 达 `13.2–468.5 fb`（粗估辐射因子 `~5.4–6.6%`，尖锐端点 $E_\gamma^{\max}=4.2/3.2/0.95\,\mathrm{TeV}$ @ `2/3/4.5 TeV`），`t` 道 `η+η-`（`53.2–285.3 fb`）压倒纯 DY（`0.02–0.23 fb`）达 `230–3300×` 且软缪子 $E_\mu\in[0.22, 49]\,\mathrm{GeV}$ 敏感于 $\Delta_\eta$；同号 `μ+μ+→η+η+` 在赝狄拉克下压至 `10^-13–10^-11 fb`，单 Majorana（$g_M\simeq 0.971g$）达 `6.0–387.0 fb`（`10 TeV`）/`74.3–306.1 fb`（`3 TeV`）/`175.5 fb`（`2 TeV, 0.5 TeV`）。
  - *待验证假设*：(a) 含内韧致辐射、`s-t` 干涉、QED ISR 与 SM 本底后 `(m, Δ_η, g)` 的真实 `95% CL` 精度；(b) 保守 `p_T^μ` 阈值与 BIB 下 `Δ_η≤2.2 GeV` 是否存在软缪子盲区；(c) `micrOMEGAs` 精确 `g_M(m)` 与 `χ1χ2γ vs χ1χ1γ` 形状差。
- **有限查新与差异**：arXiv/INSPIRE 确认 `muon portal + muon collider`（0）、`same-sign + muon collider + lepton portal/slepton`（0）；`2301.12524v1`（读前 80k 字符）仅为单 Majorana `mono-X`（`BP3 Δ=2 GeV` `<2%` 遗迹）且无压缩 `η+η-(γ)` 软双缪子或同号检验；`2611.34438v1` 仅简述 LHC `m_S≳300 GeV`。与用户 ALP、隐藏 $\mathrm{SU}(2)_D$ 五重态、`IDEA-008` 及 `IDEA-012` 完全正交（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`FeynRules`（赝狄拉克与单 Majorana UFO）+ `micrOMEGAs`（仅核验 `g(m), g_M(m)` 与共湮灭，不假定算双光子极化率）+ `MadGraph+Pythia8+Delphes (Muon Collider)` + `XGBoost`/2D 轮廓似然（对比简单 `(E_γ, p_T^μ)` 基线）。工具不能自动解决：标准 `Delphes` 无低 `p_T^μ ∈ [0.5, 10] GeV` 区真实 BIB 假软缪子率与卷曲效率，须做参数化阈值压力测试。
- **否证条件与最小验证**：若含 `νν̄γ` 与 BIB 后 `10 TeV` `χ1χ2γ` `95% CL` 未达 `m=3 TeV` 则降级；若 `p_T^μ>5 GeV` 下 `Δ_η≤2.2 GeV` 在 `m≥1.5 TeV` 均 `<2σ` 则诚实收窄为软缪子盲区审计；若 ML 较 2D 分箱增益 `<15%` 则舍弃 ML。详见 [daily/2027-01-02.md](daily/2027-01-02.md)。

### `IDEA-015`：FCC-ee 信号无关奇异 Higgs 衰变搜索的系统误差破局：脱离 3% IP 校准脆弱点的 LLP 位移顶点解耦、`Z→νν̄` 渠道增益检验与无量纲子结构抗建模测试

- **状态**：`待最小验证` | **首次记录**：`2027-01-02` | **类型**：`独立新课题` | **优先级**：`中`
- **去重键**：`fccee-signal-agnostic-exotic-higgs-llp-dv-calibration-nunu-dimensionless`
- **来源论文**：[Looking for the unexpected in Higgs decays: a signal-agnostic machine-learning search for exotic Higgs decays at FCC-ee](https://arxiv.org/abs/2612.50329)（`arXiv:2612.50329v1`，Rameswar Sahu；投稿日 `2026-12-31`，公告日 `2027-01-01`；全文状态：`HTML 全文已精读（147,513 字符，truncated: false）`；交叉方法参考：`2612.49300v1` HTML 全文已精读）
- **核心物理问题**：
  - *问题*：针对刚建立的 FCC-ee `Z(→ee,μμ)h` 信号无关搜索（`2612.50329v1`）暴露的三个定量脆弱点，能否联合 (i) 带符号/负侧 `d_0` 校准的中性指向位移顶点视图替代极脆弱的 `S_IP` 高斯尾，在 `K=1.05–1.10` 误标定下保持 `<2σ` 假阳性率并桥接 `cτ∈[0.05 mm, 1 m]` LLP 奇异 Higgs 衰变、(ii) 受 `2612.49300v1` 启发的无量纲（$d=0$）衰变结构视图与 $\tau$/轻子 ID，破解 `B3(4g, m_a=50)` 的 `L^{-0.19}` 系统误差天花板与 `B2(bb̄ττ)` 的 `9.7×` 泛化代价，及 (iii) 同协议检验原始产率高 `3.7×` 但无 `m_rec` 的 `Z→νν̄ h` 渠道究竟净增益还是被 `WW/ZZ/νν̄qq` 淹没？
  - *原文事实*：`2612.50329v1`（`10.8 ab^-1`, `166,286` 事例）用 35 特征 `XGBoost` + DCTR `σ_mod` 得 16 基准 `3σ` 达标 `1.40×10^-3–1.13×10^-2`（中位泛化代价 `3.6×`），同时暴露：径迹 IP 分辨率仅劣化 `5%`（`K=1.05`）即致 `Z_cal=5.3`（容差 `~3.4%`）；默认 `Herwig 7.3.0` 致 `Z_cal=29.0`；`B3(50)` 达标恶化 `1.65×` 且标度降至 `L^{-0.19}`；`B2` 因无 `τ` ID 泛化代价 `9.7×`；原文排除 DV/LLP 与 `Z→νν̄`。`2612.49300v1` 在 ATLAS Record 80030 证实仅保留 `d=0` 无量纲输入将总系统误差 `26.3%→15.8%`（`R_50: 41.8→18.9`）。
  - *自主物理推断*：计入 `Z→ℓℓ` `80.0%` 接受率，FCC-ee `240 GeV` 原始 `Z(→νν̄)h` 产率约为 `Z(→ee,μμ)h` 的 `3.71×`（`~434,592` vs `146,283`）；将显式中性指向 DV 视图与无量纲提示态结构视图置于 `multi-view` 校准下，可分别解耦 `K=1.05` 假尾与 `α_s^FSR`/`Herwig` 标度漂移。
  - *待验证假设*：(a) 无量纲特征在干净 `e+e-` 环境下的信号保留率与 `Herwig`/`B3` 改善幅度；(b) `Z→νν̄` 在真实 `WW/ZZ/eνW/νν̄qq` 本底与 `σ_mod` 下的净 `3σ` 收益；(c) 参数化 DV 视图在 `K=1.05–1.10` 下的假阳性稳健性。
- **有限查新与差异**：arXiv/INSPIRE 确认 `2612.50329v1` 为首篇 FCC-ee 奇异 Higgs 信号无关异常检测论文；`2412.10141v2`（全文已读）为专用 `Z(→ℓℓ)h→ss→4b` 双 DV 分析（`cτ∈[10 mm, 10 m]`，对 `<10 mm` 与非 `4b` 盲区）。*注意：Sahu 在 Sec. VIII 已提及 DV 与 `Z→νν̄/qq̄`，存在中等抢发风险*。与用户已有工作及 `IDEA-001..014` 完全正交（注：未查到重复不等于证明原创）。
- **工具映射与边界**：`MadGraph/Pythia8`（可选 `Whizard`）+ `Delphes (IDEA)` + `XGBoost` 多视图 + DCTR + `split-conformal`/双变量高斯校准（对比 `2612.50329v1` 35 特征基线与 `2412.10141v2` 基线）；`micrOMEGAs` 不适用。工具不能自动解决：标准 `Delphes IDEA` 无 `ACTS/LCFIPlus` 次级顶点拟合与材料核相互作用假 DV，须参数化效率/假率压力测试，且须严格控制 `eνW/Bhabha` 有限 MC 权重方差 `σ_λ`。
- **否证条件与最小验证**：若无量纲视图对 `B3(50)` 改善 `<15%` 或 `Herwig` `Z_cal` 降幅 `<50%` 且其他基准恶化 `>30%` 则否证消融线；若 `Z→νν̄` 相对 `Z→ℓℓ` `3σ` 未提升 `≥20%` 则否证 `νν̄` 扩展；若 `K=1.05` 下 DV 视图仍 `Z_cal>2.5` 则否证校准破局。详见 [daily/2027-01-02.md](daily/2027-01-02.md)。



