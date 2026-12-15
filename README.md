# ABSLI Fabric Analytics & AI

Reference implementation of an end-to-end Microsoft Fabric solution for life insurance analytics.
**All data is synthetic.** This repository contains no real customer or company records.

## Status
| Phase | Scope | Status |
|---|---|---|
| 0 | Repo setup and architecture | Done |
| 1 | Synthetic data generator | Awaiting approach approval |
| 2 | Ingestion and Bronze | Not started |
| 3 | Silver (PySpark) | Not started |
| 4 | Gold (Warehouse) | Not started |
| 5 | Direct Lake and DAX | Not started |
| 6 | ML, Real-Time Intelligence, Activator | Not started |
| 7 | CI/CD and Task Flow | Not started |

## Layout
| Folder | Contents |
|---|---|
| `docs/` | Architecture, KPI definitions, data dictionary |
| `config/` | Ingestion metadata, DQ rules, environment parameters |
| `data_generator/` | Python generators, event simulator, tests |
| `fabric/` | Git-synced Fabric items |
| `deployment/` | `fabric-cicd` scripts and `parameter.yml` |
| `taskflow/` | Task flow JSON |
| `tests/` | Reconciliation and KPI checks |

## Environments
Dev, Test and Prod workspaces. See `config/environments.yml`.
