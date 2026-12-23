# Anomaly-Detection-Reproductions

Index of independent **reproductions** of published few-shot and zero-shot industrial anomaly detection methods. None of these repositories is an official implementation; each one links the authors' paper and code and lists every deviation. All credit for the methods goes to their authors.

## Results (paper / reproduced)
One headline setting per method, in %. All other settings, metrics, seeds, gaps and commands are in the linked repository.

<!-- RESULTS -->
| Method | Venue | Setting | MVTec AD image AUROC | MVTec AD pixel AUROC | VisA image AUROC | VisA pixel AUROC | Status |
|---|---|---|---|---|---|---|---|
| [AdaptCLIP](https://github.com/hammadhaideer/AdaptCLIP-Reproduced) (reproduced) | AAAI 2026 | 1-shot | 94.5 / 94.53 | - | 90.5 / 90.53 | - | complete |
| [AF-CLIP](https://github.com/hammadhaideer/AFCLIP-Reproduced) (reproduced) | ACM MM 2025 | 0-shot | 92.9 / 92.92 | 92.3 / 92.34 | 88.5 / 88.48 | 96.2 / 96.25 | complete |
| [RareCLIP](https://github.com/hammadhaideer/RareCLIP-Reproduced) (reproduced) | ICCV 2025 | 0-shot | 98.2 / 98.18 | 97.7 / 97.7 | 94.4 / 94.39 | 98.8 / 98.79 | complete |
| [Bayes-PFL](https://github.com/hammadhaideer/BayesPFL-Reproduced) (reproduced) | CVPR 2025 | 0-shot | 92.3 / 92.28 | 91.8 / 91.90 | 87.0 / 87.17 | 95.6 / 95.93 | complete |
| [INP-Former](https://github.com/hammadhaideer/INPFormer-Reproduced) (reproduced) | CVPR 2025 | 4-shot | 97.6 / 97.59 | 97.0 / 96.99 | 96.4 / 96.35 | 97.7 / 97.79 | complete |
| [UniVAD](https://github.com/hammadhaideer/UniVAD-Reproduced) (reproduced) | CVPR 2025 | 1-shot | 97.8 / 97.56 | 96.5 / 96.2 | 93.5 / 92.55 | 98.2 / 98.0 | complete; VisA image AUROC 0.95 below the paper |
| [AnomalyDINO](https://github.com/hammadhaideer/AnomalyDINO-Reproduced) (reproduced) | WACV 2025 | 1-shot, 448 px | 96.5 / 96.52 | 96.3 / 96.26 | 85.6 / 85.65 | 97.5 / 97.38 | 6 of 12 settings finished |
| [MuSc](https://github.com/hammadhaideer/MuSc-Reproduced) (reproduction in progress) | ICLR 2024 | 0-shot | - | - | - | - | code and tests ready, results open |
<!-- /RESULTS -->

`-` means that no finished run or no such value exists; nothing is estimated. Rows use different protocols (shots, resolution, training data) and must not be read as a ranking.

Not started yet: AnomalyCLIP (ICLR 2024), AdaCLIP (ECCV 2024), InCTRL (CVPR 2024).

## Common evaluation interface
Every repository has the same entry point, which runs the official inference code with frozen official weights on any image folder:
```
python eval_protocol.py --ref_dir <K normal images> --query_dir <query images> --out_dir <out> \
    --category <name> --shots K --seed S --device cuda:0 --img_size <native size>
```
It writes `scores.csv` (filename, image_score; higher = more anomalous), `maps/<stem>.npy` and `run_info.json`. "Tested" means that the smoke and determinism tests passed; the log is in `logs/` of each repository.

<!-- ENTRY -->
| Method | Venue | Repository | Entry point tested | Pixel maps | NOT_RUN reason |
|---|---|---|---|---|---|
| AdaptCLIP | AAAI 2026 | [AdaptCLIP-Reproduced](https://github.com/hammadhaideer/AdaptCLIP-Reproduced) | yes | yes | - |
| AF-CLIP | ACM MM 2025 | [AFCLIP-Reproduced](https://github.com/hammadhaideer/AFCLIP-Reproduced) | yes | yes | - |
| RareCLIP | ICCV 2025 | [RareCLIP-Reproduced](https://github.com/hammadhaideer/RareCLIP-Reproduced) | yes | yes | - |
| Bayes-PFL | CVPR 2025 | [BayesPFL-Reproduced](https://github.com/hammadhaideer/BayesPFL-Reproduced) | yes | yes | - |
| INP-Former | CVPR 2025 | [INPFormer-Reproduced](https://github.com/hammadhaideer/INPFormer-Reproduced) | yes | yes | - |
| UniVAD | CVPR 2025 | [UniVAD-Reproduced](https://github.com/hammadhaideer/UniVAD-Reproduced) | yes | yes | - |
| AnomalyDINO | WACV 2025 | [AnomalyDINO-Reproduced](https://github.com/hammadhaideer/AnomalyDINO-Reproduced) | yes | yes | - |
| MuSc | ICLR 2024 | [MuSc-Reproduced](https://github.com/hammadhaideer/MuSc-Reproduced) | yes | yes | - |
<!-- /ENTRY -->

## How the reproductions are made
- The authors' official code is used at a recorded commit and is not edited; additions are in `reproduction/`. Where the official code has no licence, it is not redistributed but fetched by a script.
- Checkpoints are the authors' released ones, recorded with SHA-256.
- Each method's own protocol is followed. Nothing is tuned on test data.
- Differences from the paper are reported, including unexplained ones.

## Rebuild this page
`python build_index.py <folder with the cloned repositories>` rebuilds [results.csv](results.csv) and both tables from the results of the repositories.

## Licence
MIT for the content of this index. Each linked repository states its own licence.
