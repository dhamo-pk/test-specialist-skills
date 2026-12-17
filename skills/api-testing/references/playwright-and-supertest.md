# Node examples

## Playwright APIRequestContext

```ts
import { test, expect } from '@playwright/test';

test.use({ baseURL: 'https://api.test.example' });

test('create rejects negative price', async ({ request }) => {
  const res = await request.post('/widgets', { data: { name: 'w', price: -1 } });
  expect(res.status()).toBe(422);
  expect(await res.json()).toMatchObject({ code: expect.any(String) });
});

test('rate limit returns 429 with Retry-After', async ({ request }) => {
  const results = await Promise.all(Array.from({ length: 31 }, () => request.get('/search?q=a')));
  const limited = results.filter(r => r.status() === 429);
  expect(limited.length).toBeGreaterThan(0);
  expect(Number(limited[0].headers()['retry-after'])).toBeGreaterThan(0);
});
```

Adjust 31 to the documented limit + 1. Assumption: limit is 30 per window.

## supertest (Express, Fastify)

```ts
import request from 'supertest';
import { app } from '../src/app';

it('returns 404 for absent id', async () => {
  const res = await request(app).get('/widgets/00000000-0000-0000-0000-000000000000');
  expect(res.status).toBe(404);
  expect(res.body).toHaveProperty('code');
});
```

supertest runs the app in process, so it is fast but skips the network, proxy and auth gateway. Keep a few tests against a deployed environment too.
