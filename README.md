# scale-origination-killtest




> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-11 · 14 次提交 · **地基线 · TOE-SYLVA**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

一个**窄、可证伪、机器可检**的前沿断言审计 pilot，模板取自 FLORA（中间层押注 + 独立零对照）与 `toe-nullcone-pilot`（REPORT + RUN_LOG + 可复算）。目标：把 TOE‑SYLVA `framework/09` 里“W 质量/费米常数由因果网络**涌现推导**”这一断言，判成**可核的**结论，而不是再写一段散文。



## 一句话结论

`framework/09` 的 $M_W$ 式在“**两个自由旋钮 (g, s)、一个观测量 M**”的结构下，对任意 $M$ 都能命中——这是**拟合/复述 SM**，不是推导。诚实档位 = **Indicator**；升级为 Metric 的**唯一**条件：给出网络内部的**标度起源原理**（为何层间标度是 $v$ 而非 $M_{Pl}$），而全库缺此。



## 证据（prior art 归属，不冒充原创）

- 标准模型树级别名 $M_W=\tfrac{1}{2}gv$，其中 $v\approx246$ GeV 是**测量的输入**（Higgs vev），非 SM 推导 —— *S. Weinberg, Phys. Rev. D 13, 974 (1976)*；naturalness/hierarchy 综述见 *'t Hooft 1979; Martin, “Supersymmetry Primer”, arXiv:hep‑ph/9709356*。

- 本项目**不提出**新的标度起源理论，只做**否证性审计**；SM/W 关系是已知物理，引用如上。

- 被审对象：TOE‑SYLVA `framework/09_other_constants_derivation.md` §1.6.3（先取 $M_{Pl}$ 得 $3\times10^{17}$、再手调 $v$ 得 73 GeV“吻合”）。



## 方法与可复算产物

| 件 | 内容 | 验证 |

|---|---|---|

| `ScaleKill.lean` | 主定理 `fitting_matches_any_value`（∀M ∃(g,s): 2M=g·s，构造子证明）+ `fixed_scale_not_match`（可判定 `decide`）+ `ScaleCertificate` | `lean ScaleKill.lean` → **exit 0、0 sorry、不依赖任何公理** |

| `scale_kill_test.py` | 单射性对照 / 复现 15 数量级偏离 / 负对照（s=v 无内部起源）/ 升级阻断 | `python scale_kill_test.py selftest` → **ALL_PASS=true**，产 `scale_kill_results.json` |

| `REPORT.md` / `RUN_LOG.md` | 结论与逐条复算记录 | — |



## 升级判据（可被反驳的接口）

`eligible_to_promote(cert) = cert.receiptedBy.isSome && cert.freeDials.isEmpty`。

当前 `#eval → false`。任何人在**冻结预测（数据前）**给出网络内部 $s$ 的推导并通过外部复核，即可把 `verdict` 由 `Indicator` 升为 `Metric`——本 pilot 乐于被这样推翻并留痕。



## 边界（不粉饰）

- 这不是“TOE 进展”，是**一条具体统一断言的否证记录**；判据遵循 SID 命题二/退化。

- 状态：**Under Suspicion**，裁决权交能跑出冻结外样本的人。

- 不含任何复制的他人前沿成果；仅上述公开文献的常规引用。



## License

MIT（可商用；见 `LICENSE`）。引用的 SM 结果版权归其原作者。



## 推广：全常数断言审计（以此类推，不另开仓）

同一判据批量核查所有“涌现某常数”断言，见 `constants_audit.md` / `constants_audit.py`（产 `constants_audit_results.json`，审计自洽）：6 Indicator + 1 Restatement + 1 Circular‑Pending + 3 CLEARED。QEC 表面码/色码/LDPC 阈值因**正确引用已知值**被判 CLEARED —— 审计放行规范引用，不为凑断点而误判。


## 🔗 关联项目（千界花园）

| 项目 | 关系 |
|---|---|
| [TOE-SYLVA](https://github.com/yimeng2026/TOE-SYLVA) | framework/09 窄可证伪 pilot |

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)

---

**跨线连接层**：[映射表](https://github.com/yimeng2026/garden-crosswalk) · [领域模板](https://github.com/yimeng2026/garden-templates) · [端到端演示](https://github.com/yimeng2026/garden-demo) · [总索引](https://github.com/yimeng2026/garden-index)
