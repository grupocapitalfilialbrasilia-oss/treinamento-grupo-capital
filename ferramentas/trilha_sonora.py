"""Trilha sonora original das aulas e mixagem com a voz.

Tudo é sintetizado aqui (sem música de terceiros): acordes suaves e notas de piano em ré maior.
  - camada calma: toca a aula inteira;
  - camada de crescimento: entra aos poucos no fim da aula.
A música baixa sozinha quando a voz fala (ducking) e volta nas pausas.
"""
import numpy as np

SR = 44100
ACORDE_S = 4.0  # segundos por acorde
# baixo, acorde e notas da melodia (MIDI)
ACORDES = [
    (38, (57, 62, 64, 66), (74, 69, 78, 76)), (35, (54, 59, 62, 69), (74, 71, 78, 69)),
    (43, (55, 59, 62, 66), (71, 74, 78, 79)), (33, (57, 59, 64, 69), (76, 71, 69, 73)),
    (38, (57, 61, 62, 66), (78, 74, 69, 73)), (42, (54, 57, 61, 64), (73, 76, 69, 78)),
    (43, (55, 59, 62, 69), (74, 81, 78, 71)), (33, (55, 57, 61, 64), (73, 76, 79, 69)),
]
MUSICA_PAUSA_DB, MUSICA_FALA_DB, VOZ_DB = -22.0, -29.0, -15.0


def _hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def _db(v):
    return 10 ** (v / 20)


def _rms(x):
    return float(np.sqrt(np.mean(np.square(x)) + 1e-12))


def _soma(dest, onda, ini):
    """Soma dando a volta no fim, para o trecho repetir sem emenda."""
    np.add.at(dest, (np.arange(len(onda)) + int(ini * SR)) % len(dest), onda)


def _pad(notas, dur, brilho):
    t = np.arange(int(dur * SR)) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    out = np.zeros(len(t))
    for n in notas:
        for desaf in (-0.05, 0.04):
            f = _hz(n + desaf)
            for h in range(1, 6):
                out += np.sin(2 * np.pi * f * h * t + n * h) * brilho ** (h - 1) / h
    return out * env / len(notas)


def _piano(n, forca, dur=3.2):
    t = np.arange(int(dur * SR)) / SR
    f = _hz(n)
    out = sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (1.1 + 0.9 * h)) / h ** 1.6 for h in range(1, 6))
    out *= np.minimum(t / 0.012, 1) * np.minimum((dur - t) / 0.2, 1)
    return out * forca


def camadas():
    """Devolve (calma, crescimento), do mesmo tamanho e no mesmo compasso."""
    total = int(len(ACORDES) * 2 * ACORDE_S * SR)
    calma, cresce = np.zeros(total), np.zeros(total)
    for k in range(len(ACORDES) * 2):
        baixo, notas, mel = ACORDES[k % len(ACORDES)]
        t0 = k * ACORDE_S
        _soma(calma, _pad(notas, ACORDE_S * 1.6, 0.35) * 0.5, t0)
        _soma(calma, _pad((baixo, baixo + 12), ACORDE_S * 1.5, 0.25) * 0.32, t0)
        for j, passo in enumerate((0.5, 2.5) if k % 2 else (1.0,)):
            _soma(calma, _piano(mel[(j + k // 8) % 4], 0.16), t0 + passo)
        _soma(cresce, _pad([n + 12 for n in notas], ACORDE_S * 1.5, 0.4) * 0.4, t0)
        _soma(cresce, _pad((baixo, baixo + 12, baixo + 19), ACORDE_S * 1.4, 0.4) * 0.4, t0)
        for j in range(8):
            _soma(cresce, _piano(mel[j % 4] + (12 if j == 4 else 0), 0.15 + 0.02 * j), t0 + j * 0.5)
    ref = _rms(calma)
    return calma / ref, cresce / ref


def respiro(dur, semente):
    """Inspiração leve e curta: ruído filtrado que cresce e para antes da fala."""
    rng = np.random.default_rng(semente)
    n = int(dur * SR)
    esp = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    forma = sum(a * np.exp(-((f - c) / w) ** 2) for c, w, a in ((900, 450, .7), (1900, 600, 1), (3300, 900, .6), (5600, 1800, .3)))
    x = np.fft.irfft(esp * forma, n)
    t = np.linspace(0, 1, n)
    x *= np.sin(np.pi * t ** 1.4) ** 1.5
    return x / _rms(x)


def _suaviza(alvo, passo, sobe_s, desce_s):
    out, y = np.empty(len(alvo)), alvo[0]
    for i, a in enumerate(alvo):
        y += (a - y) * (1 - np.exp(-passo / (sobe_s if a > y else desce_s)))
        out[i] = y
    return out


def mixar(voz, falando, cresce_de, camadas_=None):
    """voz: sinal mono em SR; falando: lista de (início, fim) em segundos; cresce_de: segundo em que a trilha começa a crescer."""
    calma, cresce = camadas_ or camadas()
    n, passo = len(voz), 0.02
    quadros = np.arange(0, n / SR + passo, passo)
    alvo = np.full(len(quadros), MUSICA_PAUSA_DB)
    for a, b in falando:
        alvo[(quadros >= a - 0.25) & (quadros <= b)] = MUSICA_FALA_DB
    ganho = _db(_suaviza(alvo, passo, 0.45, 0.12))
    nivel = np.clip((quadros - cresce_de) / max(n / SR - 6 - cresce_de, 1), 0, 1)
    fade = np.clip(quadros / 1.2, 0, 1) * np.clip((n / SR - quadros) / 3.5, 0, 1)
    t = np.arange(n) / SR
    g1 = np.interp(t, quadros, ganho * fade * (1 + 0.25 * nivel))
    g2 = np.interp(t, quadros, ganho * fade * nivel)
    voltas = n // len(calma) + 1
    mus = np.tile(calma, voltas)[:n] * g1 + np.tile(cresce, voltas)[:n] * g2 * 0.8
    mix = voz + mus
    lim, a = 0.55, np.abs(mix)  # limitador suave, só nos picos
    return np.where(a > lim, np.sign(mix) * (lim + (0.86 - lim) * np.tanh((a - lim) / (0.86 - lim))), mix)
