"""
Full link health audit for rootsgrowinthedark.org.
Hits every external URL in link-audit.json, flags:
  - non-200 responses (404, 403, 500, timeouts)
  - redirects to a different host (Tenancy WA pattern)
  - pages containing gambling / casino / hijack indicator keywords
  - connection refused / DNS failures
Outputs link-health-report.md with action list.
"""
import json
import re
import sys
import time
import urllib.request
import urllib.error
import ssl
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

# Gambling-affiliate phrases that are basically never legitimate in an .au context
# These are case-insensitive substring matches inside the rendered page body
HIJACK_KEYWORDS = [
    'slot online', 'slot gacor', 'situs slot', 'daftar slot',
    'judi online', 'judi bola', 'togel online', 'rtp slot', 'agen slot',
    'bandar judi', 'situs judi', 'login slot online',
    'register slot online', 'slot deposit pulsa', 'slot deposit dana',
    'gampang menang', 'jackpot terbesar', 'link alternatif slot',
    'mamba196', 'mamba 196',
    'this domain is for sale', 'buy this domain',
    'sedoparking.com', 'bodis.com', 'undeveloped.com',
    'domain may be for sale', 'this domain has expired',
    'parked free, courtesy of', 'sponsored listings',
]

# Real Chrome UA - some Cloudflare-protected sites 403 on anything else
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36')
TIMEOUT = 15

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE


def check(url):
    """Return dict {url, status, final_url, redirected_host_change, title, hijack_hits, error}."""
    result = {
        'url': url,
        'status': None,
        'final_url': None,
        'redirected_host_change': False,
        'title': None,
        'hijack_hits': [],
        'error': None,
    }
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': UA,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-AU,en;q=0.9',
            'Accept-Encoding': 'identity',
            'Connection': 'keep-alive',
        })
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:
            result['status'] = resp.getcode()
            result['final_url'] = resp.geturl()
            orig_host = urlparse(url).netloc.lower().replace('www.', '')
            final_host = urlparse(result['final_url']).netloc.lower().replace('www.', '')
            result['redirected_host_change'] = (orig_host != final_host)
            # Read up to 64 KB of body to scan for hijack keywords + title
            body = resp.read(65536).decode('utf-8', errors='ignore').lower()
            m = re.search(r'<title[^>]*>([^<]{0,200})</title>', body, re.I | re.S)
            if m:
                result['title'] = m.group(1).strip()[:120]
            for kw in HIJACK_KEYWORDS:
                if kw in body:
                    result['hijack_hits'].append(kw)
    except urllib.error.HTTPError as e:
        result['status'] = e.code
        result['error'] = f'HTTP {e.code}'
    except urllib.error.URLError as e:
        result['error'] = f'URLError: {e.reason}'
    except socket.timeout:
        result['error'] = 'timeout'
    except Exception as e:
        result['error'] = f'{type(e).__name__}: {e}'[:200]
    return result


def main():
    with open('link-audit.json', encoding='utf-8') as f:
        audit = json.load(f)
    all_urls = []
    for tier in ('ngo-verify', 'commercial-verify', 'other-verify', 'edu-safe', 'gov-safe'):
        for item in audit.get(tier, []):
            all_urls.append((tier, item['url'], item.get('files', [])))
    print(f'Checking {len(all_urls)} URLs with 40 workers...', flush=True)
    results = []
    start = time.time()
    with ThreadPoolExecutor(max_workers=40) as ex:
        futures = {ex.submit(check, u): (tier, u, files) for tier, u, files in all_urls}
        done = 0
        for fut in as_completed(futures):
            tier, u, files = futures[fut]
            r = fut.result()
            r['tier'] = tier
            r['files'] = files
            results.append(r)
            done += 1
            if done % 100 == 0:
                print(f'  {done}/{len(all_urls)} ({(time.time()-start):.0f}s)', flush=True)
    print(f'Done in {(time.time()-start):.0f}s. Categorising...')

    ok = []
    redirected_to_other_host = []
    hijack_suspected = []
    http_error = []
    dead = []
    for r in results:
        if r['hijack_hits']:
            hijack_suspected.append(r)
        elif r['error']:
            dead.append(r)
        elif r['status'] and 400 <= r['status'] < 600:
            http_error.append(r)
        elif r['redirected_host_change']:
            redirected_to_other_host.append(r)
        else:
            ok.append(r)

    def write_section(lines, title, items, show_files=False):
        lines.append(f'## {title} ({len(items)})\n')
        for r in items:
            lines.append(f'- **{r["url"]}**')
            if r.get('status'):
                lines.append(f'    - status: `{r["status"]}`')
            if r.get('final_url') and r['final_url'] != r['url']:
                lines.append(f'    - redirects to: `{r["final_url"]}`')
            if r.get('title'):
                lines.append(f'    - page title: `{r["title"]}`')
            if r.get('hijack_hits'):
                lines.append(f'    - **hijack keywords found**: {", ".join(r["hijack_hits"][:5])}')
            if r.get('error'):
                lines.append(f'    - error: `{r["error"]}`')
            if show_files and r.get('files'):
                lines.append(f'    - referenced in: {", ".join(r["files"][:5])}')
        lines.append('')

    lines = ['# Link health report\n']
    lines.append(f'Generated: ran link-check against {len(all_urls)} external URLs.\n')
    lines.append(f'Result counts: OK={len(ok)}, redirects-to-other-host={len(redirected_to_other_host)}, '
                 f'HTTP errors (4xx/5xx)={len(http_error)}, dead/timeout={len(dead)}, '
                 f'**hijack-suspected={len(hijack_suspected)}**\n')
    lines.append('---\n')
    write_section(lines, 'HIJACK SUSPECTED - must fix', hijack_suspected, show_files=True)
    write_section(lines, 'HTTP errors (4xx/5xx) - must fix', http_error, show_files=True)
    write_section(lines, 'Dead / timeout / DNS - must fix', dead, show_files=True)
    write_section(lines, 'Redirected to a different host - review', redirected_to_other_host, show_files=True)
    lines.append(f'## OK ({len(ok)}) - no action\n')
    lines.append('Omitted from report. Full results in link-health-results.json.\n')
    with open('link-health-report.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    with open('link-health-results.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    print('\n=== SUMMARY ===')
    print(f'  OK:                              {len(ok)}')
    print(f'  Redirected to other host:        {len(redirected_to_other_host)}')
    print(f'  HTTP errors (4xx/5xx):           {len(http_error)}')
    print(f'  Dead / timeout / DNS:            {len(dead)}')
    print(f'  HIJACK suspected:                {len(hijack_suspected)}')
    print('\nWrote link-health-report.md (human-readable) + link-health-results.json (full data).')


if __name__ == '__main__':
    main()
