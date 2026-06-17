# awsummary

AWS tool for inventorying AWS resources with a security-first design — inventory, detect orphaned/under‑used resources, estimate costs, and generate signed reports (CLI + exportable HTML/Markdown). Conçu pour être extensible et démontrer des bonnes pratiques DevSecOps (least‑privilege, OIDC CI, dependency scanning, safe-by-default actions).

---

## Statut du projet (actuel)

| Composant | Statut |
|---|---|
| README.md | Done |
| LICENSE | Done |
| Repository scaffold | Not started |
| CI (GitHub Actions) | Not started |
| IAM policy examples (iam/awsummary-readonly.json) | Not started |
| Core CLI scaffolding (src/awsummary/cli.py, __main__.py) | Not started |
| Inventory modules |  |
| - EC2 | Not started |
| - S3 | Not started |
| - EBS & Snapshots | Not started |
| - RDS | Not started |
| - Lambda | Not started |
| - ELB/ALB | Not started |
| - IAM (users/roles) | Not started |
| - CloudWatch alarms | Not started |
| Audit rules (detectors) |  |
| - Detached EBS volumes | Not started |
| - Orphaned snapshots | Not started |
| - Stopped EC2 > X days | Not started |
| - Public S3 buckets | Not started |
| - Unused IAM principals | Not started |
| Cost estimation engine | Not started |
| Report generator (Markdown/HTML/JSON/CSV) | Not started |
| Report signing (HMAC) & run metadata | Not started |
| Safe-actions wrapper (simulate/force/approval) | Not started |
| Tests (pytest) | Not started |
| Dependency & security scanning (safety / Dependabot) | Not started |
| Documentation |  |
| - docs/security.md | Not started |
| - CONTRIBUTING.md | Not started |
| - examples/report-sample.md | Not started |
| Web UI (static) / GitHub Pages | Not started |
| Example data / sample reports | Not started |

---

## Priorités recommandées (prochaines 6 tâches)

1. Créer le scaffold du repo (pyproject.toml, structure src, CLI minimal).
2. Ajouter iam/awsummary-readonly.json (policy minimale read-only).
3. Implémenter modules d’inventory EC2 et S3 (MVP).
4. Implémenter générateur de rapport Markdown incluant les métadonnées d’exécution.
5. Ajouter tests unitaires pour inventory et report.
6. Ajouter workflow GitHub Actions démontrant OIDC (lint + tests + artifact).

---

## Quickstart (local, zéro coût)

1. Prérequis
   - Python 3.10+
   - AWS CLI configuré (profile ou SSO)
   - Git

2. Cloner et créer une branche
