# REPORT — 标度起源 kill-test

## 被审断言
TOE‑SYLVA `framework/09_other_constants_derivation.md`：W 质量 $M_W$（及 $G_F,\Lambda$）由因果网络“涌现推导”（文中以“定理”标注）。

## 结论
**非推导。** 拟合式 $2M=g\,s$ 有两个自由旋钮 $(g,s)$ 却只约束一个观测量 $M$：
- **Lean**：`fitting_matches_any_value` 给出对**任意** $M$ 的构造解 $(2,M)$，且**不依赖任何公理**（比形式化占位更强的干净性）。故该式**永不被否证**，无预测内容。
- **数值**：复现 09 §1.6.3 —— 先验取 $s=M_{Pl}=10^{19}$、$g\approx0.6$ → $M_W\approx3\times10^{18}$，比真值 80 GeV 偏 **15+ 数量级**（09 自认“问题”）；再把 $s$ 手调成 $v=246$ → 73 GeV（相对误差 ~8%）。**吻合完全来自换旋钮**，非网络给出。
- **换旋钮后 $M_W=gv/2$ 恰是 SM 树级别名式**（见 prior art）：因果网络在计算里已退出，属**复述/换名**。

## 判据与状态
| 项 | 值 |
|---|---|
| 本体类（应属） | Indicator（有损拟合） |
| 自由旋钮 | $s\,(M_{Pl}\!\to\!v),\ g_{inter},\ \langle C_{inter}\rangle$ |
| 必然失败句 | “不给定 $v$、仅由网络内部参数即可把 $M_W$ 落在 70–90 GeV。” → 现假 |
| 升级路径 | 网络内部“标度起源原理”推导 $s$（不靠手调）+ 外部收讫 |
| 当前裁决 | **Suspended / Indicator**（`eligible_to_promote = false`） |
| 状态 | Under Suspicion；被推翻即改判留痕 |

## 与 SID/断点学说的关系
这是 C1 断点的**机器闭合**：把“该从‘定理’退回‘假设’”变成 Lean 定理 + `decide` 判据 + 可复算 JSON，而非又一段散文。对应 `evidence-schema` 断点表 `BP-*` 同族。
