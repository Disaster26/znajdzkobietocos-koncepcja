# -*- coding: utf-8 -*-
# Składa index.html (zdjęcia z srcset na podstawie meta.json)
import json, os, re
K = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(K, 'meta.json')))

def img(n, alt, sizes='(max-width:860px) 92vw, 45vw', lazy=True, cls='', w_list=(480, 800, 1200)):
    W, H = M[n]
    ws = [w for w in w_list if w <= W] or [W]
    src = ', '.join(f'foto/{n}-{w}.webp {w}w' for w in ws)
    mid = ws[min(1, len(ws) - 1)]
    h = round(H * ws[-1] / W)
    a = f' class="{cls}"' if cls else ''
    l = ' loading="lazy"' if lazy else ''
    return (f'<img src="foto/{n}-{mid}.webp" srcset="{src}" sizes="{sizes}" width="{ws[-1]}" height="{h}" '
            f'alt="{alt}"{a}{l} decoding="async">')

STRZ = ('<div class="strz"><button type="button" class="wst" aria-label="Poprzednie"><svg viewBox="0 0 20 12"><path d="M19 6H2M6 1 1 6l5 5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>'
        '<button type="button" class="nast" aria-label="Następne"><svg viewBox="0 0 20 12"><path d="M1 6h17M14 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button></div>')
PETLA = ('<div class="petla{c}" aria-hidden="true"><svg viewBox="0 0 96 40"><path d="M0 20h20c0 14 20 14 28 0s28-14 28 0-20 14-28 0-28-14-28 0M76 20h20" '
         'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></div>')
ARR = '<svg viewBox="0 0 30 16" aria-hidden="true"><path d="M0 8h27M21 2l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>'

karty = [
    ('obraz2', 'Malowanie przy winie', 'Płótno, farby i kieliszek wina. Każda wychodzi z własnym obrazem.'),
    ('ceramika1', 'Malowanie ceramiki', 'Talerze i kubki malowane własną ręką.'),
    ('joga1', 'Joga i ruch', 'Stretching, joga regeneracyjna i ćwiczenia, po których ciało odpuszcza napięcie.'),
    ('swiece1', 'Świece sojowe i Yin Joga', 'Tworzenie świec sojowych połączone ze spokojną praktyką Yin Jogi.'),
    ('makrama', 'Joga z makramą', 'Ruch na macie, a potem praca rąk: makrama, którą zabierasz do domu.'),
    ('las', 'Natura i aktywność', 'Spacery, nordic walking i kąpiel leśna. Odpoczynek, który zaczyna się od wyjścia z domu.'),
    ('stopy', 'Przez stopy do zdrowia', 'Warsztat o stopach, ruchu i zdrowiu całego ciała.'),
    ('sup', 'Work Life Balance', 'Spotkanie o równowadze między pracą a życiem prywatnym.'),
]
kart = '\n'.join(f'<article class="karta"><div class="f">{img(n, t + " - warsztaty Znajdź KobieTo Coś", "(max-width:700px) 74vw, 330px")}</div><h3>{t}</h3><p>{p}</p></article>' for n, t, p in karty)

gal = ['grupa1', 'obraz1', 'ceramika2', 'joga2', 'rzeka', 'grupa2', 'malowanie2', 'obraz3', 'ceramika3', 'plaza', 'joga3', 'grupa3', 'grupa4', 'pdds3']
galh = '\n'.join(img(n, 'Uczestniczki warsztatów Znajdź KobieTo Coś', '(max-width:700px) 70vw, 440px') for n in gal)

pdds = '\n'.join(img(n, 'Po drodze do siebie, edycja 4 - Łubinowe Wzgórze, październik 2026', '(max-width:860px) 92vw, 45vw') for n in ['pdds3', 'pdds1', 'pdds2'])

src = open(os.path.join(K, 'szablon.html'), encoding='utf-8').read()
src = (src.replace('{{KARTY}}', kart).replace('{{GAL}}', galh).replace('{{PDDS}}', pdds)
       .replace('{{STRZ}}', STRZ).replace('{{ARR}}', ARR)
       .replace('{{PETLA}}', PETLA.format(c='')).replace('{{PETLA_L}}', PETLA.format(c=' lewo')))
src = re.sub(r'\{\{IMG (\w+) "([^"]*)" "([^"]*)"\}\}', lambda m: img(m.group(1), m.group(2), m.group(3)), src)
src = src.replace('{{BADGE_STYLE}}', open(os.path.join(K, 'badge_style.part'), encoding='utf-8').read().strip())
src = src.replace('{{BADGE}}', open(os.path.join(K, 'badge.part'), encoding='utf-8').read().strip())
open(os.path.join(K, 'index.html'), 'w', encoding='utf-8', newline='\n').write(src)
print('index.html', len(src))
