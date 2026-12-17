# Fault injection snippets

## toxiproxy (any language, local or CI)

Route the app's dependency address through toxiproxy, then add toxics.

```bash
toxiproxy-cli create --listen 0.0.0.0:26379 --upstream redis:6379 redis
toxiproxy-cli toxic add -t latency -a latency=3000 -a jitter=500 redis      # slow
toxiproxy-cli toxic add -t timeout -a timeout=0 redis                        # black hole
toxiproxy-cli toxic add -t reset_peer redis                                  # connection reset
toxiproxy-cli toxic remove -n latency_downstream redis                       # recover
```

Toxic names default to `<type>_<stream>`, for example `latency_downstream`.

## Chaos Mesh (Kubernetes)

```yaml
apiVersion: chaos-mesh.org/v1alpha1
kind: NetworkChaos
metadata: { name: payments-delay, namespace: staging }
spec:
  action: delay
  mode: fixed-percent
  value: "50"
  selector: { namespaces: [staging], labelSelectors: { app: payments } }
  delay: { latency: 2s, jitter: 200ms }
  duration: 5m
```

Use `PodChaos` with `action: pod-kill` for instance loss. Keep `duration` set so the fault expires by itself.

## AWS Fault Injection Service

An experiment template has targets, actions and stop conditions. The stop condition is the abort rule: point it at a CloudWatch alarm on the steady-state signal.

```bash
aws fis start-experiment --experiment-template-id EXT123 --tags Name=pre-release-az-loss
aws fis stop-experiment --id EXP456      # manual abort
```

Common actions: `aws:ec2:stop-instances`, `aws:rds:failover-db-cluster`, `aws:network:disrupt-connectivity` (AZ isolation).

## Retry with exponential backoff and full jitter

```python
import random, time

def call_with_retry(fn, attempts=3, base=0.2, cap=5.0):
    for n in range(attempts):
        try:
            return fn()
        except TransientError:
            if n == attempts - 1:
                raise
            time.sleep(random.uniform(0, min(cap, base * 2 ** n)))
```

Retry only transient errors (timeouts, 502/503/504, 429 honouring `Retry-After`). Send an idempotency key on writes.

## Failover checks

| Check | Pass condition (defaults, adjust to the stated RTO) |
|---|---|
| Primary DB failover | App reconnects within 60 s, no manual restart |
| Cache loss | Origin load rises but stays under capacity, no stampede (request coalescing or TTL jitter) |
| Queue consumer crash | Message redelivered once the visibility timeout ends, processing idempotent |
| Region or AZ loss | Traffic served from the other zone within RTO, error spike under 2 minutes |

## DR drill measures

- RTO: clock from failure declared to steady-state signal restored.
- RPO: newest committed record before failure minus newest record present after restore.
