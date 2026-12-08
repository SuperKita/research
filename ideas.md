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

