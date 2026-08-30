"""Format the link-health-results.json into a clean human-readable markdown report."""
import json
import os

with open('link-health-results.json', encoding='utf-8') as f:
    r = json.load(f)

ok = [x for x in r if not x['error'] and not x['hijack_hits'] and not x['redirected_host_change']]
hijack = [x for x in r if x['hijack_hits']]
http_403 = [x for x in r if x.get('status') == 403]
http_404 = [x for x in r if x.get('status') == 404]
dns_fail = [x for x in r if x.get('error') and ('getaddrinfo' in x['error'] or 'Name or service' in x['error'])]
conn_ref = [x for x in r if x.get('error') and ('ECONNREFUSED' in x['error'] or '10061' in x['error'])]
ssl_err = [x for x in r if x.get('error') and ('ssl' in x['error'].lower() or 'certificate' in x['error'].lower())]
redirects = [x for x in r if x.get('redirected_host_change') and not x['error']]

out = []
out.append('# Link health report')
out.append('')
out.append(f'Last run: **{len(r)} unique external URLs** checked.')
out.append('')
out.append('| Category | Count | Action |')
out.append('|---|---|---|')
out.append(f'| OK (200, no host change) | {len(ok)} | None |')
out.append(f'| Redirects to another host | {len(redirects)} | Review each |')
out.append(f'| HTTP 403 (server blocking checker) | {len(http_403)} | Usually fine for humans; spot-check |')
out.append(f'| HTTP 404 (page gone) | {len(http_404)} | Find new path or remove |')
out.append(f'| DNS-FAIL (dead domain) | {len(dns_fail)} | Find replacement org or remove |')
out.append(f'| Connection refused | {len(conn_ref)} | Likely dead; replace or remove |')
out.append(f'| SSL cert errors | {len(ssl_err)} | Site may have invalid HTTPS; check |')
out.append(f'| **Hijack suspected** | **{len(hijack)}** | **URGENT** |')
out.append('')


def section(title, items, max_show=None):
    out.append('')
    out.append(f'## {title} ({len(items)})')
    out.append('')
    show = items if max_show is None else items[:max_show]
    for x in show:
        url = x['url']
        out.append(f'- `{url}`')
        if x.get('title'):
            out.append(f'    - title: {x["title"]}')
        if x.get('final_url') and x['final_url'] != x['url']:
            out.append(f'    - redirects to: `{x["final_url"]}`')
        if x.get('error'):
            out.append(f'    - error: `{x["error"]}`')
        if x.get('hijack_hits'):
            out.append(f'    - **hijack hits:** {x["hijack_hits"]}')
        files = x.get('files') or []
        if files:
            for fp in files[:4]:
                out.append(f'    - in: `{fp}`')
            if len(files) > 4:
                out.append(f'    - in: +{len(files) - 4} more files')
    if max_show is not None and len(items) > max_show:
        out.append('')
        out.append(f'*+ {len(items) - max_show} more — see link-health-results.json*')


section('HIJACK SUSPECTED — URGENT', hijack)
section('DNS-FAIL — replace or remove', dns_fail)
section('Connection refused — replace or remove', conn_ref)
section('SSL cert errors — check HTTPS', ssl_err)
section('HTTP 404 — page gone (top 50)', http_404, max_show=50)
section('Redirects to a different host (top 40)', redirects, max_show=40)
section('HTTP 403 — checker blocked (probably fine for humans, top 25)', http_403, max_show=25)

with open('link-health-report.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print('Wrote link-health-report.md')
print(f'  OK={len(ok)}  redirects={len(redirects)}  403={len(http_403)}  404={len(http_404)}'
      f'  DNS={len(dns_fail)}  conn-refused={len(conn_ref)}  SSL={len(ssl_err)}  hijack={len(hijack)}')
