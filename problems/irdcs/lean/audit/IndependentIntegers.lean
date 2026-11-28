import Lean

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def rows : List (Nat × Nat) := [(55, 87), (57, 88), (58, 85), (48, 67), (33, 64), (34, 65), (35, 66), (36, 68), (42, 69), (44, 58), (47, 59), (43, 60), (40, 70), (39, 61), (37, 71), (45, 62), (46, 63), (6, 22), (8, 30), (9, 32), (18, 36), (22, 37), (15, 38), (17, 39), (12, 40), (31, 43), (25, 44), (30, 45), (32, 46), (20, 47), (16, 48), (27, 49), (21, 50), (29, 51), (14, 52), (24, 53), (11, 54), (26, 55), (23, 56), (13, 57), (51, 72), (49, 73), (19, 74), (7, 75), (63, 76), (10, 77), (5, 78), (61, 79), (4, 80), (60, 81), (62, 82), (3, 83), (1, 84), (2, 86), (0, 89)]

def validWitness : Bool :=
  rows.length == 55 &&
  rows.all (fun (a,m) => 0 < m && a < m && m < 146 &&
    2 ≤ ((List.range 146).filter (fun x => x % m == a)).length) &&
  (rows.map Prod.snd).eraseDups.length == rows.length &&
  (List.range 146).all (fun x =>
     (rows.filter (fun (a,m) => x % m == a)).length == 1)

theorem length146_valid : validWitness = true := by decide


def commonDenominator146 : Nat := 718766754945489455304472257065075294400

theorem length146_common_denominator :
    rows.all (fun (_,m) => commonDenominator146 % m == 0) = true := by decide

theorem length146_heft_numerator :
    rows.foldl (fun sum (_,m) => sum + commonDenominator146 / m) 0 =
      709075036128588929423243083899158551385 := by decide

def certificate23 (lower : Bool) (weights penalties : List Nat) (scale target : Nat) : Bool :=
  weights.length == 23 && penalties.length == 23 &&
  (List.range 23).all (fun m => m == 0 ||
    (List.range m).all (fun a =>
      let pts := (List.range 23).filter (fun i => i % m == a)
      let value := pts.foldl (fun sum i => sum + weights[i]!) 0
      pts.length < 2 ||
      if lower then m * value ≤ scale + m * penalties[m]!
      else scale ≤ m * (value + penalties[m]!))) &&
  (if lower then weights.sum == target + penalties.sum else weights.sum + penalties.sum == target)

def wLower23 : List Nat := [2930402, 8424908, 14835164, 22710622, 31501831, 41208791, 50915750, 60622710, 68498168, 74908424, 80402930, 81318681, 80402930, 74908424, 68498168, 60622710, 50915750, 41208791, 31501831, 22710622, 14835164, 8424908, 2930402]

def pLower23 : List Nat := [0, 0, 0, 0, 0, 0, 0, 1465202, 1739927, 427351, 1831502, 1215452, 0, 915751, 0, 0, 0, 0, 0, 0, 0, 0, 0]

theorem certificateLower23 : certificate23 true wLower23 pLower23 1000000000 987642896 = true := by decide

def wUpper23 : List Nat := [362250000189, 398475000000, 442750000077, 498093750000, 586643750154, 830156250231, 741606250077, 996187500000, 907637500539, 985118750154, 966000000042, 996187500000, 966000000042, 985118750154, 907637500539, 996187500000, 741606250077, 830156250231, 586643750154, 498093750000, 442750000077, 398475000000, 362250000189]

def pUpper23 : List Nat := [0, 0, 0, 0, 0, 210306249153, 0, 107524999692, 0, 33206249923, 110687499846, 84524999958, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

theorem certificateUpper23 : certificate23 false wUpper23 pUpper23 15939000000000 16972275001498 = true := by decide
#print axioms length146_valid
#print axioms length146_common_denominator
#print axioms length146_heft_numerator
#print axioms certificateLower23
#print axioms certificateUpper23

theorem length146_reduced_fraction : 709075036128588929423243083899158551385 * 143753350989097891060894451413015058880 = 141815007225717785884648616779831710277 * 718766754945489455304472257065075294400 := by decide
#print axioms length146_reduced_fraction
