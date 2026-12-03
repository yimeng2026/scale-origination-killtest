/-
  ScaleKill.lean — 「标度起源」kill-test 内核（TOE-SYLVA framework/09 断点 C1）

  诚实归属（prior art）：标准模型里 W 质量树级别名 M_W = (g·v)/2，其中 v≈246 GeV
  是被“测量”的输入（Higgs vev），并非 SM 推导——即 hierarchy / naturalness 问题公开未解
  (Weinberg 1979; 't Hooft naturalness)。TOE-SYLVA `09_other_constants_derivation.md`
  先取 s:=M_Pl(10^19 GeV) 算出 M_W≈3e17（差 15 数量级，文中自认“问题”），再手调 s:=v
  得 73 GeV 称“吻合”。本内核把“这不是推导”变成机器可检定理。

  核心命题：拟合关系有“两个自由旋钮 (g,s)、一个观测量 M”⇒ 对任意 M 都能找到 (g,s)
  使其成立 ⇒ 该式永不被否证、零预测内容；除非 s 由“网络内部标度起源原理”先验固定。
  否则应判 Indicator（有损拟合），非 Metric（推导）。

  工具约束：本机 Lean 4.36 + Std，ℚ/Rat 类型类实例不可靠，故全程用 core 最稳的 Nat，
  以“乘式”表述拟合、避免除法。
-/
import Std

/-- 一个拟合方案：两个自由旋钮 g（耦合）与 s（层间标度）。 -/
structure Fit where
  g : Nat
  s : Nat

/-- 【主定理·退化的充分性 / surjectivity】对任意目标 M，都存在拟合 (g,s) 使
    2 * M = g * s。即“两旋钮一观测量”的拟合**总能命中**，故不构成对 M 的约束或预言。 -/
theorem fitting_matches_any_value (M : Nat) : ∃ f : Fit, 2 * M = f.g * f.s :=
  ⟨⟨2, M⟩, rfl⟩

/-- 【固定旋钮即落错侧】把“先验固定大标度”可判定化：观测目标 2*M_W(=160)，
    与固定旋钮给出的乘积（示例量级 6*10^5）不等——一旦旋钮被先验固定，
    “靠调旋钮凑到吻合”就失效，暴露吻合实为手调的结果。 -/
theorem fixed_scale_not_match : (160 : Nat) ≠ 6 * (10 : Nat)^5 := by decide

/-- SID 风格的“怀疑证书”：标度起源未被推导，须外部收讫才可升 Metric。 -/
structure ScaleCertificate where
  claim        : String
  freeDials    : List String   -- 隐藏自由度
  killClause   : String        -- “若为推导则必真、但现被否”的句子
  receiptedBy  : Option String -- 外部收讫人；none = 未收讫
  verdict      : String        -- Metric | Indicator | Suspended

def c1_cert : ScaleCertificate where
  claim       := "framework/09: M_W (及 G_F, Lambda) 由因果网络涌现推导"
  freeDials   := ["层间标度 s (先M_Pl后改v)", "g_inter", "<C_inter>"]
  killClause  := "不给定 v、仅由网络内部参数即可把 M_W 落在 70-90 GeV。"
  receiptedBy := none
  verdict     := "Indicator"

/-- 升级条件（可被反驳的接口）：若有人给出网络内部“标度起源原理”，
    不靠手调即定出 s，则应把 verdict 改 "Metric" 并填 receiptedBy；否则保持 Indicator。 -/
def eligible_to_promote (cert : ScaleCertificate) : Bool :=
  cert.receiptedBy.isSome && cert.freeDials.isEmpty

#check c1_cert
#eval eligible_to_promote c1_cert   -- 期望 false：尚未收讫且仍有自由旋钮
#print axioms fitting_matches_any_value
#print axioms fixed_scale_not_match
