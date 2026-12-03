#!/usr/bin/env python3
"""Controlli automatici dell'Osservatorio Présidentielle 2027.

Uso: python3 tools/controlla.py
Controlla dati/osservatorio.json e dati/programmi.json. Gli ERRORI bloccano la pubblicazione (tools/pubblica.sh);
gli AVVISI no. Le regole di stile valgono come errori per i testi datati dal giorno del trasloco su GitHub in poi
(DAL); sui testi più vecchi compaiono solo come avvisi.
"""
import json, os, re, sys
from datetime import date

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DAL = '2026-12-04'
TEMI = {'Sondaggi', 'Candidature', 'Programmi', 'Destra e centro', 'Sinistra', 'RN', 'Giustizia', 'Contesto',
        'Visto dall\'estero', 'Analisi', 'Ingerenze'}
CHIAVI = ['aggiornato', 'aggiornato_ora', 'metodo', 'candidati', 'sondaggi', 'duelli', 'notizie', 'calendario',
          'registro', 'editoriali', 'solidita', 'potenziale', 'trasferimenti', 'priorita', 'parrainages', 'storico']
DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')
PRIMARIA = re.compile(r'\b(la|una|della|alla|nella|dalla|sulla) primaria\b', re.I)
PRIMA_PERSONA = re.compile(r'\b(abbiamo|avevamo|siamo|riteniamo|crediamo|pensiamo|scommetterei|a mio (avviso|parere)|'
                           r'la mia|il mio|la nostra|il nostro|le nostre|i nostri|ci sembra|mi sembra|secondo me|io)\b', re.I)
TIC = re.compile(r'la partita vera|rappresenta il caso opposto|presenta il paradosso|\bsegno che\b|resta un\'incognita|'
                 r'le prossime settimane diranno|in questo quadro|non è un caso che|vale la pena|giocare una partita|'
                 r'va detto che|questi sono i fatti|sul piano dell\'interpretazione|si litiga|ci provano|detto in modo meno diplomatico', re.I)
RIEMPITIVI = re.compile(r'\b(cruciale|decisiv[oaie]|significativ[oaie]|fondamentale|panorama|scenario)\b', re.I)


def main():
    err, avv = [], []
    try:
        D = json.load(open(os.path.join(RADICE, 'dati', 'osservatorio.json'), encoding='utf-8'))
        P = json.load(open(os.path.join(RADICE, 'dati', 'programmi.json'), encoding='utf-8'))
    except Exception as e:
        print(f'ERRORI:\n  JSON non valido: {e}'); return 1
    for k in CHIAVI:
        if k not in D: err.append(f'manca la chiave "{k}" in osservatorio.json')
    if not DATA.match(str(D.get('aggiornato', ''))): err.append('aggiornato deve essere AAAA-MM-GG')
    cand = D.get('candidati', {})
    sigle = set(cand) if isinstance(cand, dict) else {c.get('sigla') for c in cand if isinstance(c, dict)}

    def regole(testo, dove, data):
        dest = err if str(data) >= DAL else avv
        for rx, cosa in ((PRIMARIA, '"primaria" al singolare: si scrive "le primarie"'),
                         (PRIMA_PERSONA, 'prima persona (la pagina usa la forma impersonale)'),
                         (TIC, 'formula della lista dei tic da evitare')):
            m = rx.search(testo or '')
            if m: dest.append(f'{dove}: {cosa}: "{m.group(0)}"')

    nw = D.get('notizie', [])
    if len(nw) > 30: err.append(f'notizie: {len(nw)} (massimo 30)')
    for i, n in enumerate(nw):
        dove = f'notizia {n.get("data")} «{str(n.get("testo", ""))[:40]}…»'
        for k in ('data', 'tema', 'testo', 'fonte', 'url'):
            if not n.get(k): err.append(f'{dove}: manca {k}')
        if n.get('tema') and n['tema'] not in TEMI: err.append(f'{dove}: tema "{n["tema"]}" non previsto')
        if n.get('data') and not DATA.match(n['data']): err.append(f'{dove}: data non valida')
        regole(n.get('testo'), dove, n.get('data', ''))
    ids = [(n.get('data'), n.get('url')) for n in nw]
    if len(ids) != len(set(ids)): avv.append('notizie: più voci con stessa data e stesso link (controlla che non siano doppioni)')

    for s in D.get('sondaggi', []):
        dove = f'sondaggio {s.get("istituto")} {s.get("fine")}'
        for k in ('istituto', 'fine', 'valori'):
            if not s.get(k): err.append(f'{dove}: manca {k}')
        if not s.get('inizio'): avv.append(f'{dove}: manca la data di inizio della rilevazione')
        for k in ('inizio', 'fine'):
            if s.get(k) and not DATA.match(str(s[k])): err.append(f'{dove}: {k} non valida')
        if not (s.get('url') or s.get('fonte')): err.append(f'{dove}: manca la fonte')
        v = s.get('valori') or {}
        for sig, x in v.items():
            if sig not in sigle: err.append(f'{dove}: sigla "{sig}" senza voce in candidati')
            if not isinstance(x, (int, float)) or not 0 <= x <= 60: err.append(f'{dove}: valore di {sig} fuori scala ({x})')
        tot = sum(x for x in v.values() if isinstance(x, (int, float)))
        if s.get('completo') and not 90 <= tot <= 105: avv.append(f'{dove}: somma {tot:.1f}, anomala per uno scenario completo')
        if s.get('escluso') and not s.get('motivo'): err.append(f'{dove}: escluso senza motivo')

    eds = D.get('editoriali', [])
    if len(eds) > 20: err.append(f'editoriali: {len(eds)} (massimo 20)')
    for e in eds:
        dove = f'editoriale {e.get("data")} «{e.get("titolo", "")}»'
        nparole = len(str(e.get('titolo', '')).split())
        if not 6 <= nparole <= 8: (err if str(e.get('data', '')) >= DAL else avv).append(f'{dove}: titolo di {nparole} parole (6-8)')
        testo = '\n'.join(e.get('testo') or [])
        regole(e.get('titolo', '') + '\n' + testo, dove, e.get('data', ''))
        if testo.count('?') > 1: (err if str(e.get('data', '')) >= DAL else avv).append(f'{dove}: più di una domanda retorica')
        n = len(testo.split())
        if str(e.get('data', '')) >= DAL and not 450 <= n <= 800: avv.append(f'{dove}: {n} parole (previste 500-750)')
        if str(e.get('data', '')) >= DAL:
            r = RIEMPITIVI.findall(testo)
            if len(r) > 2: avv.append(f'{dove}: parole da riempitivo ripetute ({", ".join(r)})')
        if not e.get('fonti'): err.append(f'{dove}: senza fonti')
    if len(D.get('registro', [])) > 20: err.append(f'registro: {len(D["registro"])} righe (massimo 20)')

    if not isinstance(P, list): err.append('programmi.json deve essere un elenco')
    for p in P if isinstance(P, list) else []:
        for k in ('id', 'stato', 'bio', 'interna', 'estera', 'economia', 'fonti'):
            if k not in p: err.append(f'scheda {p.get("id")}: manca {k}')
        regole(' '.join(str(p.get(k, '')) for k in ('bio', 'interna', 'estera', 'economia')), f'scheda {p.get("id")}', D.get('aggiornato', ''))

    if avv:
        print('AVVISI (non bloccano):'); print('\n'.join('  ' + a for a in avv))
    if err:
        print('ERRORI:'); print('\n'.join('  ' + e for e in err)); return 1
    print('Tutto in ordine.'); return 0


if __name__ == '__main__':
    sys.exit(main())
