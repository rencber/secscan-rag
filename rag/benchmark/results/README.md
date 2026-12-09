# Ölçüm kayıtları

| Dosya | Ne |
|---|---|
| `run_baseline.log`, `report_suite1_baseline.*`, `score_suite1_baseline.md` | İlk sürüm, suite1 (başlangıç: %45) |
| `run_suite3_heldout.log` | suite3 ilk görüş (hold-out) |
| `run_suite4_heldout.log` | suite4 ilk görüş (hold-out) |
| `run_suite5_heldout.log` | suite5 ilk görüş (hold-out) |
| `run_suite6_heldout.log`, `report_suite6_heldout.json` | suite6 ilk görüş (hold-out) |
| `run_all_v9.log`, `report_all_v9.json`, `score_all_v9.md`, `report_suiteN_v9.json` | v9, suite1–5 |
| `run_suite6_kb05.log` | suite6, 05_safe_vs_vulnerable eklendikten sonra (değişim yok: %36) |
| `run_all_v10.log`, `report_all_v10.json`, `score_all_v10.md` | **Son sürüm (v10)**, suite1–5: 106/108 |
| `run_suite6_v10.log`, `report_suite6_v10.json`, `score_suite6_v10.md` | **Son sürüm (v10)**, suite6: 14/14 |

Var olan bir raporu yeniden puanlamak için (Ollama gerekmez):

```bash
python benchmark/evaluate.py --suite suite4 --report benchmark/results/report_suite4_v9.json
```
| `run_suite7_heldout.log`, `report_suite7_heldout.json` | suite7 ilk görüş (kör, hold-out): 8/15 |
| `run_all_v11.log`, `run_suite7_v11.log`, `report_all_v11.json`, `score_all_v11.md` | **Son sürüm (v11)**, 7 set: 137/137 |
| `run_suite8_heldout.log`, `report_suite8_heldout.json` | suite8 ilk görüş (kör, hold-out): 6/15 |
| `run_all_v12.log`, `report_all_v12.json` | **Son sürüm (v12)**, 8 set: 152/152 |
| `run_juliet_v11.log`, `report_juliet_v11.json` | NIST Juliet ilk görüş: 18/39 |
| `run_juliet_v13.log`, `report_juliet_v13.json` | NIST Juliet, v13 kurallarıyla: 23/39, %32 doğruluk |
| `run_all_v13.log`, `report_all_v13.json` | v13, 8 set: 152/152 |
| `run_juliet_v14.log`, `report_juliet_v14.json` | **Son sürüm (v14)**, NIST Juliet: 23/39, %41 doğruluk |
| `run_suite9_heldout.log`, `report_suite9_heldout.json` | suite9 ilk görüş (kör, hold-out): 9/15 |
| `run_all_v15.log`, `report_all_v15.json` | **Son sürüm (v15)**, 9 set: 167/167 |
| `run_juliet_v15.log`, `report_juliet_v15.json` | **Son sürüm (v15)**, NIST Juliet: 23/39, %41 doğruluk |
| `run_suite10_heldout.log`, `report_suite10_heldout.json` | suite10 ilk görüş (kör, hold-out, v15): 9/12 |
| `run_all_v16.log`, `run_suite10_v16.log`, `report_all_v16.json` | **Son sürüm (v16)**, 10 set: 179/179 |
| `run_suite11_heldout.log`, `report_suite11_heldout.json` | suite11 ilk görüş (kör, hold-out, v16): 6/12 |
| `run_s9_s11_v17.log`, `report_all_v17.json` | **Son sürüm (v17)**: 11 set 191/191 (1–8 v16 model ölçümü + statik kontrol, 9–11 v17 model ölçümü) |
| `run_suite12_heldout.log`, `report_suite12_heldout.json` | suite12 ilk görüş (kör, hold-out, v17): 8/12 (teslim zip'inden sonra eklendi) |
| `run_suite12_v18.log`, `report_suite12_v18.json` | v18 (teslimden sonra, zip'te değil): suite12 12/12; 1–11. setlerde statik kontrolde kayıp yok |
| `run_suite13_heldout.log`, `report_suite13_heldout.json` | suite13 ilk görüş (kör, hold-out, v18): 9/12, temiz dosyada 4 yanlış alarm |
| `run_suite13_v19.log`, `report_suite13_v19.json` | v19 (teslimden sonra, zip'te değil): suite13 12/12, temiz dosyada 1 yanlış alarm; 1–12. setlerde statik kontrolde kayıp yok |
| `run_suite14_heldout.log`, `report_suite14_heldout.json` | suite14 ilk görüş (kör, hold-out, v19): 9/12 |
| `run_suite14_v20.log`, `report_suite14_v20.json` | v20 (teslimden sonra, zip'te değil): suite14 yeniden ölçüm; 1–13. setlerde statik kontrolde kayıp yok |
| `run_suite15_heldout.log`, `report_suite15_heldout.json` | suite15 ilk görüş (kör, hold-out, v20): 7/12 |
| `run_suite15_v21.log`, `report_suite15_v21.json` | v21 (teslimden sonra, zip'te değil): suite15 12/12, 4 yanlış alarm; 1–14. setlerde statik kontrolde kayıp yok |
| `run_suite16_heldout.log`, `report_suite16_heldout.json` | suite16 ilk görüş (kör, hold-out, v21): 9/12 |
| `run_suite16_v22.log`, `report_suite16_v22.json` | v22 (teslimden sonra, zip'te değil): suite16 yeniden ölçüm; 1–15. setlerde statik kontrolde kayıp yok |
| `run_s16_s9_s14_v23.log`, `report_s16_s9_s14_v23.json` | v23 (teslimden sonra, zip'te değil): JWT/tutar adayları belirleyici; suite9 15/15, suite14 12/12, suite16 11/12 |
| `run_s16_s8_v24.log`, `report_s16_s8_v24.json` | v24 (teslimden sonra): Scala/Swift/Dart/Groovy/Perl/Lua/Obj-C/VB/F#/Elixir/… uzantıları taranıyor; suite16 12/12, suite8 15/15 |
| `run_suite17_heldout.log`, `report_suite17_heldout.json` | suite17 ilk görüş (kör, hold-out, v24): 9/12 |
| `run_s17_s1_v25.log`, `report_s17_s1_v25.json` | v25 (teslimden sonra): suite17 ve suite1 yeniden ölçüm |
| `run_suite18_heldout.log`, `report_suite18_heldout.json` | suite18 ilk görüş (kör, hold-out, v25): 10/12 |
| `run_suite18_v26.log`, `report_suite18_v26.json` | v26 (teslimden sonra): suite18 yeniden ölçüm; 1–17. setlerde statik kontrolde kayıp yok |
| `run_suite19_heldout.log`, `report_suite19_heldout.json` | suite19 ilk görüş (kör, hold-out, v26): 8/12 |
| `run_suite19_v27.log`, `report_suite19_v27.json` | v27 (teslimden sonra): suite19 yeniden ölçüm; 1–18. setlerde statik kontrolde kayıp yok |
| `run_s19_s14_v28.log`, `report_s19_s14_v28.json` | v28 (teslimden sonra): Sprintf SQL belirleyici; suite19 12/12, suite14 12/12 |
| `run_suite20_heldout.log`, `report_suite20_heldout.json` | suite20 ilk görüş (kör, hold-out, v28): 9/12 |
| `run_suite20_v29.log`, `report_suite20_v29.json` | v29 (teslimden sonra): suite20 yeniden ölçüm; 1–19. setlerde statik kontrolde kayıp yok |
