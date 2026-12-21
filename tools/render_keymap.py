"""Generate self-contained SVG and HTML key guides. Python standard library only."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
CYRILLIC = [
    ('E', 'У', 'ү', 'Ү'), ('Y', 'Н', 'ң', 'Ң'), ('[', 'Х', 'һ', 'Һ'),
    ('F', 'А', 'ә', 'Ә'), ('J', 'О', 'ө', 'Ө'), (';', 'Ж', 'җ', 'Җ'),
]
RUSSIAN = {'C':'С', 'G':'П', 'S':'Ы', 'N':'Т', 'A':'Ф', 'O':'Щ', 'U':'Г', 'I':'Ш'}


def data():
    latin = {r['key']: r for r in json.loads((ROOT/'docs/latin-mapping.json').read_text(encoding='utf-8'))}
    keys = []
    for i, (key, ru, low, high) in enumerate(CYRILLIC):
        keys.append(dict(key=key, ru=ru, low=low, high=high, kind='cyrl', x=53+i*172, y=106))
    for i, key in enumerate(('C','G','S','N','A','O','U','I')):
        row = latin[key]
        keys.append(dict(key=key, ru=RUSSIAN[key], low=row['altgr'], high=row['shift_altgr'],
                         kind='latn', x=225+(i%4)*172, y=314+(i//4)*174))
    return keys


def svg(keys, upper=True):
    mode = 'Shift + AltGr' if upper else 'AltGr'
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="888" viewBox="0 0 1120 888" role="img" aria-labelledby="title desc">
<title id="title">Qanat Keys — {mode}</title>
<desc id="desc">Two separate layouts: Tatar Cyrillic on Russian YCUKEN and Tatar Latin on US QWERTY. White: ordinary key legends; teal: Tatar Cyrillic; gold: Tatar Latin. Caps Lock off.</desc>
<style>text {{ font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif; }} .base {{ fill:#e9edf0; font-size:22px; font-weight:600; }} .extra {{ font-size:26px; font-weight:600; }} .muted {{ fill:#a1aab3; font-size:13px; letter-spacing:1.7px; }} </style>
<rect width="1120" height="888" rx="28" fill="#1b1f23"/>
<text x="53" y="43" fill="#f5f7f8" font-size="23" font-weight="650">Qanat Keys</text>
<text x="207" y="43" fill="#9aa5af" font-size="15">Tatar letters · two familiar layouts</text>
<rect x="889" y="20" width="178" height="34" rx="17" fill="#263c3d"/>
<text x="978" y="42" fill="#6de2d6" text-anchor="middle" font-size="15" font-weight="600">{mode}</text>
<text class="muted" x="53" y="85">CYRILLIC / TATALTGR</text>
<text class="muted" x="225" y="293">LATIN / LATALTGR</text>''']
    for item in keys:
        x, y = item['x'], item['y']
        letter = item['high'] if upper else item['low']
        label = html.escape(item['key'])
        color = '#5ed8cc' if item['kind']=='cyrl' else '#f1bd6b'
        alt_x = x+15 if item['kind']=='cyrl' else x+139
        alt_y = y+134 if item['kind']=='cyrl' else y+34
        anchor = 'start' if item['kind']=='cyrl' else 'end'
        out.append(f'''<g data-key="{label}" data-layout="{item['kind']}">
<rect x="{x}" y="{y}" width="154" height="154" rx="18" fill="#30363c" stroke="#59616a"/>
<text class="base" x="{x+15}" y="{y+34}">{label}</text>
<text class="base" x="{x+139}" y="{y+134}" text-anchor="end">{item['ru']}</text>
<text class="extra" data-output="{label}" x="{alt_x}" y="{alt_y}" text-anchor="{anchor}" fill="{color}">{letter}</text>
</g>''')
    out += ['''<path d="M37 673H1083" stroke="#414a53"/>
<circle cx="343" cy="707" r="7" fill="#e9edf0"/><text x="359" y="713" fill="#e9edf0" font-size="17">EN / RU</text>
<circle cx="502" cy="707" r="7" fill="#f1bd6b"/><text x="518" y="713" fill="#f1bd6b" font-size="17">TT Latin</text>
<circle cx="666" cy="707" r="7" fill="#5ed8cc"/><text x="682" y="713" fill="#5ed8cc" font-size="17">TT Cyrillic</text>
''']
    for i, (letter, shortcut) in enumerate((('i','I'), ('I','Shift + I'), ('ı','AltGr + I'), ('İ','Shift + AltGr + I'))):
        x = 53 + i * 258
        color, fill, border = ('#e9edf0','#262c32','#49535e') if i < 2 else ('#f1bd6b','#383024','#9c7843')
        out.append(f'''<g class="i-example">
<rect x="{x}" y="736" width="240" height="108" rx="15" fill="{fill}" stroke="{border}"/>
<text x="{x+120}" y="789" text-anchor="middle" fill="{color}" font-size="42" font-weight="650">{letter}</text>
<text x="{x+120}" y="823" text-anchor="middle" fill="{color}" font-size="17" font-weight="600">{shortcut}</text>
</g>''')
    out.append('''<text x="560" y="871" text-anchor="middle" fill="#aab3bd" font-size="15">С точкой / dotted: i, İ · Без точки / dotless: ı, I</text>
</svg>''')
    return '\n'.join(out)


def main():
    keys = data()
    for upper, name in ((True,'keymap.svg'),(False,'keymap-lowercase.svg')):
        (ROOT/'assets'/name).write_text(svg(keys,upper),encoding='utf-8')
    page = '''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Qanat Keys — схема клавиш / key guide</title>
<style>
:root {color-scheme:dark; font-family:"Segoe UI",Arial,sans-serif; background:#121619; color:#e9edf0;}
* {box-sizing:border-box} body {margin:0;padding:32px 20px 48px} main {max-width:1120px;margin:auto}
.top {display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;margin:0 16px 22px}
h1 {font-size:25px;margin:0 0 6px} p {line-height:1.6;color:#adb7c1;margin:0;max-width:760px}
.controls {display:flex;padding:5px;border:1px solid #424c56;background:#1b1f23;border-radius:14px;gap:5px}
button {font:inherit;font-size:14px;font-weight:600;color:#cbd3da;background:transparent;border:0;border-radius:9px;padding:11px 15px;cursor:pointer}
button[aria-pressed="true"] {background:#365953;color:#c5fff6}button:focus-visible,a:focus-visible {outline:3px solid #f1bd6b;outline-offset:4px}
.frame {border:1px solid #303940;border-radius:29px;overflow:hidden;background:#1b1f23}svg {width:100%;height:auto;display:block}
.note {padding:22px 16px 0;display:grid;grid-template-columns:1fr 1fr;gap:22px}a {color:#75dfd4}
.note strong{color:#e9edf0} .status{font-size:13px;margin:12px 16px 0} footer{margin:24px 16px 0;display:flex;gap:20px;flex-wrap:wrap;font-size:14px}
@media(max-width:650px){body{padding:20px 10px}.top{gap:14px;margin:0 6px 18px}.frame{overflow:auto;border-radius:20px}svg{min-width:720px}.note{grid-template-columns:1fr;padding:18px 6px 0}footer{margin-left:6px}.status{margin-left:6px}}
@media print{body{background:white;color:black;padding:0}.top p,.note p{color:#333}.controls,footer,.status{display:none}main{max-width:100%}.frame{border:0}svg{min-width:0}.note strong{color:black}}
</style></head><body><main>
<div class="top"><div><h1>Буквы под рукой</h1><p>Qanat Keys · две раскладки Windows / two Windows layouts</p></div>
<div class="controls" role="group" aria-label="Слой / modifier layer">
<button id="lower" aria-pressed="false" type="button">AltGr</button><button id="upper" aria-pressed="true" type="button">Shift + AltGr</button></div></div>
<div class="frame">__SVG__</div>
<p class="status" id="status" role="status" aria-live="polite">Shift + AltGr · Caps Lock выключен / off</p>
<div class="note"><p><strong>Как читать схему.</strong> Белые буквы — маркировка US и русской клавиатуры. Бирюзовые появляются в <strong>TatAltGr</strong>, золотые — в <strong>LatAltGr</strong>. AltGr — правый Alt. Это две отдельные раскладки: выбирайте нужную через Win + пробел.</p>
<p><strong>Клавиша I.</strong> Обычные i и I уже есть в US QWERTY. AltGr добавляет ı, Shift + AltGr — İ. Пары алфавита: i/İ с точкой, ı/I без точки. На AltGr вынесены два недостающих символа.</p></div>
<div class="note"><p><strong>Read the guide.</strong> White: US/Russian key legends. Teal: the TatAltGr Cyrillic layout. Gold: the LatAltGr Latin layout. AltGr is right Alt; select the appropriate layout using Win + Space.</p>
<p><strong>Unassigned AltGr keys are empty.</strong> The guide shows all extra-letter bindings. Other keys do not repeat their ordinary characters on the AltGr layer. The examples assume Caps Lock is off.</p></div>
<noscript><p class="status">JavaScript выключен: показан Shift + AltGr. / JavaScript is disabled: showing Shift + AltGr.</p></noscript>
<footer><a href="../README.ru.md">Инструкция / README</a><a id="download" href="../assets/keymap.svg" download>Скачать SVG / download</a><a href="../LICENSE">MIT · diagram &amp; code</a></footer>
</main><script>
const keys=__KEYS__;
const nodes=[...document.querySelectorAll('[data-output]')];
function select(upper){
 const mode=upper?'Shift + AltGr':'AltGr';
 for(const node of nodes){const key=keys.find(k=>k.key===node.dataset.output);node.textContent=upper?key.high:key.low;}
 document.getElementById('upper').setAttribute('aria-pressed',String(upper));
 document.getElementById('lower').setAttribute('aria-pressed',String(!upper));
 document.querySelector('svg #title').textContent='Qanat Keys — '+mode;
 document.querySelector('svg text[x="978"]').textContent=mode;
 document.getElementById('status').textContent=mode+' · Caps Lock выключен / off';
 document.getElementById('download').href=upper?'../assets/keymap.svg':'../assets/keymap-lowercase.svg';
}
document.getElementById('lower').addEventListener('click',()=>select(false));
document.getElementById('upper').addEventListener('click',()=>select(true));
</script></body></html>'''.replace('__SVG__',svg(keys)).replace('__KEYS__',json.dumps(keys,ensure_ascii=False))
    (ROOT/'docs/keymap.html').write_text(page,encoding='utf-8')
    print('Generated 14-key diagrams: SVG (upper/lower) and offline interactive HTML')


if __name__=='__main__': main()
