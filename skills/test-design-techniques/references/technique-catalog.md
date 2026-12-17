# Technique catalog

## Equivalence partitioning (EP)

1. Split each input into classes the system should treat the same.
2. Always include at least one invalid class (below range, above range, wrong type, empty).
3. One test per valid class; one test per invalid class.

Example: age 18-65 accepted. Partitions: <18 invalid, 18-65 valid, >65 invalid, non-numeric invalid, empty invalid. 5 cases.

## Boundary value analysis (BVA)

Two-value: max and max+1, min and min-1. Three-value (high risk): also min+1 and max-1 neighbours.

Example age 18-65, three-value: 17, 18, 19, 64, 65, 66.

Also apply to: string length, list size, file size, date and time limits (23:59:59, DST change, leap day 29 Feb), money rounding (0.005), pagination (page size, page size + 1).

## Decision table

1. List conditions (inputs) and actions (outputs).
2. Enumerate combinations: 2^n columns for n boolean conditions; collapse columns where one condition does not matter ("-").
3. Verify no two columns have the same condition values with different actions.
4. One test per column.

| Rule | R1 | R2 | R3 | R4 |
|------|----|----|----|----|
| Member | Y | Y | N | N |
| Order over 100 | Y | N | Y | N |
| Free shipping | Y | N | N | N |
| Discount 10% | Y | Y | N | N |

## State transition

1. List states and events. Draw or write a table of state x event -> next state, guard, action.
2. Cover every valid transition once.
3. Cover invalid state-event pairs (for example "ship" on a cancelled order) and expect rejection with no state change.
4. For risky flows, cover sequences of 2 transitions (0-switch to 1-switch coverage).

| From | Event | Guard | To | Action |
|------|-------|-------|----|--------|
| Draft | submit | valid | Pending | notify |
| Pending | approve | role=manager | Approved | log |
| Approved | cancel | before ship | Cancelled | refund |

## Pairwise (all-pairs)

Use when you have 3 or more parameters and the full product is large (for example 4 parameters of 3 values = 81 combinations; pairwise needs about 9-12).

PICT model file `model.txt`:

```
Browser: Chrome, Firefox, Safari
OS: Windows, macOS, Linux
Locale: en, de, ja
Plan: free, pro
IF [OS] = "Linux" THEN [Browser] <> "Safari";
```

Run: `pict model.txt /o:2 > cases.tsv` (`/o:3` for 3-way).

allpairspy:

```python
from allpairspy import AllPairs
params = [["Chrome", "Firefox", "Safari"], ["Windows", "macOS", "Linux"], ["free", "pro"]]
for i, case in enumerate(AllPairs(params)):
    print(i, case)
```

Always add: expected result per row, and the single-parameter invalid values tested separately.

## Cause-effect graphing

1. List causes (input conditions) and effects (outputs).
2. Connect with AND, OR, NOT; add constraints (exclusive, requires).
3. Convert the graph to a decision table and derive one test per column.

Use it to find which causes are actually independent; it exposes hidden dependencies in prose requirements.

## Error guessing (EG) seed list

Empty, whitespace only, leading/trailing spaces, very long (10k chars), emoji and RTL text, SQL/HTML metacharacters, negative zero, NaN, null vs missing key, duplicate submit, expired session, timezone and DST edges, clock skew, concurrent edit.
