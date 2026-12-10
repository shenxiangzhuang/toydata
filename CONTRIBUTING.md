# Contributing

Use Python 3.15+, uv 0.13.12 and just. `just setup` installs the locked development environment; `just hooks` installs prek hooks for this checkout.

| Command | Purpose |
| --- | --- |
| `just fmt` | Apply Ruff's safe fixes and formatting |
| `just lint` | File checks, Ruff and whole-project ty checks |
| `just test` | Tests, doctests and the 90% coverage gate |
| `just test tests/test_graph.py --no-cov` | Focused tests |
| `just docs` | Preview the Zensical documentation |
| `just docs-build` | Build documentation in strict mode |
| `just build` | Build wheel and source distribution |
| `just verify-dist` | Verify metadata, contents, sdist rebuild and isolated installation |
| `just check` | Run all release checks |

Keep algorithms readable. Give each data structure's tests its own module, use small counterexamples for bugs, and parameterize common behavior. Use property tests for mutation sequences and invariants. Preserve public import paths unless a documented compatibility change is necessary. Use Conventional Commits, such as `fix(graph): remove incident edges with vertices`.

Run `uv lock --upgrade` deliberately when updating dependencies; commit the resulting `uv.lock`. Hooks and CI use the locked environment. Runtime dependencies remain empty.

## Publishing

1. Update `project.version` in `pyproject.toml` and the changelog, regenerate the lockfile, and run `just check`. Query the installed version with `importlib.metadata.version("toydata")`; `pyproject.toml` is the single version source.
2. Merge the verified change, then publish a GitHub release tagged `v<version>`. The workflow verifies the tag, runs validation and builds the distributions before uploading the validated artifacts.
3. Configure PyPI's Trusted Publisher for this repository, `.github/workflows/release.yml` and the `pypi` GitHub environment. Publishing uses OIDC rather than an API token.

For documentation deployment, select **GitHub Actions** as the repository's Pages source. PRs build documentation without deploying; pushes to `master` deploy the generated artifact. These repository and PyPI settings must be configured by a maintainer before the first deployment. Codecov uploads use the repository's `CODECOV_TOKEN` secret.
