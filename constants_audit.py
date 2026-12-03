#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""constants_audit.py — 把「涌现常数」断言表编成数据并跑一致性检查（零依赖，可复算）
判据 = ScaleKill 内核：两旋钮一观测量 ⇒ 无预测内容 ⇒ Indicator（除非有标度起源原理 + 外部收讫）。
'PASS' 指审计**自洽**（含正确放行的 CLEARED 行），非指被审物理成立。"""
import json, sys

ROWS = [
 dict(name="alpha^-1~137", loc="16:463,490,1258", verdict="Indicator",
      free_dials=["gamma=2.2","p=0.52","ln(10)","C_network~3.94"],
      self_admitted_open=True, citations=[], derived_by_network_claim=True),
 dict(name="M_W", loc="09:186-208", verdict="Indicator",
      free_dials=["scale s (M_Pl->v)","g_inter","<C_inter>"],
      self_admitted_open=True, citations=[], derived_by_network_claim=True),
 dict(name="G_F", loc="09:83", verdict="Indicator",
      free_dials=["M_Pl","g_inter","<C_inter>","Delta_L"],
      self_admitted_open=False, citations=[], derived_by_network_claim=True),
 dict(name="M_Z/theta_W", loc="09:115,157", verdict="Indicator",
      free_dials=["scale","g_inter"], self_admitted_open=False,
      citations=[], derived_by_network_claim=True),
 dict(name="Lambda~1e-122 M_Pl^4", loc="102:77,81", verdict="Indicator",
      free_dials=["L_max"], self_admitted_open=True,
      citations=[], derived_by_network_claim=True),
 dict(name="w0=-1", loc="102:125,134", verdict="Restatement",
      free_dials=["static-defect assumption"], self_admitted_open=False,
      citations=["LambdaCDM"], derived_by_network_claim=True),
 dict(name="m_nu", loc="16:822,1192", verdict="Indicator",
      free_dials=["layer params"], self_admitted_open=False,
      citations=["cosmology bound"], derived_by_network_claim=True),
 dict(name="g-2 independent", loc="16:591,1224", verdict="Circular-Pending",
      free_dials=["gamma reused from alpha fit"], self_admitted_open=True,
      citations=[], derived_by_network_claim=True),
 dict(name="QEC surface-code p_th", loc="qec:153,171", verdict="CLEARED",
      free_dials=[], self_admitted_open=False,
      citations=["Aharonov-Kitaev","Fowler2012","Google2024"], derived_by_network_claim=False),
 dict(name="color code p_th", loc="qec:194", verdict="CLEARED",
      free_dials=[], self_admitted_open=False,
      citations=["Bravyi2018"], derived_by_network_claim=False),
 dict(name="LDPC p_th", loc="qec:195", verdict="CLEARED",
      free_dials=[], self_admitted_open=False,
      citations=["HHHO","Panteleev-Kalachev"], derived_by_network_claim=False),
]

def checks():
    errs=[]
    for r in ROWS:
        v=r["verdict"]
        if v in ("Indicator","Circular-Pending") and not r["free_dials"]:
            errs.append(f"{r['name']}: Indicator/Circular 却无自由旋钮登记")
        if v=="CLEARED":
            if not r["citations"]:
                errs.append(f"{r['name']}: CLEARED 却无引用依据")
            if r["derived_by_network_claim"]:
                errs.append(f"{r['name']}: 自称由网络推导却判 CLEARED（应降 Indicator）")
        if r["self_admitted_open"] and v=="Metric":
            errs.append(f"{r['name']}: 仓库自认开放，审计不得判 Metric")
    return errs

def run():
    errs=checks()
    tally={}
    for r in ROWS: tally[r["verdict"]]=tally.get(r["verdict"],0)+1
    res=dict(
        rows=len(ROWS), tally=tally,
        audit_consistent=(len(errs)==0), errors=errs,
        note="'PASS'=审计自洽(含正确放行 CLEARED)，非被审物理成立；升级需标度起源原理+外部收讫",
    )
    return res

if __name__=="__main__":
    r=run()
    print(json.dumps(r, ensure_ascii=False, indent=2))
    json.dump(r, open("constants_audit_results.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
    sys.exit(0 if r["audit_consistent"] else 1)
