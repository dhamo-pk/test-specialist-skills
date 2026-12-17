---
name: performance-testing
description: Design, run and analyse load, stress, spike, soak and capacity tests with k6 and SLO thresholds. Use when asked to load test a service, set performance targets, find a bottleneck, size capacity, or judge whether latency or throughput is acceptable before a release.
---

# Performance Testing

Turn "is it fast enough" into a measured answer: an SLO, a workload model that mirrors production, a repeatable k6 run, and a verdict backed by percentiles and saturation data.

## When to use

- A release, migration or infra change could alter latency, throughput or cost.
- Someone needs a capacity number ("how many users before it breaks").
- A production slowdown needs reproducing in a test environment.

Not for: failure injection (use `resilience-testing`), correctness of API responses (use `api-testing`), or CI speed (use `ci-test-optimization`).

## Inputs to gather

- Target endpoints or user journeys, and the environment (never run against prod without written approval).
- SLOs: p95/p99 latency and error rate per endpoint. Missing: state `Assumption:` p95 < 500 ms, p99 < 1500 ms, errors < 1%, and say these are defaults.
- Production traffic: requests per second at peak, mix per endpoint, think time. Missing: assume peak = 2x current average and label it.
- Test data volume and auth method. Test environment size relative to prod (scale results by the ratio, state it).

## Workflow

1. **Pick the test type** from the question: load (expected peak, 30 min), stress (step up until SLO breaks), spike (10x in under 1 min, then drop), soak (expected load for 4-12 h, watch memory and connections), capacity (stress plus the saturation point per resource).
2. **Choose the model.** Public traffic with independent users: open model (`constant-arrival-rate` or `ramping-arrival-rate`), because load does not slow down when the server does. Fixed pool of sessions (internal tool, queue workers): closed model (`ramping-vus`). Default to open.
3. **Build the workload**: weight journeys by production mix, add think time (`sleep` 1-5 s with jitter for UI journeys, none for service-to-service), parametrise data so caches are not unrealistically warm (unique IDs, CSV or `SharedArray`).
4. **Encode SLOs as thresholds** so the run fails by itself (see skeleton). Add `abortOnFail` for stress tests so you do not melt a shared environment.
5. **Warm up and baseline.** Run 5 minutes at 10% load first. Record the baseline; every later result is compared to it.
6. **Run** from a machine that is not the bottleneck (check load generator CPU below 70%). Capture server metrics at the same time: CPU, memory, GC, DB connections, queue depth, thread pool use.
7. **Analyse** with percentiles (p50, p95, p99, max), never averages. Find the knee: the load where p95 rises faster than throughput. Check dropped iterations (`dropped_iterations` > 0 means the generator or server could not keep the arrival rate; the result is invalid for that rate).
8. **Locate the bottleneck** with the USE method per resource (utilisation, saturation, errors): app CPU, DB connections, lock waits, downstream latency, network. Name one suspected cause and the evidence; do not list five guesses.
9. **Report** with the template below. Re-run after a fix with the identical script.

## Output

k6 skeleton:

```js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  scenarios: {
    checkout: {
      executor: 'ramping-arrival-rate', startRate: 5, timeUnit: '1s',
      preAllocatedVUs: 100, maxVUs: 500,
      stages: [{ target: 50, duration: '5m' }, { target: 50, duration: '20m' }, { target: 0, duration: '2m' }],
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    'http_req_duration{endpoint:checkout}': ['p(95)<500', 'p(99)<1500'],
    dropped_iterations: ['count==0'],
  },
};

export default function () {
  const r = http.post(`${__ENV.BASE_URL}/checkout`, JSON.stringify({ sku: 'A1' }),
    { headers: { 'Content-Type': 'application/json' }, tags: { endpoint: 'checkout' } });
  check(r, { 'status 200': (res) => res.status === 200 });
  sleep(Math.random() * 3 + 1);
}
```

Run: `k6 run -e BASE_URL=https://staging.example.test --out json=run.json script.js`

Report headings: Goal and SLOs, Environment (size vs prod), Workload model, Results table (endpoint, rps, p50, p95, p99, error %, verdict), Saturation and bottleneck evidence, Verdict (pass, fail, inconclusive), Next action.

## Quality checks

- [ ] Every SLO appears as a threshold and the verdict cites pass/fail per threshold.
- [ ] Latency is reported as percentiles, with sample size.
- [ ] Open or closed model is stated and justified.
- [ ] Dropped iterations and generator CPU were checked.
- [ ] Environment scale vs production is stated.
- [ ] Each assumption is marked `Assumption:`.

## Pitfalls

- Closed-model tests hide overload: the generator slows when the server slows, which understates latency (coordinated omission). Use arrival-rate executors.
- One hot cached ID makes results optimistic. Vary the data.
- Testing through a CDN or WAF that rate-limits the generator IP measures the limiter. Allowlist or bypass in non-prod.

## References

- [references/tool-equivalents.md](references/tool-equivalents.md): open when the team uses JMeter or Gatling, or needs a Prometheus/Grafana checklist.
