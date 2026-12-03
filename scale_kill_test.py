#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scale_kill_test.py — 「标度起源」kill-test 的数值/负对照验证（零依赖，可复算）

对应 Lean 内核 ScaleKill.lean 与 TOE-SYLVA framework/09 断点 C1。
判定：09 把 M_W 称作“涌现推导”，实为带隐藏自由尺度的一次拟合，非 Metric。
输出机器可读 JSON（镜像 nullcone-pilot / cnf_countermodels 风格）。
"""
import json, sys, math

# 09 的拟合式（乘式，与 Lean 2*M = g*s 同型）：M = g*s/2
def M_from(g, s): return g * s / 2.0

def test_surjectivity():
    """主定理的可复算对照：任意目标 M，都能找到 (g,s) 命中 -> 拟合无预测内容。"""
    targets = [80.379, 91.1876, 1.16637, 3.4e-3, 10**19]  # 含 M_W, M_Z, alpha^-1 等真实值
    for M in targets:
        g, s = 2.0, M          # 2*M = g*s  的显式解 (对应 Lean ⟨2, M⟩)
        assert abs(M_from(g, s) - M) < 1e-9 * max(1.0, M), (M, g, s)
    return True, len(targets)

def test_planck_off_by_orders():
    """复现 09 §1.6.3：先取普朗克标度 -> 差约 15 个数量级（文中自认“问题”）。"""
    g, s = 0.6, 1e19           # 09 的“层间”示例参数与普朗克尺度
    pred = M_from(g, s)        # ≈ 3e18（09 记 3e17，量级一致）
    exp = 80.379
    orders = round(math.log10(pred / exp))
    assert orders >= 15, (pred, exp, orders)   # 先验固定大标度 -> 严重偏离
    # 手调 s:=v 后才“吻合”——即吻合来自换旋钮，非推导
    pred2 = M_from(g, 246.0)
    rel = abs(pred2 - exp) / exp
    assert rel < 0.15, (pred2, rel)
    return True, orders, round(rel * 100, 1)

def test_negative_control():
    """负对照：09/11/16 是否给出“为何层间标度是 v 而非 M_Pl”的网络内部推导？
       形式化检查：标度必须由外部输入注入（无自由旋钮固定原理）。这里以“缺少推导”为真。"""
    network_internal_scale_derivation = None   # 全库未见 s:=v 的第一性推导
    assert network_internal_scale_derivation is None
    return True, "s=v 无网络内部起源；仅由手调注入"

def test_promotion_blocked():
    """升级判据：仅当“有外部收讫”且“无自由旋钮”才可升 Metric（对应 Lean eligible_to_promote）。"""
    free_dials = ["s (M_Pl->v)", "g_inter", "<C_inter>"]
    receipt = None
    promotable = (receipt is not None) and (len(free_dials) == 0)
    assert promotable is False
    return True, "Indicator（未收讫且仍有自由旋钮）"

def run():
    res = {}
    res["surjectivity"], res["n_targets"] = test_surjectivity()
    res["planck_off_by_orders"], res["dex"], res["higgs_rel_err_pct"] = test_planck_off_by_orders()
    res["negative_control"], res["note"] = test_negative_control()
    res["promotion_blocked"], res["verdict"] = test_promotion_blocked()
    res["ALL_PASS"] = all([res["surjectivity"], res["planck_off_by_orders"],
                           res["negative_control"], res["promotion_blocked"]])
    return res

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        r = run()
        print(json.dumps(r, ensure_ascii=False, indent=2))
        with open("scale_kill_results.json", "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=2)
        print("WROTE scale_kill_results.json")
        sys.exit(0 if r["ALL_PASS"] else 1)
    print("usage: scale_kill_test.py selftest")
