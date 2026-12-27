#!/usr/bin/env python3
"""Builds the two versions of The Long Game from src/app.html.

  index.html       the customer build (main link): no owner passcode, no Apple Health import,
                   neutral recipe wording.
  adam/index.html  Adam's own build: everything in src/app.html.

Run:  python3 build.py   (then commit src/, index.html, adam/ and sw.js)
"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent
src = (root / 'src' / 'app.html').read_text(encoding='utf-8')

# ---- Adam's build: same code, served from /adam/ ----
adam = src
for a, b in [('href="manifest.webmanifest"', 'href="manifest.webmanifest"'),
             ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
             ('<link rel="icon" href="icon-192.png"', '<link rel="icon" href="../icon-192.png"'),
             ("register('sw.js'", "register('../sw.js'")]:
    assert adam.count(a) == 1, a
    adam = adam.replace(a, b)
adam = adam.replace('<meta name="apple-mobile-web-app-title" content="Long Game">',
                    '<meta name="apple-mobile-web-app-title" content="Long Game (Adam)">')
(root / 'adam').mkdir(exist_ok=True)
(root / 'adam' / 'index.html').write_text(adam, encoding='utf-8')

# ---- customer build ----
cust = src
# owner passcode check: removed, owner mode can't be switched on
cust, n1 = re.subn(r"/\*OWNER\{\*/const OWNER_SALT=.*?/\*\}OWNER\*/",
                   "const OWNER_SALT='',OWNER_HASH='';let ownerOn=false;", cust, flags=re.S)
# Apple Health import: removed, with empty stand-ins for the views that call it
cust, n2 = re.subn(r"/\*OWNER\{\*/// ======== 8 Dec 2026: Apple Health import.*?/\*\}OWNER\*/",
                   "let hk={days:{},at:0,goal:10000,fillKg:true};const hkN=()=>0;function hkCard(){return ''}function hkTrends(){return ''}function hkOwner(){return ''}",
                   cust, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
# Adam's fixed breakfast (Breakfast Smoothie) in Build my week: Adam's build only
cust, n3 = re.subn(r"/\*ADAMBRK\*/const ADAM_BRK='[^']*';", "const ADAM_BRK='';", cust)
assert n3 == 1, n3
# Adam's Readaeer band colours and weights: Adam's build only
cust, n4 = re.subn(r"/\*ADAMBANDS\*/const BAND_SET=.*?\]\];", "const BAND_SET=null;", cust)
assert n4 == 1, n4
# Adam's five band days: Adam's build only
cust, n5 = re.subn(r"/\*ADAMBANDPROGS\{\*/.*?/\*\}ADAMBANDPROGS\*/\n?", "", cust, flags=re.S)
assert n5 == 1, n5
# Owner card never shows
cust = cust.replace("${ownerCard()}", "", 1)
# neutral wording in the recipe book
for a, b in [("ADAM'S LUNCH", "SOLO LUNCH"),
             ('Pellet smoker (Pitboss Lexington)', 'Pellet smoker'),
             ('"Lexington option', '"Pellet smoker option'),
             ('"**Lexington', '"**Pellet smoker'),
             ('"Lexington', '"Pellet smoker'),
             ('Lexington', 'pellet smoker')]:
    cust = cust.replace(a, b)
assert 'Lexington' not in cust and "ADAM'S" not in cust and 'OWNER_HASH=\'38' not in cust
(root / 'index.html').write_text(cust, encoding='utf-8')
print('built index.html', len(cust), 'and adam/index.html', len(adam))
