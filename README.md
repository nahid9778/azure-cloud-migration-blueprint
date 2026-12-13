# Azure Cloud Migration & Enterprise Architecture Blueprint

[![Migration](https://img.shields.io/badge/Azure_Migration-6R_Blueprint-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://github.com/nahid9778/azure-cloud-migration-blueprint)
[![Cutover](https://img.shields.io/badge/Cutover-RTO_%2F_RPO_Validated-10B981?style=for-the-badge)](https://github.com/nahid9778/azure-cloud-migration-blueprint)

Azure Cloud Migration strategy: **6R decision matrix**, dependency assessment, **wave planning**, HLD/LLD, **pre/during/post-migration checklists**, **cutover & rollback runbooks**, **RTO/RPO planning**, and **PowerShell/Python validation scripts**.

```mermaid
flowchart LR
    ASSESS["1. 6R & Dependency Assessment"] --> WAVE["2. Wave Planning"]
    WAVE --> CUT["3. Cutover & Rollback Runbook"]
    CUT --> VAL["4. RTO/RPO Validation"]
```

## Quick Start
```bash
python3 scripts/validate_cutover.py --host api.example.com
```
