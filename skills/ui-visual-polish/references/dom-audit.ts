// Run: npx playwright test dom-audit.ts   (set BASE_URL and ROUTES)
// Prints distinct styles and layout problems per width. Thresholds are defaults; edit them.
import { test } from '@playwright/test';

const BASE = process.env.BASE_URL ?? 'http://localhost:3000';
const ROUTES = (process.env.ROUTES ?? '/').split(',');
const WIDTHS = [390, 1280, 1600];

for (const route of ROUTES) {
  for (const width of WIDTHS) {
    test(`audit ${route} @${width}`, async ({ page }) => {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(BASE + route, { waitUntil: 'networkidle' });
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: `audit/${route.replace(/\W+/g, '_')}-${width}.png`, fullPage: true });

      const report = await page.evaluate(() => {
        const vw = innerWidth, vh = innerHeight;
        const count = (m: Map<string, number>, k: string) => m.set(k, (m.get(k) ?? 0) + 1);
        const sizes = new Map<string, number>(), weights = new Map<string, number>();
        const colors = new Map<string, number>(), radii = new Map<string, number>();
        const spacing = new Map<string, number>(), controls = new Map<string, number>();
        const offGrid: string[] = [];
        const rights: Record<string, number> = {};
        const visible = (el: Element) => {
          const r = el.getBoundingClientRect(), s = getComputedStyle(el);
          return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
        };
        const all = [...document.body.querySelectorAll('*')].filter(visible);
        for (const el of all) {
          const s = getComputedStyle(el);
          const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent!.trim());
          if (hasText) {
            count(sizes, s.fontSize); count(weights, s.fontWeight); count(colors, s.color);
          }
          if (s.borderRadius !== '0px') count(radii, s.borderRadius);
          for (const p of ['paddingTop', 'paddingLeft', 'marginTop', 'rowGap', 'columnGap'] as const) {
            const v = parseFloat(s[p]);
            if (v > 0) {
              count(spacing, `${v}`);
              if (v % 4 !== 0) offGrid.push(`${el.tagName.toLowerCase()}.${String(el.className).slice(0, 30)} ${p}=${v}`);
            }
          }
          if (el.matches('button, input, select, textarea, [role=button], a.button')) {
            const r = el.getBoundingClientRect();
            count(controls, `${el.tagName.toLowerCase()} h=${Math.round(r.height)}`);
            if (el.tagName === 'SELECT' && s.appearance !== 'none') offGrid.push('browser-default select');
            if (r.width < 24 || r.height < 24) offGrid.push(`target under 24px: ${el.textContent?.trim().slice(0, 20)}`);
          }
          if (el.matches('button, [role=tab], th:last-child, input, select')) {
            const r = Math.round(el.getBoundingClientRect().right);
            rights[r] = (rights[r] ?? 0) + 1;
          }
        }
        // White space holes: empty horizontal bands and sibling height mismatch.
        const bands = new Array(Math.ceil(document.documentElement.scrollHeight / 20)).fill(false);
        for (const el of all) {
          const r = el.getBoundingClientRect();
          if (r.width < 8 || r.height < 8) continue;
          const top = Math.max(0, Math.floor((r.top + scrollY) / 20));
          const bot = Math.floor((r.bottom + scrollY) / 20);
          for (let i = top; i <= bot && i < bands.length; i++) bands[i] = true;
        }
        let run = 0, maxRun = 0;
        for (const b of bands) { run = b ? 0 : run + 1; maxRun = Math.max(maxRun, run); }
        const mismatched: string[] = [];
        for (const parent of all) {
          const kids = [...parent.children].filter(visible);
          if (kids.length < 2 || kids.length > 6) continue;
          const tops = kids.map((k) => Math.round(k.getBoundingClientRect().top));
          if (new Set(tops).size !== 1) continue; // not a row
          const hs = kids.map((k) => k.getBoundingClientRect().height);
          if (Math.min(...hs) > 80 && Math.max(...hs) / Math.min(...hs) > 1.3)
            mismatched.push(`${parent.tagName.toLowerCase()}.${String(parent.className).slice(0, 30)} heights ${hs.map(Math.round)}`);
        }
        const rows = [...document.querySelectorAll('tbody tr')].map((r) => Math.round(r.getBoundingClientRect().height));
        const top = (m: Map<string, number>) => [...m].sort((a, b) => b[1] - a[1]);
        return {
          viewport: [vw, vh],
          distinct: { fontSizes: top(sizes), weights: top(weights), colors: top(colors).length, radii: top(radii), spacing: top(spacing).length, controlHeights: top(controls) },
          overflowX: document.documentElement.scrollWidth > vw,
          emptyBandPx: maxRun * 20, emptyBandVsViewport: +(maxRun * 20 / vh).toFixed(2),
          sideBySideHeightMismatch: mismatched.slice(0, 10),
          tableRowHeights: [...new Set(rows)],
          rightEdges: Object.entries(rights).sort((a, b) => b[1] - a[1]).slice(0, 5),
          offGridOrDefaultControls: [...new Set(offGrid)].slice(0, 20),
        };
      });
      console.log(JSON.stringify({ route, width, ...report }, null, 2));
      // Gates: a hole over about a quarter of the viewport is a finding.
      if (report.emptyBandVsViewport > 0.25) console.log(`FINDING hole ${route}@${width}: ${report.emptyBandPx}px`);
    });
  }
}
