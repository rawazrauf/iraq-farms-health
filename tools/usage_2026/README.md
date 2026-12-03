# Compute used to make the 2025-26 crop map

What Copernicus Data Space Ecosystem (CDSE) recorded for every openEO job that WorldCereal ran for the 2025-26 map of Iraq, read on 3 Dec 2026 with `tools/worldcereal_usage.ipynb`.

- `usage.csv`: one row per job, 431 rows. Every row was read from CDSE's own job record (column `source` = `api`).
- `summarise.py`: prints the tables below from `usage.csv`. Add the map's `sources.json` for the second table: `python summarise.py usage.csv sources.json`. It is in the release zip `crops_2026_20261203_0140.zip` (`crops/releases/`).

## Totals

265 jobs ran (258 finished, 7 failed). Another 166 jobs were created but never started and cost nothing: 163 that the job manager marked `start_failed` (almost all refused by CDSE when the month's credits ran out), 1 marked `skipped`, and 2 created on 7 Nov that are in no tracking file.

| Run | Jobs that ran | Finished | Failed | Credits | CPU-hours | Memory GB-hours | Job hours | Data received (TB) | Input gigapixels | Sentinel-1 gigapixels | Compact GB | Dates (UTC) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `iraq_winter2026` (main) | 177 | 170 | 7 | 38,033 | 5,800 | 26,183 | 520 | 36.6 | 3,663 | 131 | 2.56 | 2026-10-24 – 2026-12-02 |
| `iraq_winter2026_north` | 65 | 65 | 0 | 13,624 | 2,089 | 9,369 | 191 | 12.1 | 1,159 | 50 | 2.19 | 2026-11-17 – 2026-11-21 |
| `iraq_pilot_season_jun` | 4 | 4 | 0 | 820 | 125 | 564 | 11 | 0.7 | 87 | 4 | 0.20 | 2026-11-01 – 2026-11-01 |
| `iraq_winter2026_extra` | 19 | 19 | 0 | 1,189 | 176 | 786 | 17 | 1.9 | 76 | 4 | 0.11 | 2026-12-02 – 2026-12-02 |
| **All** | 265 | 258 | 7 | 53,666 | 8,191 | 36,902 | 739 | 51.3 | 4,985 | 189 | 5.05 | 2026-10-24 – 2026-12-02 |

Split by what each job became, against the map published on 3 Dec 2026 (237 tiles):

| Part | Jobs | Credits | CPU-hours | Data received (TB) | Input gigapixels | Compact GB |
|---|---:|---:|---:|---:|---:|---:|
| Tiles in the published map | 237 | 47,932 | 7,314 | 44.8 | 4,397 | 4.28 |
| Finished, replaced by another run | 21 | 4,542 | 696 | 4.4 | 478 | 0.77 |
| Failed jobs | 7 | 1,192 | 181 | 2.1 | 110 | 0.00 |

- **Replaced:** 17 northern main-run tiles redone by the north run with a later season, 3 main-run tiles taken from the season pilot, and the pilot's southern control tile (Najaf–Kufa), which the map takes from the main run.
- **Failed:** 7 jobs in the main run. Two of them were the Najaf tile `irq_38N_E0400_N3520_40k`, which failed twice (226 and 298 credits; the first time its executors ran out of memory). It finished on its third try, with more memory, for 482 credits. In all, that tile cost 1,006 credits.
- The published tiles cover 301,294 km² of tile area: 263,048 km² in federal Iraq and 38,246 km² in the Kurdistan Region (`processed_km2` in `stats.json`). That area is tile area, not farmland. It works out at about 159 credits and 149 GB of data received per 1,000 km².

Per finished job (median): 219 credits (16–482), 33.8 CPU-hours, 3.0 hours from start to end (longest 5.1), 183 GB received. The largest executor memory reported was 6.8 GB. 26 stage failures and 75 task failures over all jobs were retried inside the jobs and did not fail them.

## What the columns mean

The usage fields are CDSE's, with the unit CDSE gives in brackets.

| Column | Meaning |
|---|---|
| `run`, `batch`, `tile` | Run folder, batch folder and tile, from the run's `job_tracking.csv`. `untracked` = a job in the login's own job list that no tracking file holds. |
| `login` | Which of the two CDSE logins submitted the job: `client` (client credentials: pilot, main batches 01–04, the Najaf re-run, batch_08) or `personal` (north, main batches 05–06, extra). |
| `status` | CDSE's status. `created` = never started. `status_tracking` is the tracking file's own, where `start_failed` = refused (usually 402, not enough credits). |
| `credits` | CDSE's `costs`. Equal to `credits_tracking` for every job. |
| `cpu [cpu-seconds]` | CPU time of all executors |
| `memory [mb-seconds]`, `memory_requested [mb-seconds]` | Memory used, and memory reserved |
| `duration [seconds]` | Start to end of the job |
| `network_received [b]` | Data the job received over the network, as CDSE counts it |
| `input_pixel [mega-pixel]` | Input pixels loaded |
| `orfeo_backscatter_input_pixels [count]` | Sentinel-1 pixels sent through the Orfeo backscatter step |
| `cpu_utilization_ratio [fraction]`, `max_executor_memory [gb]`, `peak_execution_memory [bytes]`, `sar_backscatter_soft_errors [fraction]`, `total_stage_failures [count]`, `total_task_failures [count]` | As reported by CDSE |
| `result_files`, `result_bytes`, `result_note` | The job's result files on CDSE. Sizes are empty: CDSE lists the files without their size, and its file storage did not answer from Colab on 3 Dec. For scale: one 40 km tile's raw result was 145 MB on 17 Nov, against about 60 MB for its compact copy. |
| `compact_bytes` | The 4-band compact copy kept in Drive (`compact/<tile>.tif`), given once per finished tile |

## Checks

- The 163 jobs of the personal login match its CDSE Algorithm Plaza export (`reporting_export_20261202.csv`, 17 Nov – 2 Dec 2026) job by job: same job ids, same credits (32,139 in total) and same durations. The export is not in the repository, because it holds the account's e-mail address.
- The credits of every job equal the credits in its `job_tracking.csv`. The main run's total (38,033) equals the batch tool's status of 2 Dec.

## Not included

- Jobs outside these four run folders, such as the first WorldCereal pilot (Arab Dulaim); the 2021 comparison, which reads the public WorldCereal 2021 map; and the planning, compaction and publishing done in Colab.
- CDSE does not charge refused jobs, so the 166 jobs that never started add nothing. Failed jobs are charged and are included.
