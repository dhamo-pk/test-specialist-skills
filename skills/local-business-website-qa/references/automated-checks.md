# Automated checks

Read-only commands for macOS or Linux. Set the domain once: `D=example.com`. Paste the output into the Evidence column.

## DNS and email authentication (DNS-01, DNS-05 to DNS-09)

```bash
for t in A AAAA MX CAA; do echo "== $t"; dig +short "$D" "$t"; done
echo "== www"; dig +short "www.$D"
echo "== SPF";   dig +short TXT "$D" | grep -i 'v=spf1'
echo "== DMARC"; dig +short TXT "_dmarc.$D"
# DKIM: the selector depends on the sender (google, selector1, k1, s1 ...)
for s in google selector1 selector2 k1 s1 default; do
  r=$(dig +short TXT "$s._domainkey.$D"); [ -n "$r" ] && echo "DKIM $s: $r"
done
# An empty key ("p=" with nothing after it) means revoked or no key, not a working DKIM setup.
for s in google selector1 selector2 k1 s1 default; do
  dig +short TXT "$s._domainkey.$D" | tr -d '" ' | grep -qE 'p=(;|$)' && echo "DKIM $s: EMPTY KEY (counts as missing)"
done
```

Fail rules: two `v=spf1` records; SPF without a sending service the client uses; no DMARC record; DKIM missing or with an empty key for a service that sends as the domain. Some domains answer every selector with an empty key on purpose (they send no mail); that is fine only if the client sends no mail from the domain. Before moving nameservers, save this output so MX and TXT records can be recreated.

## TLS and security headers (DNS-02 to DNS-04)

```bash
echo | openssl s_client -connect "$D:443" -servername "$D" 2>/dev/null | openssl x509 -noout -subject -enddate
curl -sI "https://$D" | grep -iE '^(strict-transport-security|content-security-policy|x-content-type-options|referrer-policy|x-frame-options|x-robots-tag):'
```

## Redirects and canonical host (DNS-03, SEO-14, SEO-15)

```bash
for u in "http://$D" "http://www.$D" "https://$D" "https://www.$D" "http://$D/contact"; do
  printf '%-28s ' "$u"
  curl -s -o /dev/null -L --max-redirs 10 -w '%{num_redirects} hops -> %{url_effective} (%{http_code})\n' "$u"
done
```

Pass: every variant ends on the same https host with status 200, and at most 1 hop.

## Robots, sitemap, noindex (SEO-17, SEO-19, DNS-21)

```bash
for f in robots.txt sitemap.xml; do
  curl -s -o /dev/null -w "$f: %{http_code} %{content_type}\n" "https://$D/$f"
done
curl -s "https://$D/robots.txt"
curl -s "https://$D/sitemap.xml" | grep -c '<loc>'
curl -s "https://$D" | grep -io '<meta[^>]*robots[^>]*>'
curl -sI "https://$D" | grep -i x-robots-tag
```

robots.txt must return 200 with `text/plain`, and the sitemap 200 with an XML type; a 200 with `text/html` means the site serves its homepage for unknown paths, so the file does not exist. Production must show no `noindex`. Run the same two `noindex` lines against staging: there it must appear.

## Exposed files (DNS-15, DNS-16)

```bash
for p in .git/HEAD .env wp-config.php.bak backup.zip xmlrpc.php; do
  printf '%-18s %s\n' "$p" "$(curl -s -o /dev/null -w '%{http_code}' "https://$D/$p")"
done
```

Pass: 403 or 404 for each, except `xmlrpc.php` where a named integration needs it.

## Core Web Vitals field data (PERF-04 to PERF-06)

PageSpeed Insights API returns real-user (CrUX) data at the 75th percentile when the site has enough traffic. Use a free API key (Google Cloud console, enable the PageSpeed Insights API) in `PSI_KEY`: calls without a key share a public quota and often fail with 429.

```bash
curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https://$D/&strategy=mobile&key=$PSI_KEY" |
  python3 -c '
import json,sys
d=json.load(sys.stdin)
if "error" in d: sys.exit("API error: %s %s" % (d["error"].get("code"), d["error"].get("message", "")[:200]))
m=d.get("loadingExperience",{}).get("metrics",{})
for k,name in [("LARGEST_CONTENTFUL_PAINT_MS","LCP ms"),("CUMULATIVE_LAYOUT_SHIFT_SCORE","CLS x100"),("INTERACTION_TO_NEXT_PAINT","INP ms")]:
    v=m.get(k,{}); print(name, v.get("percentile","no field data"), v.get("category",""))'
```

Targets: LCP 2500 ms or less, CLS 10 or less in this output (the API reports CLS times 100), INP 200 ms or less. "no field data" means too little traffic: use a Lighthouse lab run and say so in the evidence.

## Broken links (PERF-14, SEO-08, MNT-09)

```bash
npx linkinator "https://$D" --recurse --skip "^(?!https://$D)" --timeout 10000   # internal links
npx linkinator "https://$D" --timeout 10000                                     # include outbound links on the start page
```

## Structured data (SEO-20, SEO-21)

Paste the URL into Google's Rich Results Test and the Schema.org validator; record the detected types and any errors. Compare name, phone, hours and areas with the Business Profile.
