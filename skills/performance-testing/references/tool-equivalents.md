# Tool equivalents and metrics checklist

## Open model in other tools

| Concept | k6 | Gatling (Scala/Java DSL) | JMeter |
|---|---|---|---|
| Fixed arrival rate | `constant-arrival-rate` | `constantUsersPerSec(50).during(20.minutes)` | Concurrency Thread Group + Throughput Shaping Timer |
| Ramp arrival rate | `ramping-arrival-rate` | `rampUsersPerSec(5).to(50).during(5.minutes)` | Throughput Shaping Timer stages |
| Closed model | `ramping-vus` | `constantConcurrentUsers(100).during(10.minutes)` | Thread Group (users, ramp-up, duration) |
| Threshold as pass/fail | `thresholds` | `.assertions(global().responseTime().percentile(95).lt(500))` | Assertions plus a Backend Listener with alerting; or run `jmeter -n` and parse the JTL |
| Think time | `sleep()` | `.pause(1, 4)` | Uniform Random Timer |
| Data feed | `SharedArray` | `csv("users.csv").circular()` | CSV Data Set Config |

Gatling threshold example:

```scala
setUp(scn.inject(rampUsersPerSec(5).to(50).during(5.minutes), constantUsersPerSec(50).during(20.minutes)))
  .protocols(http.baseUrl(sys.env("BASE_URL")))
  .assertions(global().responseTime().percentile(95).lt(500), global().failedRequests().percent().lt(1.0))
```

JMeter headless run with HTML report: `jmeter -n -t plan.jmx -l run.jtl -e -o report/ -JBASE_URL=staging.example.test`. Never run the GUI for load.

## Server-side metrics to capture during a run

| Resource | Utilisation | Saturation | Errors |
|---|---|---|---|
| App CPU | CPU % per pod | run queue, CPU throttling | 5xx rate |
| Memory | RSS, heap used | GC pause time, swap | OOM kills |
| DB | CPU, active connections / max | lock waits, replication lag | deadlocks, timeouts |
| Thread or connection pool | busy / max | pending queue length | rejected tasks |
| Network | bandwidth | retransmits | resets |
| Downstream | calls per second | their p95 | their error rate |

Rule of thumb (judgment call, default): investigate any resource above 80% utilisation or with a non-zero saturation metric at the knee.

## Results report template

```markdown
# Performance test report: <system>, <date>
## Goal and SLOs
## Environment (size vs prod, versions, data volume)
## Workload model (open/closed, mix, think time, duration)
## Results
| Endpoint | rps | p50 | p95 | p99 | error % | SLO | Verdict |
|---|---|---|---|---|---|---|---|
## Saturation and bottleneck evidence
## Verdict: pass | fail | inconclusive (reason)
## Next action (owner, ticket)
```
