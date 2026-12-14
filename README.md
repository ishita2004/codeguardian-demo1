# codeguardian-demo

A small Flask repository for exercising GitHub App-based code-security review
workflows. The `main` branch is a functional, safe baseline. Each `demo/*`
branch contains one deliberate review finding and is kept separate from `main`
so it can be opened as an independent pull request.

## Intentional examples

Every vulnerability in the demo branches is intentional and exists only to
exercise review tooling. The baseline does not contain these vulnerabilities.
Examples use local demo data and fake values only; there are no real API keys,
passwords, tokens, Azure credentials, or GitHub private keys. Do not deploy the
vulnerable branches or use them with real data.

| Branch | Review example |
| --- | --- |
| `demo/sql-injection` | Unsafe SQL query construction |
| `demo/command-injection` | Shell command construction from input |
| `demo/fake-secret` | Hard-coded fake credential marker |
| `demo/deserialization` | Unsafe pickle deserialization |
| `demo/long-function` | Deliberately long function/code smell |
| `demo/docs-only` | Documentation-only change |

## Run locally

Python 3.9 or newer is recommended.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app app:create_app run
```

The app listens on Flask's local development address by default. Run tests with:

```powershell
python -m pytest
```

## GitHub App review setup

Install and configure your GitHub App in a separate test repository, then open
pull requests from each `demo/*` branch. Grant only the permissions needed by
your review system, such as Checks and Pull requests. This repository does not
include App credentials or private keys; configure those outside the repository
using your platform's secret store.