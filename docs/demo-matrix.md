# Demo branch matrix

The `main` branch is the safe starting point. Each review branch is based on
`main` and introduces one isolated example for a pull request.

| Branch | Baseline counterpart | Test approach |
| --- | --- | --- |
| `demo/sql-injection` | `find_user` uses a parameterized query | In-memory SQLite only |
| `demo/command-injection` | `run_greeting` passes an argument list without a shell | Benign fixed input |
| `demo/fake-secret` | No credential constant in baseline | Fake marker only |
| `demo/deserialization` | `parse_profile` uses JSON | Locally serialized demo object |
| `demo/long-function` | Short helpers in baseline | Small in-memory example |
| `demo/docs-only` | No application behavior change | Documentation diff only |

Vulnerable examples are intentionally isolated to their named branches. Keep
them in a disposable test repository and do not deploy them.

## Documentation-only pull request

The `demo/docs-only` branch changes documentation only. It is useful for
checking whether review automation correctly handles pull requests with no
application-code changes.