# Local business website checklist

`When`: L at launch or takeover, M monthly, Q quarterly. Region or platform tags: [WP] WordPress only, [US] US only, [EU/UK] visitors from the EU or UK. Mark an item N/A with a reason when its tag does not apply. Items marked "added" fill gaps in common agency checklists.

## 1. Domain, DNS and security

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| DNS-01 | L | Site records point to the right host | `dig +short <domain> A`, `AAAA`, `www CNAME` | Values match the host's documented IP or target |
| DNS-02 | L M | TLS certificate valid | `openssl s_client` expiry command (automated checks) | Valid chain, matches domain and www, more than 21 days left, auto-renew on |
| DNS-03 | L | HTTPS forced everywhere | `curl -sI http://<domain>/any-page` | 301 to the https canonical URL on every tested path |
| DNS-04 | L | HSTS header (added) | `curl -sI https://<domain>` | `Strict-Transport-Security` with max-age of at least 15552000 |
| DNS-05 | L | Email kept working through the domain move | Compare MX and TXT records before and after; send and receive a test mail | MX unchanged unless planned; test mail delivered both ways |
| DNS-06 | L Q | SPF correct | `dig +short TXT <domain>` | Exactly one `v=spf1` record, includes every sending service, fewer than 10 DNS lookups, ends `-all` or `~all` |
| DNS-07 | L Q | DKIM correct | `dig +short TXT <selector>._domainkey.<domain>` per sender | Key present for each service that sends as the domain; a received test mail shows `dkim=pass` |
| DNS-08 | L Q | DMARC correct | `dig +short TXT _dmarc.<domain>` | Record exists with `rua` reports; policy `quarantine` or `reject` once reports are clean (start at `p=none`) |
| DNS-09 | L | CAA record (added) | `dig +short CAA <domain>` | Lists only the certificate authority in use, or deliberately absent with reason |
| DNS-10 | L Q | Hosting capacity | Host plan limits vs traffic and a short load test (`performance-testing`) | Peak expected traffic served under the plan limits with p95 page time under 3 s |
| DNS-11 | L M | Off-site backups automatic | Backup tool log | Daily backup stored off the server, last run succeeded, retention at least 30 days |
| DNS-12 | L | Admin login hardened | Try `/wp-admin`, `/admin`, default usernames | No default admin username, strong unique passwords, admin URL protected or rate limited |
| DNS-13 | L | Login attempts limited | Try 6 wrong logins with a test account | Lockout or delay after a small number of failures |
| DNS-14 | L Q | 2FA on admin accounts | User list in CMS and host panel | Every admin and hosting account has 2FA on |
| DNS-15 | L | [WP] XML-RPC disabled if unused | `curl -s -X POST https://<domain>/xmlrpc.php` | Blocked (403 or 405) unless a named integration needs it |
| DNS-16 | L Q | Unneeded access points closed | List admin users, FTP/SSH users, API keys, unused plugins, `/.git`, `/.env`, backup files in web root | Only named, current accounts; no exposed files (404 or 403) |
| DNS-17 | L | Uptime monitoring | Monitor dashboard | Checks the homepage and the contact page every 5 minutes or less; alerts reach a named person |
| DNS-18 | L Q | Domain renewal documented | Registrar | Renewal date, auto-renew and registrar login owner recorded; renewal more than 30 days away or auto-renew on |
| DNS-19 | L | Security incident process | Written runbook | Covers phishing, hacked site, who to call, how to restore, who tells the client |
| DNS-20 | L | Malware cleanup procedure | Written runbook | Restores from a clean backup or replaces core files from the official source; never deletes core files blindly; rotates passwords after |
| DNS-21 | L | Staging hidden, production indexable (added) | `curl -sI` and page source on both | Staging sends `noindex` and is password protected; production has no `noindex` |

## 2. Website design and mobile UX

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| UX-01 | L | Mobile-first responsive | Real phone plus 390 px and 1280 px screenshots | No horizontal scroll, readable text without zoom, no overlapping elements |
| UX-02 | L | Key actions in thumb reach | Real phone, one hand | Call button and menu reachable in the lower part of the screen; targets at least 44 px |
| UX-03 | L M | Tap-to-call on every template | Tap the number on each template | `tel:` link dials the right number on every template, header or sticky bar |
| UX-04 | L | Reason to call above the fold | Phone screenshot without scrolling | Service, town and a clear reason to call (offer, availability, guarantee) visible |
| UX-05 | L | Primary CTA above the fold | Same screenshot | One primary button (call or book) visible without scrolling |
| UX-06 | L | One job per page | Read each key page | Each page has one main goal; nothing competes with the primary CTA |
| UX-07 | L | CTA on every page | Crawl or click through | Every page ends with a call or booking action, including blog posts |
| UX-08 | L | Real phone testing done | Test record | At least one iPhone and one Android on mobile data, results recorded |
| UX-09 | L M | Contact and booking journey tested | Tagged test lead | Lead arrives and confirmation shows (see section 8) |
| UX-10 | L | Favicon | Browser tab and bookmarks | Shows on all browsers, includes an Apple touch icon |
| UX-11 | L | Helpful 404 page | Open a random URL | Returns status 404, shows phone, search or main links |
| UX-12 | L | Breadcrumbs | Inner pages | Visible on service and area pages, matching BreadcrumbList schema |
| UX-13 | L Q | Accessibility basics | `accessibility-testing` quick pass | Text contrast at least 4.5:1, every meaningful image has alt text, all actions work by keyboard with visible focus |

## 3. Performance and Core Web Vitals

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| PERF-01 | L | Images compressed | Lighthouse "properly size images" and file sizes | No hero image over 200 KB; no image served much larger than its display size |
| PERF-02 | L | Modern formats | Network panel | WebP or AVIF with fallback where the browser needs it |
| PERF-03 | L | Lazy loading below the fold | Page source | Below-the-fold images use `loading="lazy"`; the hero image does not |
| PERF-04 | L M | LCP | PageSpeed Insights field data (automated checks) | 2.5 s or less at the 75th percentile on mobile |
| PERF-05 | L M | CLS | Same | 0.1 or less at the 75th percentile |
| PERF-06 | L M | INP (added; replaced FID in 2024) | Same | 200 ms or less at the 75th percentile |
| PERF-07 | L | CSS and JS minified and still working | Network panel, then click through key journeys | Minified files served; no console errors; forms and menus still work |
| PERF-08 | L | Browser caching and cache headers | `curl -sI` on a CSS, JS and image file | Static assets have long `Cache-Control` max-age with versioned file names; HTML is not cached for long |
| PERF-09 | L | Font loading | Page source and slow 3G test | `font-display: swap` or optional; no invisible text while fonts load; at most 2 font families |
| PERF-10 | L M | Real device speed | Real phone on mobile data | Homepage usable within about 3 s |
| PERF-11 | Q | [WP] Database optimised | Database size, revisions, transients | Old revisions and expired transients cleaned after a backup |
| PERF-12 | Q | Unused plugins removed | Plugin list | No inactive plugins; each active plugin has a named reason |
| PERF-13 | Q | Server stack current | Host panel | PHP or runtime version still in active or security support |
| PERF-14 | M | Broken outbound links | Link checker (automated checks) | No broken external links on key pages |

## 4. SEO content and on-page

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| SEO-01 | L Q | Keyword research from real searches | Search Console queries, autocomplete, competitor pages | Each service page has a target query customers actually use |
| SEO-02 | L | Headline names problem and town | Read H1s | Service and town in the H1 of each service or area page |
| SEO-03 | L Q | Customer words from reviews | Compare copy with review wording | Common review phrases appear naturally in copy |
| SEO-04 | L | One search intent per page | Target query map | No two pages target the same query |
| SEO-05 | L Q | Page per service and town served | Service and area list vs pages | Each real service and served town has a page with unique, useful content (no copy-paste town swaps) |
| SEO-06 | L | Logical silo structure | Site map | Services group under hubs; area pages link to their services |
| SEO-07 | L | Descriptive internal anchors | Crawl | No "click here"; anchors describe the target page |
| SEO-08 | L M | Internal links work live | Link checker | No internal 404s or redirects in links |
| SEO-09 | L M | Unique titles | Crawl | Every indexable page has a unique title under about 60 characters |
| SEO-10 | L M | Unique meta descriptions | Crawl | Unique, under about 155 characters, with a reason to click |
| SEO-11 | L | One H1 per page | Crawl | Exactly one H1 |
| SEO-12 | L | Heading order | Crawl | H2 and H3 follow the structure without skipped levels |
| SEO-13 | L M | Canonical tags | Crawl | Self-referencing canonical on indexable pages; never pointing to a redirect or 404 |
| SEO-14 | L | One canonical host | Automated redirect check | http, https, www and non-www all end at one host |
| SEO-15 | L | No redirect chains | Automated redirect check | Every old URL reaches its target in one hop |
| SEO-16 | L M | 404s handled | Search Console pages report, crawl | Valuable old URLs 301 to the closest page; true removals return 404 or 410 |
| SEO-17 | L | XML sitemap | `curl -s https://<domain>/sitemap.xml` | Lists only indexable 200 pages |
| SEO-18 | L | Sitemap submitted | Search Console sitemaps report | Status success, URL count matches |
| SEO-19 | L M | robots.txt not blocking | `curl -s https://<domain>/robots.txt` | No `Disallow: /` on production; CSS and JS allowed; sitemap listed |
| SEO-20 | L | LocalBusiness schema | Google Rich Results Test, Schema validator | Valid JSON-LD with the most specific business type |
| SEO-21 | L Q | Hours, services, areas in schema | Same | Matches the Business Profile exactly |
| SEO-22 | L | FAQ markup only where honest | Page review | Only for real questions on the page; Google shows FAQ rich results almost only for government and health sites since 2023, so do not expect them |
| SEO-23 | L | Descriptive image file names | Media library | Names describe the image, not `IMG_1234.jpg` |
| SEO-24 | L | Alt text | Crawl | Describes the image; no keyword lists |
| SEO-25 | L Q | Real job photos with permission | Media library and consent records | Photos are the client's own work; customer or property permission recorded |
| SEO-26 | M | New pages written for intent | Content review | Answers the searcher's question with local detail; not generic generated text |
| SEO-27 | Q | Old pages refreshed | Last-updated dates | Key pages reviewed at least every 6 months |
| SEO-28 | M | New services added | Service list vs pages | Every launched service has a page |
| SEO-29 | M | Seasonal offers current | Offer pages and banners | No expired offers live; next season's ready in time |
| SEO-30 | L | Redirect map for redesigns | Old URL list vs new | Every old URL with traffic or links has a 301 to its best match |

## 5. Google Business Profile and local SEO

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| GBP-01 | L | Claimed and verified | Profile dashboard | Verified; client owns it, agency is manager |
| GBP-02 | L Q | Primary category | Profile | Most specific category for the main service |
| GBP-03 | Q | Secondary categories | Profile | Only categories the business really serves |
| GBP-04 | L | Service areas | Profile | Real areas only; address hidden for service-area businesses without a storefront |
| GBP-05 | L | No fake addresses | Profile and citations | No virtual offices or addresses where staff are not present |
| GBP-06 | L Q | NAP consistent | Site footer, schema, profile, top citations | Name, address and phone identical everywhere |
| GBP-07 | L Q | Local citations | Main directories for the country and trade | Listed on the main ones with consistent NAP |
| GBP-08 | Q | Duplicates resolved | Search the business name and phone | No duplicate profiles or listings |
| GBP-09 | Q | Old phone numbers removed | Search old numbers | No live listing shows an old number |
| GBP-10 | M | Posts published | Profile posts | At least one useful post a month |
| GBP-11 | M | Real job photos | Profile photos | New genuine photos each month (weekly when possible) |
| GBP-12 | M | Special hours | Profile | Holiday hours set before each public holiday |
| GBP-13 | M | Changes synced | Site, profile, schema, citations | Hours, phone and photos match after any change |
| GBP-14 | M | Local visibility reviewed | Map pack checks for main service and town | Position recorded and compared with last month |
| GBP-15 | M | Algorithm updates assessed | Search Console and rank trend | Notable drops explained or investigated |

## 6. Reviews and reputation

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| REV-01 | L | Review request workflow on | CRM or review tool | Request sent automatically after a job is marked done |
| REV-02 | L M | Requests sent while the job is fresh | Send log | Sent within 24 hours of job completion |
| REV-03 | L | [US] A2P 10DLC registration for business texting | SMS provider | Brand and campaign approved before sending |
| REV-04 | L | Direct review link | Open the link logged out | Opens the review form for the right profile |
| REV-05 | L | Link at touchpoints | Invoice, email signature, follow-up texts | Present where customers finish a job |
| REV-06 | M | Every review answered | Profile | Replies within a week, in a human voice, no copied replies |
| REV-07 | M | Policy-violating reviews reported | Profile | Flagged with a reason; no review gating or paid reviews |
| REV-08 | Q | Best reviews on the site | Site | Real reviews with name and date, consistent with the source |
| REV-09 | M | Review flow checked | Send a test request | Arrives and the link works |

## 7. Analytics, tracking and advertising

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| ANA-01 | L | Analytics installed | Real-time report while browsing | Visits appear; one tag, not duplicated |
| ANA-02 | L | Conversion events | Trigger a call click, form submit, booking | Each shows as a conversion |
| ANA-03 | L | Search Console domain property | Search Console | Domain property verified by DNS TXT |
| ANA-04 | L | Call tracking | Call the tracking number | Rings the business; call logged |
| ANA-05 | L | Calls attributed to page | Call tracking report | Calls show the landing page and source |
| ANA-06 | L M | UTM tags | Campaign and profile links | Consistent `utm_source`, `utm_medium`, `utm_campaign` |
| ANA-07 | M | Monthly report reviewed | Report | Leads by source, calls, forms, rankings, with notes |
| ANA-08 | M | Insights lead to changes | Change log | At least one change per month traced to the data |
| ANA-09 | L | Meta Pixel where used | Pixel helper | Fires once per event, only after consent where required |
| ANA-10 | L | Pixel does not slow the site | Lighthouse before and after | No meaningful LCP or INP regression |
| ANA-11 | L | Ad landing pages match ads | Click each ad | Same service, town, offer and phone as the ad |
| ANA-12 | M | Ad conversions measured | Ad platform | Conversions recorded and matched to CRM leads |
| ANA-13 | L | [EU/UK] Google Consent Mode v2 (added) | Tag assistant with consent denied | Google tags respect consent state; no ad cookies before consent |

## 8. Lead generation and business operations

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| LEAD-01 | L M | Estimate request journey | Tagged test lead on a phone | Arrives in inbox and CRM within 5 minutes |
| LEAD-02 | L M | Booking journey | Test booking | Calendar entry and confirmation to the customer |
| LEAD-03 | L M | No lead leakage | Every form, every page | Every form delivers; spam filter does not eat real leads; fallback email set |
| LEAD-04 | M | Forms test-sent monthly | Test log | Every form tested this month |
| LEAD-05 | L | Missed-call text-back | Call and hang up | Text arrives within a minute with a useful message |
| LEAD-06 | L M | CRM captures all leads | Compare forms, calls, texts with CRM | Every channel lands in the CRM |
| LEAD-07 | L M | CRM follow-up automation | Test lead | Follow-up sequence starts |
| LEAD-08 | L | Email and SMS follow-ups | Test lead | Messages arrive, links work, opt-out works |
| LEAD-09 | L | Business email on crew phones | Ask the crew | Each crew member receives business mail |
| LEAD-10 | L | Payments connected | Test payment in test mode | Payment recorded and receipt sent |
| LEAD-11 | L | Invoicing connected | Test invoice | Invoice created from the job without retyping |
| LEAD-12 | L | No duplicate manual entry | Walk one job from lead to paid | Data entered once |
| LEAD-13 | L | After-hours escalation | Written contact | Client knows who to call for a site problem in the evening |

## 9. Privacy and legal

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| LEG-01 | L Q | Privacy policy matches reality | Compare with forms, tools, cookies, processors | Every tool that collects data is named |
| LEG-02 | L | Terms current | Terms page | Reviewed this year |
| LEG-03 | L | [EU/UK] Cookie consent | Load the site fresh | No non-essential cookies before consent; reject as easy as accept |
| LEG-04 | L | Analytics and ads consent | Tag assistant | Tags follow the consent choice |
| LEG-05 | L | Texting consent | Forms | Opt-in checkbox for marketing texts, unticked by default |
| LEG-06 | L | SMS opt-out | Reply STOP to a test text | Opt-out honoured and confirmed |
| LEG-07 | L Q | Photo permissions | Consent records | Recorded for people and private property shown |
| LEG-08 | L | Accessibility requirements | Local law review (EU: European Accessibility Act applies to some services; microenterprises are exempt for services) | Decision recorded; basics in UX-13 pass |
| LEG-09 | L Q | Processors reviewed | Tool list | Data processing terms in place for each tool handling personal data |
| LEG-10 | L | Retention and deletion | Written procedure | Lead and form data deleted after a set period; deletion requests handled |

For a deeper privacy review use `gdpr-compliance-review`. This checklist is not legal advice.

## 10. AI search visibility

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| AI-01 | Q | What AI assistants say | Ask two or three assistants "what does <business> do" | Facts correct or wrong facts listed |
| AI-02 | Q | AI search answers for the service | "best <service> in <town>" in AI search engines | Business mentioned or gap recorded |
| AI-03 | Q | Competitors recommended instead | Same prompts | Competitors named and why (reviews, pages, citations) |
| AI-04 | Q | Wrong or missing facts | Compare answers with the fact sheet | Each wrong fact traced to a source to fix |
| AI-05 | Q | Authoritative info improved | Site, profile, citations | Clear about page, service and area pages, consistent NAP, schema |
| AI-06 | Q | Trend tracked | Same prompts each quarter | Results logged with date |

## 11. Maintenance and QA

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| MNT-01 | M | Backup before updates (added) | Backup log | Verified backup taken right before each update |
| MNT-02 | M | Updates tested on staging | Staging log | Updated and clicked through on staging before production |
| MNT-03 | M | Phone re-check after updates | Real phone | UX-03, UX-05 and LEAD-01 pass again |
| MNT-04 | M | Forms after updates | Test leads | All forms deliver |
| MNT-05 | Q | Restore tested | Restore to staging | Site restored and working from a backup |
| MNT-06 | M | Security scan | Scanner of choice | No open high findings |
| MNT-07 | Q | Uptime alert tested | Pause or point the monitor at a test URL | Alert received by the named person |
| MNT-08 | M | Search Console issues | Pages, experience and security reports | New issues triaged |
| MNT-09 | M | Broken links | Link checker | None on key pages |
| MNT-10 | M | Updates reviewed | Changelogs | Major updates read before applying |
| MNT-11 | M | Redirects after content changes | Redirect check | Changed URLs redirect in one hop |
| MNT-12 | M | Listings synced | GBP-13 | Pass |
| MNT-13 | M | Full checklist repeated | Report | Monthly report produced |
| MNT-14 | M | Skipped items documented | Report | Each skip has a reason |
| MNT-15 | M | Fixes tracked | Task list | Each FAIL has owner and due date |

## 12. Client strategy and agency operations

| ID | When | Check | How to verify | Pass when |
|---|---|---|---|---|
| OPS-01 | L Q | Top five priorities | Report | Agreed with the client |
| OPS-02 | L M | Silent call-killer | Report | Named with an estimated cost |
| OPS-03 | L | Value of one lost job vs fee | Average job value from the client | Written down in the report |
| OPS-04 | L Q | Monthly hours per client | Time log | Estimate vs actual |
| OPS-05 | M | Maintenance time protected | Weekly schedule | Recurring block per client |
| OPS-06 | M | Skipped tasks named | Report | Listed with reason |
| OPS-07 | M | Risks and dependencies | Report | Listed with owner |
| OPS-08 | M | Results shared | Sent report | Client received the monthly report |
| OPS-09 | L | Ownership and escalation | Contact sheet | Owner of domain, hosting, profile and ads, plus escalation contact, documented |
| OPS-10 | M | Priorities reviewed | Meeting note | Updated monthly |
