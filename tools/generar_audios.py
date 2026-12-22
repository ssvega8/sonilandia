#!/usr/bin/env python3
"""Genera los audios de Sonilandia con Google Cloud Text-to-Speech.

Uso:
  python3 tools/generar_audios.py --muestras            # muestras de varias voces de España
  python3 tools/generar_audios.py --voz es-ES-Chirp3-HD-Leda   # genera todo en audio/

La lista de frases sale de la propia app (allPhrases() en index.html), que se
ejecuta en un navegador sin interfaz. La clave de API la añade el proxy del
entorno a las peticiones a texttospeech.googleapis.com (cabecera x-goog-api-key).
"""
import argparse, base64, hashlib, json, os, subprocess, sys, concurrent.futures as cf
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://texttospeech.googleapis.com/v1/text:synthesize"
CA = "/root/.ccr/ca-bundle.crt"

SAMPLE_VOICES = [
    "es-ES-Chirp3-HD-Leda", "es-ES-Chirp3-HD-Aoede", "es-ES-Chirp3-HD-Kore", "es-ES-Chirp3-HD-Zephyr",
    "es-ES-Neural2-A", "es-ES-Neural2-E", "es-ES-Chirp3-HD-Puck", "es-ES-Neural2-F",
]
SAMPLE_TEXT = "¡Hola! ¿Jugamos con los sonidos? ¿Qué palabra rima con gato? ¡Muy bien! Ca. Ba. Llo. Caballo."


def phrases():
    js = """
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://%s/index.html'); console.log(JSON.stringify(await p.evaluate(() => allPhrases()))); await b.close(); })();
""" % ROOT
    out = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def synth(text, voice, rate=0.92):
    body = {
        "input": {"text": text},
        "voice": {"languageCode": "es-ES", "name": voice},
        "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate, "sampleRateHertz": 24000},
    }
    import ssl
    ctx = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else None
    req = urllib.request.Request(API, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": "dummy-replaced-by-proxy"})
    with urllib.request.urlopen(req, context=ctx, timeout=60) as r:
        return base64.b64decode(json.load(r)["audioContent"])


def is_syllable(t):
    return len(t) <= 4 and " " not in t and t.isalpha()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--muestras", action="store_true")
    ap.add_argument("--voz")
    a = ap.parse_args()
    if a.muestras:
        d = os.path.join(ROOT, "..", "muestras-google"); os.makedirs(d, exist_ok=True)
        for v in SAMPLE_VOICES:
            try:
                open(os.path.join(d, v + ".mp3"), "wb").write(synth(SAMPLE_TEXT, v)); print("ok", v)
            except Exception as e:
                print("fallo", v, e)
        return
    if not a.voz:
        sys.exit("Indica --voz o --muestras")
    out = os.path.join(ROOT, "audio"); os.makedirs(out, exist_ok=True)
    items = phrases()
    files = {}

    def job(t):
        name = hashlib.sha1((a.voz + "|" + t).encode()).hexdigest()[:12] + ".mp3"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            # sílabas sueltas: un poco más lentas y con punto para que se pronuncien enteras
            data = synth(t + "." if is_syllable(t) else t, a.voz, 0.85 if is_syllable(t) else 0.92)
            open(path, "wb").write(data)
        return t, name

    with cf.ThreadPoolExecutor(6) as ex:
        for i, (t, name) in enumerate(ex.map(job, items), 1):
            files[t] = name
            if i % 100 == 0: print(i, "/", len(items))
    # borra audios que ya no se usan
    keep = set(files.values())
    for f in os.listdir(out):
        if f.endswith(".mp3") and f not in keep: os.remove(os.path.join(out, f))
    json.dump({"voice": a.voz, "files": files}, open(os.path.join(out, "index.json"), "w"), ensure_ascii=False, indent=0)
    print("listo:", len(files), "audios")


if __name__ == "__main__":
    main()
