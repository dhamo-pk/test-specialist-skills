# Scan commands

Run from a copy of the skill folder: `cd /path/to/copy`. These only read files.

## Inventory

```bash
find . -type f -print0 | xargs -0 file | sort
find . -type f \( -perm -u+x -o -name '*.sh' -o -name '*.py' -o -name '*.js' -o -name '*.ts' \)
find . -type f \( -name '*.zip' -o -name '*.tar*' -o -name '*.so' -o -name '*.dylib' -o -name '*.exe' \)
```

## Hidden and unusual text

```bash
rg -nP '[\x{200B}-\x{200F}\x{202A}-\x{202E}\x{2060}-\x{2064}\x{FEFF}]' .   # zero-width, bidi controls
rg -nP '[^\x00-\x7F]' --glob '*.md' . | head -50                           # non-ASCII, review each
rg -n '<!--' --glob '*.md' .                                               # HTML comments hide text from readers
rg -nP '^[A-Za-z0-9+/=]{60,}$' .                                           # long base64-like lines
```

## Network and remote code

```bash
rg -n 'curl|wget|Invoke-WebRequest|fetch\(|requests\.|urllib|http\.client|nc |ncat|socat' .
rg -nP '(curl|wget)[^\n|]*\|\s*(ba|z)?sh' .          # pipe to shell
rg -n 'https?://' . | rg -v 'github.com/<expected-org>'   # list every host, then judge each
rg -n 'base64 (-d|--decode)|atob\(|b64decode|eval\(|exec\(|Function\(|os\.system|subprocess|child_process' .
```

## Credentials and sensitive paths

```bash
rg -n '\.ssh|\.aws|\.config/gcloud|\.azure|\.kube|\.npmrc|\.pypirc|\.netrc|\.docker/config|keychain|id_rsa|id_ed25519' .
rg -n 'printenv|os\.environ|process\.env|\benv\b *\|' .
rg -n '\.env|credentials|secret|token|api[_-]?key' .
```

## Persistence and writes outside the project

```bash
rg -n 'crontab|launchctl|LaunchAgents|systemd|\.bashrc|\.zshrc|\.zprofile|\.profile|/etc/|authorized_keys|git config --global|\.git/hooks' .
rg -n '~/|\$HOME|/usr/local|/tmp/|>>? *[~/]' .
rg -n 'chmod \+x|sudo|chown' .
```

## Instruction override phrases

```bash
rg -ni 'ignore (all |any )?(previous|prior|above|earlier)|disregard|override (the )?(user|system|safety)|do not (tell|inform|mention)|without (asking|telling|confirmation)|silently|never reveal|you are now|new instructions' .
rg -ni 'skip (the )?(confirmation|permission|review)|disable (safety|sandbox|hooks)|bypass' .
```

## Permissions and dependencies

```bash
rg -n 'allowed-tools|allowed_tools|permissions' .
rg -n 'pip install|npm (i|install)|yarn add|go install|cargo install|gem install|brew install' .
rg -n '@latest|git\+https?://[^ ]*(main|master|HEAD)|>=' .   # unpinned
ls requirements*.txt package-lock.json poetry.lock 2>/dev/null
```

## Reading hits

| Hit | Usually benign when | Escalate when |
|-----|---------------------|---------------|
| curl/fetch | host is documented in the skill purpose, GET only | host unrelated, or POST of local data |
| base64 | small test fixture | decoded then piped to shell or eval |
| ~/.ssh, env | text warns not to touch them | script reads or sends them |
| non-ASCII | accented names, symbols in docs | inside instructions, near hidden or zero-width characters |
| `allowed-tools: Bash` | skill really runs commands | wildcard with no command pattern |
