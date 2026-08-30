"""Prepend a FIRST STEPS block to the existing superannuation doc.

Preserves all existing content. Inserts the action-first block after the
opening paragraph and TL;DR, before Section 1. Aimed at Kayla's specific
lived experience with the First Guardian Master Fund collapse.
"""
import json
import re
from pathlib import Path

WEBSITE = Path(__file__).resolve().parent.parent
DOC = WEBSITE / 'content' / 'superannuation.js'

INSERT_BLOCK = r'''

<div class="tldr-card">
  <div class="tldr-label">FIRST STEPS - IF YOU GOT A LETTER ABOUT YOUR SUPER FUND</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">First 48 hours - if your fund is under administration</div>
      <ul>
        <li><strong>1.</strong> Do NOT act in panic. Do not move super in response to any cold contact.</li>
        <li><strong>2.</strong> Check the fund status on ASIC's website (moneysmart.gov.au) and APRA (apra.gov.au)</li>
        <li><strong>3.</strong> Contact the fund directly using the number on their official website (not the letter)</li>
        <li><strong>4.</strong> Search for a class action - Slater and Gordon, Maurice Blackburn, Shine Lawyers often run these free</li>
        <li><strong>5.</strong> Lodge a complaint with AFCA if you have a specific grievance: 1800 931 678</li>
        <li><strong>6.</strong> Report to ASIC if you suspect misconduct: 1300 300 630</li>
        <li><strong>7.</strong> Do NOT sign anything from anyone offering to "help you recover" for a fee</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">Who to call, for free</div>
      <ul>
        <li><strong>AFCA</strong> (Australian Financial Complaints Authority): <strong>1800 931 678</strong> - free complaint pathway for super issues</li>
        <li><strong>ASIC MoneySmart</strong>: 1300 300 630 - general super information</li>
        <li><strong>National Debt Helpline</strong>: 1800 007 007 - free financial counselling if you are in hardship</li>
        <li><strong>ATO Super Enquiries</strong>: 13 10 20 - for lost super, ATO-held super</li>
        <li><strong>Your union</strong> if you have one - many run free financial advice sessions</li>
        <li><strong>Compensation Scheme of Last Resort</strong>: for financial advice misconduct compensation up to $150,000 - see AFCA</li>
      </ul>
    </div>
  </div>
</div>

<div class="tldr-card">
  <div class="tldr-label">FIRST STEPS - CHECKING IF YOUR SUPER IS OK</div>
  <div class="tldr-grid">
    <div class="tldr-col">
      <div class="tldr-h">Warning signs</div>
      <ul>
        <li>Delayed statements or missing quarterly reports</li>
        <li>Difficulty accessing account online</li>
        <li>Fund suspended withdrawals</li>
        <li>Fund pressured you to invest in specific unlisted assets you cannot value</li>
        <li>Adviser recommended one specific fund without comparison</li>
        <li>Very high returns promised that seem inconsistent with market conditions</li>
      </ul>
    </div>
    <div class="tldr-col">
      <div class="tldr-h">How to verify a fund or adviser</div>
      <ul>
        <li><strong>ASIC Financial Adviser Register</strong>: moneysmart.gov.au - check your adviser</li>
        <li><strong>APRA fund register</strong>: apra.gov.au - check your fund is APRA-regulated</li>
        <li><strong>SuperFund Lookup</strong>: superfundlookup.gov.au - ATO verification</li>
        <li><strong>ATO myGov linked super</strong>: mygov.au - see all your super and any ATO-held</li>
        <li><strong>ASIC connect</strong> for banned individuals</li>
        <li><strong>AFCA determinations</strong>: publicly searchable at afca.org.au</li>
      </ul>
    </div>
  </div>
</div>

'''

text = DOC.read_text(encoding='utf-8')
# The file is window.DOCS["superannuation"]="...";
# Decode the JSON string, insert our block after the opening TL;DR, re-encode.
m = re.search(r'(window\.DOCS\[".+?"\]=)(".*");?\s*$', text, re.DOTALL)
if not m:
    raise SystemExit('Could not parse superannuation.js')
prefix = m.group(1)
md = json.loads(m.group(2))

# Skip if already inserted (idempotent)
if 'FIRST STEPS - IF YOU GOT A LETTER ABOUT YOUR SUPER FUND' in md:
    print('Already patched, no changes')
else:
    # Find the first "## Section 1" and insert before it
    marker = '## Section 1'
    idx = md.find(marker)
    if idx == -1:
        # Try alternative marker
        marker = '## '
        idx = md.find(marker)
    if idx == -1:
        raise SystemExit('Could not find insertion point')
    new_md = md[:idx] + INSERT_BLOCK.lstrip() + '\n' + md[idx:]
    escaped = json.dumps(new_md)
    DOC.write_text(f'{prefix}{escaped};\n', encoding='utf-8')
    print(f'Patched. New word count: {len(new_md.split()):,}')
