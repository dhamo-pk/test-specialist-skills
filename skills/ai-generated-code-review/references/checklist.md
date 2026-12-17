# Checklist and commands

## Dependency checks

```bash
git diff <base>...HEAD -- package.json requirements.txt pyproject.toml go.mod Cargo.toml
npm view <pkg> name version time.modified dist.tarball      # exists? recent? 
pip index versions <pkg>
pip download <pkg> --no-deps -d /tmp/chk && tar -tf /tmp/chk/*.tar.gz | head   # inspect contents
```

Red flags: name one character from a popular package, published days ago, no repository link, install scripts that fetch from a URL. Compare against the name the docs of the library use.

## API existence

```bash
python -c "import requests; print(requests.__version__); help(requests.Session.send)"
npx tsc --noEmit                      # catches nonexistent members in typed code
grep -rn "<function_name>" node_modules/<pkg>/ | head
```

Untyped dynamic calls (`getattr`, string-keyed options, config keys) are not caught by a compile; read the docs for that version.

## Mutation sniff, manual

1. Flip one comparison (`>=` to `>`) in the changed function.
2. Return a hardcoded value from it.
3. Remove a validation branch.

After each, run only the new tests. Revert with `git checkout -- <file>` on the file you broke, only after confirming it has no other uncommitted work.

Automated: `mutmut run --paths-to-mutate <file>` or `npx stryker run`; survivors are tests that missed a mutation.

## Secrets and risky patterns

```bash
git diff <base>...HEAD | grep -nE "(AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20,}|BEGIN (RSA|EC) PRIVATE KEY|password\s*=)"
git diff <base>...HEAD | grep -nE "verify\s*=\s*False|eval\(|exec\(|shell=True|rejectUnauthorized:\s*false"
```

## Test smell examples

| smell | why it cannot fail | fix |
|---|---|---|
| `assert result == compute(x)` using the same helper as the code | mirrors implementation | hand-computed expected value |
| mock returns the value then asserts it | tests the mock | assert on real collaborator or on call arguments |
| `assert True`, `assert result is not None` only | passes for wrong output | assert on the specific value |
| `@pytest.mark.skip` added in the same PR | hides failure | remove or justify in writing |

## Review comment format

`file:line - [category] what is wrong - evidence (command or output) - suggested fix`
