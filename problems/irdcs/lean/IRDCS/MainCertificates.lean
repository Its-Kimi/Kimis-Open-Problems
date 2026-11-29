import IRDCS.MainCertificateTail
import IRDCS.MainCertificateRanks2
import IRDCS.MainCertificateRanks3to5
import IRDCS.MainCertificateRanks6to14

namespace IRDCS.Main98
theorem polynomial_row_bound (k j : ℕ) (d s : ℚ)
    (hk : 2≤k) (hd : 0<d) (hlo : 1<((k:ℚ)+1)*d)
    (hhi : ((k:ℚ)-1)*d<1)
    (hs1 : |s|≤1-((k:ℚ)-1)*d) (hs2 : |s|≤((k:ℚ)+1)*d-1)
    (hj : j<40) (hjl : (j:ℚ)/40≤d) (hjh : d<((j:ℚ)+1)/40) :
    mass ((k:ℚ)*d) d (s^2) ≤ C+d*penalty j := by
  by_cases h : 15≤k
  · have hkR : (15:ℚ)≤(k:ℚ) := by exact_mod_cast h
    have hm := mul_le_mul_of_nonneg_right (show (14:ℚ)≤(k:ℚ)-1 by linarith) hd.le
    have ht := tail_bound d ((k:ℚ)*d) s hd.le (by linarith)
      (by linarith) (by linarith) (by linarith)
    exact ht.trans (le_add_of_nonneg_right (mul_nonneg hd.le (penalty_nonneg j)))
  · have hk' : k≤14 := by omega
    interval_cases k
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_2 j d s hd hlo (by simpa only [one_mul] using hhi) (by simpa only [one_mul] using hs1) hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_3 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_4 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_5 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_6 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_7 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_8 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_9 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_10 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_11 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_12 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_13 j d s hd hlo hhi hs1 hs2 hj hjl hjh
    · norm_num at hlo hhi hs1 hs2 ⊢
      exact rank_14 j d s hd hlo hhi hs1 hs2 hj hjl hjh

end IRDCS.Main98
