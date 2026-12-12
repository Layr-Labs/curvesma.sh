/-
  SequentialRestartTheorems.lean
  Standalone Lean 4.36.0 formal verification (zero external dependencies, zero `sorry`,
  zero `native_decide`, zero custom axioms).

  Formalizes four structural theorems for Stage-4 & Stage-2 STNFS descent:
    1. `finiteK_poly_envelope_int`: For all y >= 0 (cleared-denominator Int y_num / y_den),
       (1 - y^4)^2 >= 1 - (10181 / 10000) * y, proved via the exact polynomial
       identity 3*a^7 + 4*b^7 - 7*b^4*a^3 = (a - b)^2 * P(a, b) at c = 962196 / 1000000.
    2. `finiteK_expectation_collapse`: Weighted expectation collapse over any finite
       preprocessing distribution, reducing H5 + Pr(G_F^c) to the single moment E[X].
    3. `independent_full_restart_amplification` & `finiteK_with_two_restarts`:
       Two independent full restarts with E[X] >= 234/1000 yield single-run success
       >= 22/100 and overall success >= 3916/10000 > 39/100.
    4. `subcore_survives_peeling`: Any finite hypergraph subcore (V_core, E_core) whose
       core edges have support in V_core and whose core vertices have >= 2 distinct
       core-edge incidences survives any finite sequence of singleton-peeling steps.
-/

namespace CurveSmashLean.H5AndDescent

/-! ## 1. Polynomial Envelope for K = 4 (`finiteK_poly_envelope_int`) -/

private def cNum : Int := 962196
private def cDen : Int := 1000000

private theorem cNum_nonneg : 0 ≤ cNum := by decide
private theorem cDen_pos : 0 < cDen := by decide

private theorem c_lb_check : 3 * 20000 * cDen ^ 4 ≤ 7 * 10000 * cNum ^ 4 := by decide
private theorem c_ub_check : 4 * 10000 * cNum ^ 7 ≤ 3 * 10181 * cDen ^ 7 := by decide

private def polyP (a b : Int) : Int :=
  3 * a ^ 5 + 6 * b * a ^ 4 + 9 * b ^ 2 * a ^ 3 +
  12 * b ^ 3 * a ^ 2 + 8 * b ^ 4 * a + 4 * b ^ 5

private theorem polyP_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ polyP a b := by
  unfold polyP
  have ha2 : 0 ≤ a ^ 2 := Int.pow_nonneg ha
  have ha3 : 0 ≤ a ^ 3 := Int.pow_nonneg ha
  have ha4 : 0 ≤ a ^ 4 := Int.pow_nonneg ha
  have ha5 : 0 ≤ a ^ 5 := Int.pow_nonneg ha
  have hb2 : 0 ≤ b ^ 2 := Int.pow_nonneg hb
  have hb3 : 0 ≤ b ^ 3 := Int.pow_nonneg hb
  have hb4 : 0 ≤ b ^ 4 := Int.pow_nonneg hb
  have hb5 : 0 ≤ b ^ 5 := Int.pow_nonneg hb
  have t1 : 0 ≤ 3 * a ^ 5 := Int.mul_nonneg (by decide) ha5
  have t2 : 0 ≤ 6 * b * a ^ 4 := Int.mul_nonneg (Int.mul_nonneg (by decide) hb) ha4
  have t3 : 0 ≤ 9 * b ^ 2 * a ^ 3 := Int.mul_nonneg (Int.mul_nonneg (by decide) hb2) ha3
  have t4 : 0 ≤ 12 * b ^ 3 * a ^ 2 := Int.mul_nonneg (Int.mul_nonneg (by decide) hb3) ha2
  have t5 : 0 ≤ 8 * b ^ 4 * a := Int.mul_nonneg (Int.mul_nonneg (by decide) hb4) ha
  have t6 : 0 ≤ 4 * b ^ 5 := Int.mul_nonneg (by decide) hb5
  omega

private theorem amgm_7_poly (a b : Int) :
    3 * a ^ 7 + 4 * b ^ 7 - 7 * b ^ 4 * a ^ 3 = (a - b) ^ 2 * polyP a b := by
  unfold polyP
  grind

private theorem int_sq_nonneg (z : Int) : 0 ≤ z ^ 2 := by
  have h : z ^ 2 = z * z := by grind
  rw [h]
  by_cases hz : 0 ≤ z
  · exact Int.mul_nonneg hz hz
  · have hnz : 0 ≤ -z := by omega
    have hneg : z * z = (-z) * (-z) := by grind
    rw [hneg]
    exact Int.mul_nonneg hnz hnz

theorem finiteK_core_ineq {y_num y_den : Int} (hy : 0 ≤ y_num) (hd : 0 < y_den) :
    20000 * y_num ^ 3 * y_den ^ 4 ≤ 10000 * y_num ^ 7 + 10181 * y_den ^ 7 := by
  have ha : 0 ≤ y_num * cDen := Int.mul_nonneg hy (Int.le_of_lt cDen_pos)
  have hb : 0 ≤ cNum * y_den := Int.mul_nonneg cNum_nonneg (Int.le_of_lt hd)
  have hpoly : 0 ≤ (y_num * cDen - cNum * y_den) ^ 2 * polyP (y_num * cDen) (cNum * y_den) :=
    Int.mul_nonneg (int_sq_nonneg _) (polyP_nonneg ha hb)
  have hamgm : 7 * (cNum * y_den) ^ 4 * (y_num * cDen) ^ 3 ≤
      3 * (y_num * cDen) ^ 7 + 4 * (cNum * y_den) ^ 7 := by
    have h := amgm_7_poly (y_num * cDen) (cNum * y_den)
    omega
  have h1 : 3 * 20000 * cDen ^ 4 * (y_num ^ 3 * y_den ^ 4) ≤
      7 * 10000 * cNum ^ 4 * (y_num ^ 3 * y_den ^ 4) :=
    Int.mul_le_mul_of_nonneg_right c_lb_check
      (Int.mul_nonneg (Int.pow_nonneg hy) (Int.pow_nonneg (Int.le_of_lt hd)))
  have h2 : 4 * 10000 * cNum ^ 7 * y_den ^ 7 ≤ 3 * 10181 * cDen ^ 7 * y_den ^ 7 :=
    Int.mul_le_mul_of_nonneg_right c_ub_check (Int.pow_nonneg (Int.le_of_lt hd))
  have hc7_pos : 0 < 3 * cDen ^ 7 := by
    have : 0 < cDen ^ 7 := Int.pow_pos cDen_pos
    omega
  -- Clear cDen^7 = cDen^4 * cDen^3:
  -- Multiply hamgm by 10000:
  have h3 : 7 * 10000 * cNum ^ 4 * (y_num ^ 3 * y_den ^ 4) * cDen ^ 3 ≤
      3 * 10000 * y_num ^ 7 * cDen ^ 7 + 4 * 10000 * cNum ^ 7 * y_den ^ 7 := by
    have hpow : (cNum * y_den) ^ 4 * (y_num * cDen) ^ 3 = cNum ^ 4 * (y_num ^ 3 * y_den ^ 4) * cDen ^ 3 := by grind
    have hpow1 : (y_num * cDen) ^ 7 = y_num ^ 7 * cDen ^ 7 := by grind
    have hpow2 : (cNum * y_den) ^ 7 = cNum ^ 7 * y_den ^ 7 := by grind
    have hm : 10000 * (7 * (cNum * y_den) ^ 4 * (y_num * cDen) ^ 3) ≤
        10000 * (3 * (y_num * cDen) ^ 7 + 4 * (cNum * y_den) ^ 7) :=
      Int.mul_le_mul_of_nonneg_left hamgm (by decide)
    grind
  have h4 : 3 * 20000 * cDen ^ 7 * (y_num ^ 3 * y_den ^ 4) ≤
      7 * 10000 * cNum ^ 4 * (y_num ^ 3 * y_den ^ 4) * cDen ^ 3 := by
    have hm := Int.mul_le_mul_of_nonneg_right h1 (Int.pow_nonneg (Int.le_of_lt cDen_pos) (m := 3))
    grind
  have h5 : (3 * cDen ^ 7) * (20000 * y_num ^ 3 * y_den ^ 4) ≤
      (3 * cDen ^ 7) * (10000 * y_num ^ 7 + 10181 * y_den ^ 7) := by
    grind
  exact Int.le_of_mul_le_mul_left h5 hc7_pos

theorem finiteK_poly_envelope_int {y_num y_den : Int} (hy : 0 ≤ y_num) (hd : 0 < y_den) :
    (10000 * y_den - 10181 * y_num) * y_den ^ 7 ≤ 10000 * (y_den ^ 4 - y_num ^ 4) ^ 2 := by
  have hcore := finiteK_core_ineq hy hd
  have hmul : 0 ≤ y_num * (10000 * y_num ^ 7 + 10181 * y_den ^ 7 - 20000 * y_num ^ 3 * y_den ^ 4) :=
    Int.mul_nonneg hy (by omega)
  grind

/-! ## 2. Weighted Expectation Collapse (`finiteK_expectation_collapse`) -/

def weightedSuccessSum (D_x : Int) : List (Int × Int) → Int
  | [] => 0
  | (w, x) :: rest => w * (D_x ^ 4 - (D_x - x) ^ 4) ^ 2 + weightedSuccessSum D_x rest

def weightedXSum : List (Int × Int) → Int
  | [] => 0
  | (w, x) :: rest => w * x + weightedXSum rest

def weightTotal : List (Int × Int) → Int
  | [] => 0
  | (w, _) :: rest => w + weightTotal rest

def validStates (D_x : Int) : List (Int × Int) → Prop
  | [] => True
  | (w, x) :: rest => 0 ≤ w ∧ 0 ≤ x ∧ x ≤ D_x ∧ validStates D_x rest

theorem weightTotal_nonneg {D_x : Int} :
    ∀ ss, validStates D_x ss → 0 ≤ weightTotal ss
  | [], _ => Int.le_refl 0
  | (_, _) :: rest, ⟨hw, _, _, hrest⟩ =>
      Int.add_nonneg hw (weightTotal_nonneg rest hrest)

theorem weightedXSum_le {D_x : Int} :
    ∀ ss, validStates D_x ss → weightedXSum ss ≤ weightTotal ss * D_x
  | [], _ => by simp [weightedXSum, weightTotal]
  | (w, x) :: rest, ⟨hw, _, hxD, hrest⟩ => by
      have h1 : w * x ≤ w * D_x := Int.mul_le_mul_of_nonneg_left hxD hw
      have h2 := weightedXSum_le rest hrest
      simp only [weightedXSum, weightTotal]
      grind

theorem weightedSuccessSum_le {D_x : Int} (hD : 0 < D_x) :
    ∀ ss, validStates D_x ss → weightedSuccessSum D_x ss ≤ weightTotal ss * D_x ^ 8
  | [], _ => by simp [weightedSuccessSum, weightTotal]
  | (w, x) :: rest, ⟨hw, hx0, hxD, hrest⟩ => by
      have hsub1 : 0 ≤ D_x - x := by omega
      have hsub2 : D_x - x ≤ D_x := by omega
      have hpow : (D_x - x) ^ 4 ≤ D_x ^ 4 := by
        have h2a : (D_x - x) ^ 2 = (D_x - x) * (D_x - x) := by grind
        have h2b : D_x ^ 2 = D_x * D_x := by grind
        have h2 : (D_x - x) ^ 2 ≤ D_x ^ 2 := by
          rw [h2a, h2b]
          exact Int.mul_le_mul hsub2 hsub2 hsub1 (Int.le_of_lt hD)
        have h4a : (D_x - x) ^ 4 = (D_x - x) ^ 2 * (D_x - x) ^ 2 := by grind
        have h4b : D_x ^ 4 = D_x ^ 2 * D_x ^ 2 := by grind
        rw [h4a, h4b]
        exact Int.mul_le_mul h2 h2 (Int.pow_nonneg hsub1) (Int.pow_nonneg (Int.le_of_lt hD))
      have hpos : 0 ≤ D_x ^ 4 - (D_x - x) ^ 4 := by omega
      have hle : D_x ^ 4 - (D_x - x) ^ 4 ≤ D_x ^ 4 := by
        have : 0 ≤ (D_x - x) ^ 4 := Int.pow_nonneg hsub1
        omega
      have hsq : (D_x ^ 4 - (D_x - x) ^ 4) ^ 2 ≤ D_x ^ 8 := by
        have hm := Int.mul_le_mul hle hle hpos (Int.pow_nonneg (Int.le_of_lt hD))
        grind
      have hterm : w * (D_x ^ 4 - (D_x - x) ^ 4) ^ 2 ≤ w * D_x ^ 8 :=
        Int.mul_le_mul_of_nonneg_left hsq hw
      have hrec := weightedSuccessSum_le hD rest hrest
      simp only [weightedSuccessSum, weightTotal]
      grind

theorem finiteK_expectation_collapse {D_x : Int} (hD : 0 < D_x) :
    ∀ ss, validStates D_x ss →
      10000 * weightTotal ss * D_x ^ 8 - 10181 * D_x ^ 7 * (weightTotal ss * D_x - weightedXSum ss) ≤
        10000 * weightedSuccessSum D_x ss
  | [], _ => by simp [weightTotal, weightedXSum, weightedSuccessSum]
  | (w, x) :: rest, ⟨hw, _, hxD, hrest⟩ => by
      have hy : 0 ≤ D_x - x := by omega
      have henv := finiteK_poly_envelope_int hy hD
      have hterm : w * ((10000 * D_x - 10181 * (D_x - x)) * D_x ^ 7) ≤
          w * (10000 * (D_x ^ 4 - (D_x - x) ^ 4) ^ 2) :=
        Int.mul_le_mul_of_nonneg_left henv hw
      have hrec := finiteK_expectation_collapse hD rest hrest
      simp only [weightTotal, weightedXSum, weightedSuccessSum]
      grind

/-! ## 3. Independent Full Restarts (`independent_full_restart_amplification`) -/

theorem independent_full_restart_amplification {p_num p_den : Int}
    (_hp0 : 0 ≤ p_num) (hp1 : p_num ≤ p_den) (hd : 0 < p_den)
    (hlb : 22 * p_den ≤ 100 * p_num) :
    3916 * p_den ^ 2 ≤ 10000 * (p_den ^ 2 - (p_den - p_num) ^ 2) := by
  have h1 : 100 * (p_den - p_num) ≤ 78 * p_den := by omega
  have h2 : 0 ≤ 100 * (p_den - p_num) := Int.mul_nonneg (by decide) (by omega)
  have hsq : (100 * (p_den - p_num)) ^ 2 ≤ (78 * p_den) ^ 2 := by
    have ha : (100 * (p_den - p_num)) ^ 2 = (100 * (p_den - p_num)) * (100 * (p_den - p_num)) := by grind
    have hb : (78 * p_den) ^ 2 = (78 * p_den) * (78 * p_den) := by grind
    rw [ha, hb]
    exact Int.mul_le_mul h1 h1 h2 (Int.mul_nonneg (by decide) (Int.le_of_lt hd))
  grind

theorem finiteK_with_two_restarts {D_x : Int} (hD : 0 < D_x) (ss : List (Int × Int))
    (hval : validStates D_x ss) (hwt : 0 < weightTotal ss)
    (hex : 234 * weightTotal ss * D_x ≤ 1000 * weightedXSum ss) :
    let p_num := weightedSuccessSum D_x ss
    let p_den := weightTotal ss * D_x ^ 8
    3900 * p_den ^ 2 < 10000 * (p_den ^ 2 - (p_den - p_num) ^ 2) := by
  intro p_num p_den
  have hD8 : 0 < D_x ^ 8 := Int.pow_pos hD
  have hden_pos : 0 < p_den := Int.mul_pos hwt hD8
  have hcol := finiteK_expectation_collapse hD ss hval
  have h100 : 22 * p_den ≤ 100 * p_num := by
    have hD7 : 0 ≤ D_x ^ 7 := Int.pow_nonneg (Int.le_of_lt hD)
    have hm : 10181 * D_x ^ 7 * (1000 * (weightTotal ss * D_x - weightedXSum ss)) ≤
        10181 * D_x ^ 7 * (766 * weightTotal ss * D_x) := by
      apply Int.mul_le_mul_of_nonneg_left _ (Int.mul_nonneg (by decide) hD7)
      grind
    have hD8_eq : D_x ^ 7 * D_x = D_x ^ 8 := by grind
    grind
  have hp0 : 0 ≤ p_num := by omega
  have hp1 : p_num ≤ p_den := weightedSuccessSum_le hD ss hval
  have hamp := independent_full_restart_amplification hp0 hp1 hden_pos h100
  have hpden2 : 0 < p_den ^ 2 := Int.pow_pos hden_pos
  omega

/-! ## 4. Deterministic Subcore Survival (`subcore_survives_peeling`) -/

structure HEdge where
  id : Nat
  verts : List Nat
  deriving Repr

def hasVert (v : Nat) (e : HEdge) : Bool := e.verts.contains v

def activeDeg (edges : List HEdge) (v : Nat) : Nat :=
  (edges.filter (hasVert v)).length

def peelStep (edges : List HEdge) (v : Nat) : List HEdge :=
  edges.filter (fun e => !hasVert v e)

def peelSeq (edges : List HEdge) : List Nat → List HEdge
  | [] => edges
  | v :: vs => peelSeq (peelStep edges v) vs

def CoreInv (vCore eCore : Nat → Bool) (edges : List HEdge) : Prop :=
  (∀ e ∈ edges, eCore e.id = true → ∀ v ∈ e.verts, vCore v = true) ∧
  (∀ v, vCore v = true → 2 ≤ (edges.filter (fun e => eCore e.id && hasVert v e)).length)

private theorem length_filter_le {α : Type} (p q : α → Bool) :
    ∀ xs : List α, (∀ x ∈ xs, p x = true → q x = true) →
      (xs.filter p).length ≤ (xs.filter q).length
  | [], _ => Nat.le_refl 0
  | x :: xs, hpq => by
      have hrec := length_filter_le p q xs (fun y hy => hpq y (List.mem_cons_of_mem x hy))
      simp only [List.filter_cons]
      cases hp : p x <;> cases hq : q x
      · exact hrec
      · exact Nat.le_succ_of_le hrec
      · exfalso
        have := hpq x List.mem_cons_self hp
        rw [hq] at this
        contradiction
      · exact Nat.succ_le_succ hrec

private theorem core_not_peeled {vCore eCore : Nat → Bool} {edges : List HEdge}
    (hinv : CoreInv vCore eCore edges) {v : Nat} (hdeg : activeDeg edges v ≤ 1) :
    vCore v = false := by
  by_cases hv : vCore v = true
  · have h2 := hinv.2 v hv
    have hle : (edges.filter (fun e => eCore e.id && hasVert v e)).length ≤
        (edges.filter (hasVert v)).length := by
      apply length_filter_le
      intro e _ h
      simp only [Bool.and_eq_true] at h
      exact h.2
    unfold activeDeg at hdeg
    omega
  · cases hvc : vCore v
    · rfl
    · exact absurd hvc hv

theorem subcore_step_preserves {vCore eCore : Nat → Bool} {edges : List HEdge}
    (hinv : CoreInv vCore eCore edges) {v_peel : Nat} (hdeg : activeDeg edges v_peel ≤ 1) :
    CoreInv vCore eCore (peelStep edges v_peel) ∧
    (∀ e ∈ edges, eCore e.id = true → e ∈ peelStep edges v_peel) := by
  have hnp : vCore v_peel = false := core_not_peeled hinv hdeg
  have hkeep : ∀ e ∈ edges, eCore e.id = true → hasVert v_peel e = false := by
    intro e he hec
    by_cases hv : hasVert v_peel e = true
    · unfold hasVert at hv
      rw [List.contains_iff_mem] at hv
      have hvc := hinv.1 e he hec v_peel hv
      rw [hnp] at hvc
      contradiction
    · cases h : hasVert v_peel e
      · rfl
      · exact absurd h hv
  constructor
  · constructor
    · intro e he hec v hv
      simp only [peelStep, List.mem_filter] at he
      exact hinv.1 e he.1 hec v hv
    · intro v hv
      have h2 := hinv.2 v hv
      have hle : (edges.filter (fun e => eCore e.id && hasVert v e)).length ≤
          ((peelStep edges v_peel).filter (fun e => eCore e.id && hasVert v e)).length := by
        unfold peelStep
        rw [List.filter_filter]
        apply length_filter_le
        intro e he h
        simp only [Bool.and_eq_true] at h ⊢
        refine ⟨⟨h.1, h.2⟩, ?_⟩
        rw [Bool.not_eq_true']
        exact hkeep e he h.1
      omega
  · intro e he hec
    simp only [peelStep, List.mem_filter]
    refine ⟨he, ?_⟩
    rw [Bool.not_eq_true']
    exact hkeep e he hec

theorem subcore_survives_peeling {vCore eCore : Nat → Bool} :
    ∀ (peels : List Nat) (edges : List HEdge),
      CoreInv vCore eCore edges →
      (∀ (i : Nat) (hi : i < peels.length),
        activeDeg (peelSeq edges (peels.take i)) (peels[i]'hi) ≤ 1) →
      CoreInv vCore eCore (peelSeq edges peels) ∧
      (∀ e ∈ edges, eCore e.id = true → e ∈ peelSeq edges peels)
  | [], edges, hinv, _ => ⟨hinv, fun _ he _ => he⟩
  | v :: vs, edges, hinv, hvalid => by
      have h0 : activeDeg edges v ≤ 1 := by
        have hv := hvalid 0 (Nat.zero_lt_succ vs.length)
        simpa [peelSeq] using hv
      have hstep := subcore_step_preserves hinv h0
      have hvalid_tail : ∀ (i : Nat) (hi : i < vs.length),
          activeDeg (peelSeq (peelStep edges v) (vs.take i)) (vs[i]'hi) ≤ 1 := by
        intro i hi
        have hv := hvalid (i + 1) (Nat.succ_lt_succ hi)
        simpa [peelSeq, List.take_succ_cons] using hv
      have hrec := subcore_survives_peeling vs (peelStep edges v) hstep.1 hvalid_tail
      exact ⟨hrec.1, fun e he hec => hrec.2 e (hstep.2 e he hec) hec⟩

end CurveSmashLean.H5AndDescent
