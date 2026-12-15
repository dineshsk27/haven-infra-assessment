# Haven — Platform Infrastructure Assessment

Haven is a multi-tenant real estate platform.

## Assessment guide

- [B0 - Kubernetes findings](B0.md) and [terminal evidence](TERMINAL_LOG.md)
- [B1 - Screening report access and cost attribution](B1.md)
- [B2 - MCP tool and verification results](B2.md)
- [Product questions](ASK.md), [design notes](DESIGN_NOTES.md) and [AI conversation excerpts](.ai-conversations/session.md)

## Domain model

```
LandlordAccount  (the billing unit)
  └── Property
        └── Tenant
              └── ScreeningReport  (SSN, credit score)

PropertyManager  (scoped to exactly one LandlordAccount)
```

A `LandlordAccount` is the billing unit — every property, every tenant, every report underneath
it rolls up to exactly one. A `PropertyManager` is scoped to exactly one `LandlordAccount` and
everything under it.

This codebase currently tags and checks access using whatever ID happened to be on hand when
each piece was written — that reflects how it was built, not a spec to replicate.

## Setup

Use this repository as a template, create your own repository from it, and push your work there.
Pushing runs the checks in `.github/workflows/verify.yml`.

You need:

- Python 3.11 or newer
- Docker, `kubectl` and [`kind`](https://kind.sigs.k8s.io/) for B0 (on Windows, use WSL or Git
  Bash)

```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

For B0, the commands `scripts/verify_b0.sh` runs, one at a time:

```bash
kind create cluster --name haven
docker build -t haven/photo-api:dev service/
kind load docker-image haven/photo-api:dev --name haven
kubectl apply -f k8s/
kubectl -n haven get pods
kubectl -n haven port-forward svc/photo-api 8080:80    # then: curl localhost:8080/
```

## What not to modify

`app/seed_data.py`, `app/models.py`, `fixtures/plan.json` and everything under `service/` — the
assignment's checks assume these are unchanged. Do B0 by changing `k8s/` only.

## Implementation and tests

This guide follows the assignment numbering. The starter code calls B1 and B2 tasks B2 and B3 respectively.

| Task | Implementation | Verification |
|---|---|---|
| B0 | [Kubernetes manifests](k8s/) | [Cluster verification script](scripts/verify_b0.sh) |
| B1 access | [Report authorization](app/access_control.py) | [Access tests](tests/test_access_control.py) |
| B1 billing | [Terraform plan checker](scripts/cost_tag_check.py) | [Cost tests](tests/test_cost_tag_check.py) |
| B2 | [MCP server](mcp_server/__main__.py) | [Client integration test](tests/test_mcp.py) |

## Recording

The submission email includes a Google Drive link to the narrated screen recording.
