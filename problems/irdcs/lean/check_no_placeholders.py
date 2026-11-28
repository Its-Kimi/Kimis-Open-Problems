"""Text guard only, not a replacement for Lean's kernel and axiom inspection."""
from pathlib import Path
import re
files=[Path('IRDCS.lean'),Path('Audit.lean'),*Path('IRDCS').glob('*.lean')]
for p in files:
 s=p.read_text(); s=re.sub(r'/\-.*?\-/', '', s, flags=re.S);s=re.sub(r'--[^\n]*', '', s)
 for word in ('sorry','admit','axiom','native_decide','unsafe'):
  # #print axioms is a different command.
  assert not re.search(r'\b'+word+r'\b',s),(p,word)
print('PASS: no explicit proof placeholders, extra axioms, native_decide or unsafe declarations in source.')
