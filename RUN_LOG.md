# RUN_LOG — 标度起源 kill-test

日期：2026-12-03 ｜ 环境：Windows，Lean 4.36 + Std（无 Mathlib），Python 3.11

1. `lean ScaleKill.lean`
   - 结果：`exit 0`；`#check c1_cert : ScaleCertificate`；`#eval eligible_to_promote c1_cert → false`
   - `#print axioms fitting_matches_any_value → 不依赖任何公理`
   - `#print axioms fixed_scale_not_match → 不依赖任何公理`
   - 修正记录：ℚ/Rat 在本 bare 环境类型类实例不可靠 → 全部改用 core `Nat` + `rfl/decide`。

2. `python scale_kill_test.py selftest`
   - 结果：`ALL_PASS = true`
   - surjectivity: 5/5 目标命中（含 80.379, 91.1876, 1.16637 …）
   - planck_off_by_orders: dex ≈ 15–17；手调 v 后相对误差 ≈ 8.2%
   - negative_control: s=v 无网络内部起源（None）
   - promotion_blocked: Indicator（未收讫且有自由旋钮）
   - 产物：`scale_kill_results.json`

3. 归属核对：SM $M_W=gv/2$ 为已知结果，非本项目原创（见 README prior art）。

## 复现命令
```
lean ScaleKill.lean
python scale_kill_test.py selftest
```
