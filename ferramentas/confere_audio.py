#!/usr/bin/env python3
"""Confere os áudios: (1) notas e posições contra o MIDI que o próprio Verovio exporta da partitura; (2) MP3: duração, volume e notas presentes no som."""
import sys, os, json, subprocess, tempfile, glob
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import audio, partitura
from audio import RAIZ, le_midi
def notas_midi(arq):
    ev, bpm = le_midi(arq); on = {}; r = []
    for t, s, a, b in ev:
        k = (s & 15, a)
        if s >> 4 == 9 and b: on.setdefault(k, []).append(t)
        elif s >> 4 in (8, 9) and on.get(k): r.append((on[k].pop(0) * bpm / 60, t * bpm / 60, k[1], k[0]))
    return sorted(r)
def a_partitura(p, cap):
    """notas do meu plano, sem swing nem repetição, x MIDI do Verovio"""
    p2 = partitura.Partitura(p.id, **{k: getattr(p, k) for k in ('t','b','h','l','lb','key','meter','pick','livre','notime','bpl')}, tempo='iguais')
    for vs in p2.parsed:
        for vv in vs:
            for b in vv:
                for e in b: e['arp'] = False
    pl = audio.plano(p2, '1'); mei = p2.mei()
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.mei', 'w').write(mei)
        subprocess.run([partitura.VRV, '-r', partitura.VRV_DIR + '/data', '-t', 'midi', '-o', d + '/a.mid', d + '/a.mei'], capture_output=True)
        v = notas_midi(d + '/a.mid')
    grace = any(e['grace'] for vs in p2.parsed for vv in vs for b in vv for e in b)
    livre = p.livre
    a = sorted((round(n[0], 1), n[2]) for n in pl[2] if n[4] != 9); b = sorted((round(x[0], 1), x[2]) for x in v)
    if any(e['kind'] == 'x' for vs in p2.parsed for vv in vs for bb in vv for e in bb): return None, 'x'
    if grace or livre: # só a sequência de alturas
        from collections import Counter
        return Counter(x[1] for x in a) == Counter(x[1] for x in b), 'alturas'
    # as duas mãos na mesma tecla viram uma nota só no meu MIDI: compara conjuntos (altura, posição)
    g = lambda q: round(q * 24) / 24
    a = {(n[2], round(g(n[0]), 2)) for n in pl[2]}; b = {(x[2], round(g(x[0]), 2)) for x in v}
    return a == b, 'tudo'
def som(r):
    x = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f"{RAIZ}/{r['mp3']}", '-f', 'f32le', '-ac', '1', '-ar', '11025', '-'], capture_output=True).stdout
    x = np.frombuffer(x, 'f4'); dur = len(x) / 11025; rms = float(np.sqrt((x ** 2).mean()))
    ev, bpm = le_midi(f"{RAIZ}/{r['midi']}")
    ons = [(t + audio.INICIO, a, s & 15) for t, s, a, b in ev if s >> 4 == 9 and b]
    N = 4096; w = np.hanning(N); ach = tot = 0
    for t, m, ch in ons:
        if ch == 9: continue
        i = int((t + .03) * 11025); y = x[i:i+N]
        if len(y) < N: y = np.pad(y, (0, N - len(y)))
        S = np.abs(np.fft.rfft(y * w)); f = 440 * 2 ** ((m - 69) / 12)
        def en(f): k = f * N / 11025; a, b = int(k * .985), int(np.ceil(k * 1.015)) + 1; return S[a:b].max() if b < len(S) else 0
        # a nota escrita tem de soar mais forte que as vizinhas de semitom que não estão escritas
        soa = {q for u, q, _ in ons if -1.2 < u - t < .35}
        F_ = lambda f: en(f) + en(2 * f) + en(3 * f)
        viz = [v for v in (m - 1, m + 1) if not any((v - q) % 12 in (0, 7) for q in soa)]
        if not viz: continue
        e0 = F_(f); tot += len(viz); ach += sum(e0 > 1.5 * F_(440 * 2 ** ((v - 69) / 12)) for v in viz)
    return dict(id=r['id'], ok_dur=abs(dur - r['dur']) < .15, tot=tot, rms=rms, pico=float(np.abs(x).max()), frac=ach / tot if tot else 1)
def j(x):
    p, cap = x
    try: return p.id, *a_partitura(p, cap)
    except Exception as e: return p.id, False, repr(e)
if __name__ == '__main__':
    R = json.load(open(f'{RAIZ}/build/audio.json')); L = audio.lista()
    assert [r['id'] for r in R] == [x[0].id for x in L]
    with ProcessPoolExecutor(4) as ex:
        A = list(ex.map(j, [(x[0], x[1]) for x in L], chunksize=8)); B = list(ex.map(som, R, chunksize=8))
    from collections import Counter
    print('MIDI x Verovio:', Counter((a[1], a[2] if len(a[2]) < 12 else 'erro') for a in A)); print([a for a in A if a[1] is False][:20])
    print('MP3: duração errada', [b['id'] for b in B if not b['ok_dur']], '| rms min/max', round(min(b['rms'] for b in B), 3), round(max(b['rms'] for b in B), 3), '| pico max', round(max(b['pico'] for b in B), 2))
    print('notas audíveis: média', round(np.mean([b['frac'] for b in B]), 4), sum(b['tot'] for b in B), 'comparações; piores', sorted((round(float(b['frac']), 2), b['id']) for b in B)[:12])
