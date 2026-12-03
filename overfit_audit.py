#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""overfit_audit.py — 自由度判据：区分“真预测”与“逐常数手调”（零依赖，可复算）

判据（比单常数 surjectivity 更锋利）：
  一个模型对某个前沿有预测力，当且仅当
      可调自由参数数 d  <  它“命中”的独立观测量数 o
  否则它只是在插值（d >= o 时总能匹配任意数据 -> 零预测内容 -> Indicator/OVERFIT）。
  教科书模型常 d=1 却同时给出多个相互锁定的观测量 -> o>d -> 真预测 -> CLEARED。

本脚本对 TOE-SYLVA 若干“涌现/预言”断言套用该判据。PASS=判据自洽（含正确放行 CLEARED）。
"""
import json, sys

# 每条：observables=被“命中”的独立观测量, dials=独立自由旋钮, locked=观测量是否由更少旋钮联锁给出
CASES = [
  dict(name="Starobinsky 暴胀 (framework/65)",
       observables=["n_s","r"], dials=["N"], locked=True,
       cite="Starobinsky 1980; n_s=1-2/N, r=12/N^2 (教科书, 文中已引用)",
       verdict_expect="CLEARED"),
  dict(name="表面码阈值 (qec_ftqc)",
       observables=["p_th"], dials=[], locked=False,
       cite="Fowler/Bravyi/Google2024 (文中正确引用)", verdict_expect="CLEARED"),
  dict(name="α=1/137 (framework/16)",
       observables=["alpha"], dials=["gamma=2.2","p=0.52","ln10","C_network~3.94"], locked=False,
       cite="无外部预测；旋钮为拟合 α 而反解", verdict_expect="OVERFIT"),
  dict(name="M_W (framework/09)",
       observables=["M_W"], dials=["s(M_Pl->v)","g_inter","<C_inter>"], locked=False,
       cite="换 s 后即 SM 树级别名 gv/2", verdict_expect="OVERFIT"),
  dict(name="Λ (framework/102)",
       observables=["rho_Lambda"], dials=["L_max"], locked=False,
       cite="文中自认：L_max 未由第一原理定 (102:81)", verdict_expect="OVERFIT"),
]

def dof_verdict(c):
    d = len(c["dials"]); o = len(c["observables"])
    if d == 0:
        return "CLEARED"      # 无自由参数、由已定义模型算出 -> 真预测/参数自由计算
    if o > d and c["locked"]:
        return "CLEARED"      # 少旋钮联锁多观测量 -> 真预测
    if d >= o:
        return "OVERFIT"      # 旋钮 >= 观测 -> 插值，无预测内容
    return "Indicator"

def run():
    errs=[]; rows=[]
    for c in CASES:
        v = dof_verdict(c)
        rows.append(dict(name=c["name"], dials=len(c["dials"]), obs=len(c["observables"]),
                        verdict=v, expected=c["verdict_expect"], ok=(v==c["verdict_expect"])))
        if v != c["verdict_expect"]:
            errs.append(f"{c['name']}: 判据给 {v}，预期 {c['verdict_expect']}")
    tally={}
    for r in rows: tally[r["verdict"]]=tally.get(r["verdict"],0)+1
    return dict(criterion="predictive iff dials<observables (且观测量联锁)",
                rows=rows, tally=tally, audit_consistent=(len(errs)==0), errors=errs,
                note="CLEARED=规范引用/少旋钮多预言; OVERFIT=逐常数手调, 非预测")

if __name__=="__main__":
    r=run()
    print(json.dumps(r, ensure_ascii=False, indent=2))
    json.dump(r, open("overfit_audit_results.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
    sys.exit(0 if r["audit_consistent"] else 1)
