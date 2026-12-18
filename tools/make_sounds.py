# Generates Fou Play's board sounds (move, capture, notify) from scratch: damped sine "modes" for the wood,
# a filtered noise burst for the contact click, and a two-note chime. No recordings are used.
# Usage: python3 make_sounds.py OUTPUT_DIR   (needs numpy and scipy; writes move.wav, capture.wav, notify.wav)
# The page embeds these as 128 kbps mono MP3s.
import numpy as np, scipy.io.wavfile as wf, scipy.signal as sg
SR = 44100
rng = np.random.default_rng(7)

def t(n_ms): return np.arange(int(SR * n_ms / 1000)) / SR

def modes(spec, length_ms, detune=0.0):
    """Sum of exponentially damped sinusoids: spec = [(freq Hz, amp, decay ms)]."""
    tt = t(length_ms); y = np.zeros_like(tt)
    for f, a, tau in spec:
        f *= 1 + detune * rng.uniform(-1, 1)
        y += a * np.cos(2 * np.pi * f * tt + rng.uniform(-.4, .4)) * np.exp(-tt / (tau / 1000))
    return y

def click(length_ms, lo, hi, tau_ms):
    n = rng.standard_normal(int(SR * length_ms / 1000))
    b, a = sg.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
    n = sg.lfilter(b, a, n)
    return n * np.exp(-t(length_ms) / (tau_ms / 1000))

def attack(y, ms=0.6):
    n = int(SR * ms / 1000); y[:n] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n)); return y

def place(y, x, at_ms):
    i = int(SR * at_ms / 1000); y[i:i + len(x)] += x[:len(y) - i]; return y

def wood_knock(scale=1.0, bright=1.0):
    body = modes([(430, 1.0, 6.5), (612, .9, 6), (757, .65, 5), (905, .75 * bright, 4), (1180, .85 * bright, 3.2),
                  (1460, .45 * bright, 2.6), (1730, .35 * bright, 2.2), (98, .35, 10)], 160, detune=.01)
    c = click(160, 900, 4200, 1.0) * .8 * bright
    return attack((body + c) * scale)

def move():
    y = np.zeros(int(SR * .15)); y = place(y, wood_knock(), 0); return y

def capture():
    y = np.zeros(int(SR * .30))
    hit = modes([(1320, 1.0, 10), (1585, .85, 8), (1990, .6, 6), (2650, .35, 3.5), (3400, .15, 2), (180, .15, 10)], 200, detune=.01)
    hit = attack(hit + click(200, 1500, 6000, 1.5) * .9)
    y = place(y, hit, 0)
    y = place(y, wood_knock(scale=.42, bright=1.8), 33)
    return y

def notify():
    y = np.zeros(int(SR * .65))
    for at, f, a in [(0, 587.33, 1.0), (170, 880.0, .8)]:
        tt = t(480)
        tone = (np.sin(2 * np.pi * f * tt) + .18 * np.sin(2 * np.pi * 2 * f * tt) + .06 * np.sin(2 * np.pi * 3 * f * tt))
        env = (1 - np.exp(-tt / .004)) * np.exp(-tt / .11)
        y = place(y, a * tone * env, at)
    fade = int(SR * .03); y[-fade:] *= np.linspace(1, 0, fade)
    return y

TARGET_RMS = {'move': (0.1085, 60), 'capture': (0.1026, 60), 'notify': (0.2238, 300)}   # loudness over the first N ms

def rms_first(x, ms=60):
    s = np.argmax(np.abs(x) > .01); seg = x[s:s + int(SR * ms / 1000)]; return np.sqrt((seg ** 2).mean())

if __name__ == '__main__':
    import sys
    out = sys.argv[1]
    for name, fn in [('move', move), ('capture', capture), ('notify', notify)]:
        y = fn()
        target, ms = TARGET_RMS[name]
        y *= target / rms_first(y, ms)
        pk = np.abs(y).max()
        if pk > .95: y *= .95 / pk
        wf.write(f'{out}/{name}.wav', SR, (y * 32767).astype(np.int16))
        print(name, f'{len(y)/SR*1000:.0f} ms, peak {np.abs(y).max():.2f}')
