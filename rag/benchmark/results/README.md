# Ölçüm kayıtları

| Dosya | Ne |
|---|---|
| `run_baseline.log`, `report_suite1_baseline.*`, `score_suite1_baseline.md` | İlk sürüm, suite1 (başlangıç: %45) |
| `run_suite3_heldout.log` | suite3 ilk görüş (hold-out) |
| `run_suite4_heldout.log` | suite4 ilk görüş (hold-out) |
| `run_suite5_heldout.log` | suite5 ilk görüş (hold-out) |
| `run_suite6_heldout.log`, `report_suite6_heldout.json` | suite6 ilk görüş (hold-out) |
| `run_all_v9.log`, `report_all_v9.json`, `score_all_v9.md`, `report_suiteN_v9.json` | Son sürüm, suite1–5 hepsi birlikte |

Var olan bir raporu yeniden puanlamak için (Ollama gerekmez):

```bash
python benchmark/evaluate.py --suite suite4 --report benchmark/results/report_suite4_v9.json
```
