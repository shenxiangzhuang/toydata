# ToyData conventions

- Keep data structure operations readable and their complexity claims accurate.
- Preserve existing module and class names unless a compatibility change is explicitly requested.
- Keep runtime dependencies empty. Use generics for containers and keep type checks enabled for source, tests, examples and scripts.
- Put regressions in the corresponding structure's test module. Prefer public behavior; inspect nodes when testing structural invariants. Use small examples and bounded property tests.
- Run `just check` before delivery. For focused tests use `just test <path> --no-cov`.
- Use Conventional Commits. Keep unrelated changes out of a change set.
