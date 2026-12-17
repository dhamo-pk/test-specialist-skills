# Investigation commands

Adapt names to your system; these are patterns, not facts about your stack.

## Find the change window

```bash
git log --since="2026-01-10 00:00" --until="2026-01-11 12:00" --pretty='%h %ad %an %s' --date=iso
git bisect start <bad> <good> && git bisect run ./repro.sh
git diff <good>..<bad> --stat -- path/to/suspect
```

## Logs and errors (examples)

```bash
# count errors per minute around the first impact
grep -h '"level":"error"' app.log | jq -r '.ts[0:16]' | sort | uniq -c
# one request across services
grep -h "<request-id>" service-*.log | sort
```

```sql
-- first occurrence of an error signature (adapt table and columns)
SELECT min(ts), count(*) FROM logs WHERE message LIKE '%timeout%' AND ts > now() - interval '2 days';
```

## Toggle test checklist

1. Revert the suspect change in a copy of the environment, or flip the flag.
2. Run the same failing input; record before and after.
3. Re-apply; the symptom must return. If not, the cause is not confirmed.

## Escape analysis questions

- Did a test exist for this behaviour? If yes, why did it pass (mock too loose, data too clean)?
- Was production data shape, volume or configuration absent in test?
- Did an alert exist? Threshold, window and routing: which one failed?
