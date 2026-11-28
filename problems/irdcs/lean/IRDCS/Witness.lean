import IRDCS.Basic

/-! A concrete, independently reproducible finite IRDCS. -/
namespace IRDCS

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def witness146 : Finset Row := {
  ⟨55, 87⟩,
  ⟨57, 88⟩,
  ⟨58, 85⟩,
  ⟨48, 67⟩,
  ⟨33, 64⟩,
  ⟨34, 65⟩,
  ⟨35, 66⟩,
  ⟨36, 68⟩,
  ⟨42, 69⟩,
  ⟨44, 58⟩,
  ⟨47, 59⟩,
  ⟨43, 60⟩,
  ⟨40, 70⟩,
  ⟨39, 61⟩,
  ⟨37, 71⟩,
  ⟨45, 62⟩,
  ⟨46, 63⟩,
  ⟨6, 22⟩,
  ⟨8, 30⟩,
  ⟨9, 32⟩,
  ⟨18, 36⟩,
  ⟨22, 37⟩,
  ⟨15, 38⟩,
  ⟨17, 39⟩,
  ⟨12, 40⟩,
  ⟨31, 43⟩,
  ⟨25, 44⟩,
  ⟨30, 45⟩,
  ⟨32, 46⟩,
  ⟨20, 47⟩,
  ⟨16, 48⟩,
  ⟨27, 49⟩,
  ⟨21, 50⟩,
  ⟨29, 51⟩,
  ⟨14, 52⟩,
  ⟨24, 53⟩,
  ⟨11, 54⟩,
  ⟨26, 55⟩,
  ⟨23, 56⟩,
  ⟨13, 57⟩,
  ⟨51, 72⟩,
  ⟨49, 73⟩,
  ⟨19, 74⟩,
  ⟨7, 75⟩,
  ⟨63, 76⟩,
  ⟨10, 77⟩,
  ⟨5, 78⟩,
  ⟨61, 79⟩,
  ⟨4, 80⟩,
  ⟨60, 81⟩,
  ⟨62, 82⟩,
  ⟨3, 83⟩,
  ⟨1, 84⟩,
  ⟨2, 86⟩,
  ⟨0, 89⟩}

/-- Entire finite cover and distinct moduli, checked by kernel reduction. -/
theorem witness146_valid : Valid 146 2 witness146 := by
  decide +kernel

theorem witness146_heft : heft witness146 = (141815007225717785884648616779831710277 : ℚ) / 143753350989097891060894451413015058880 := by
  decide +kernel

theorem exists_cover : MinHitsExist 2 := ⟨146, witness146, witness146_valid⟩

theorem witness146_below_987 : heft witness146 < (987 / 1000 : ℚ) := by
  rw [witness146_heft]
  norm_num

end IRDCS
