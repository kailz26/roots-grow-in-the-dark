"""Strip the homepage to: brand + tree + tiny action link + What's-Where legend.

Replaces the entire block from the FEATURED Business Directory comment
through the end of the verbs section with a single concise legend that
explains what each sidebar item is. Everything that was on the homepage
is preserved on its own dedicated page (action.html, questions.html,
directory.html, producers.html, community.html, etc.).
"""
import re
from pathlib import Path

INDEX = Path(__file__).resolve().parent.parent / 'index.html'

START = '<!-- FEATURED: Australian Business Directory -->'
# The new section ends right before the closing band comment that follows
# the verbs section in the current file.
END = '<!-- Closing band — the roots quietly underneath -->'

REPLACEMENT = '''<!-- ============== WHAT'S WHERE (sidebar legend) ============== -->
      <section class="section" style="margin-top: 8px;">
        <div class="section-label">What's Where</div>
        <p style="font-family: 'Cormorant Garamond', serif; font-size: 17px; font-style: italic; color: var(--ink-mute); text-align: center; max-width: 620px; margin: 4px auto 26px; line-height: 1.55;">
          The icons down the left sidebar are how you get everywhere. Here is what each one is.
        </p>
        <div class="cards" style="grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));">

          <a href="community.html" class="card">
            <h3>Community Trade</h3>
            <p>Skills, hours, and goods. Swapped, not sold. Mechanical work for vegetables. Childcare for firewood. Member to member.</p>
            <span class="card-cta">Enter &rarr;</span>
          </a>

          <a href="directory.html" class="card">
            <h3>Business Directory</h3>
            <p>Independently owned Australian businesses that passed our vetting framework. No paid placement, no sponsor tiers.</p>
            <span class="card-cta">Browse &rarr;</span>
          </a>

          <a href="library.html" class="card">
            <h3>Library</h3>
            <p>296 plain language guides to Australian civic systems. Free. Cross referenced. Verified.</p>
            <span class="card-cta">Read &rarr;</span>
          </a>

          <a href="system-maps.html" class="card">
            <h3>System Maps</h3>
            <p>The territory the library covers. A larger view of the tree above, with every node clickable.</p>
            <span class="card-cta">View &rarr;</span>
          </a>

          <a href="merch.html" class="card">
            <h3>Merch</h3>
            <p>Cotton tees, totes, stickers. Australian cotton, printed locally. Coming soon, worn quietly.</p>
            <span class="card-cta">Preview &rarr;</span>
          </a>

          <a href="about.html" class="card">
            <h3>About</h3>
            <p>Why this site exists. The story behind it, and who built it.</p>
            <span class="card-cta">Read &rarr;</span>
          </a>

        </div>
      </section>

    \
'''  # trailing backslash + space preserves the indent before the closing-band comment

text = INDEX.read_text(encoding='utf-8')

# Find start
s = text.find(START)
if s == -1:
    raise SystemExit('Could not find FEATURED Business Directory marker')

# Find end (the closing-band comment that immediately follows the verbs block)
e = text.find(END, s)
if e == -1:
    raise SystemExit('Could not find closing-band marker')

# Walk back from the start marker to capture its leading indent (and the
# blank line above it) so the spacing stays clean.
line_start = text.rfind('\n', 0, s) + 1

new_text = text[:line_start] + REPLACEMENT.rstrip() + '\n\n    ' + text[e:]
INDEX.write_text(new_text, encoding='utf-8')

# Quick before/after stats
old_block = text[line_start:e]
print(f'Removed {len(old_block.splitlines())} lines')
print(f'Added   {len(REPLACEMENT.splitlines())} lines')
print(f'New index.html line count: {len(new_text.splitlines())}')
