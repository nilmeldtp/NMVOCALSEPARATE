import shutil, subprocess, sys, threading, uuid, webbrowser
from pathlib import Path
import imageio_ffmpeg
from flask import Flask, abort, jsonify, request, send_file, send_from_directory

BASE = Path(__file__).parent
JOBS = BASE / "saidas"
MODELS = {"2": "htdemucs", "4": "htdemucs", "6": "htdemucs_6s"}
jobs = {}
lock = threading.Lock()  # uma separação por vez, para não estourar a memória
app = Flask(__name__, static_folder=str(BASE / "static"))
app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024

def separar(job_id, origem, modo):
    job = jobs[job_id]
    pasta = origem.parent
    with lock:
        try:
            job["status"] = "Preparando o áudio"
            wav = pasta / "entrada.wav"
            subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-i", str(origem),
                            "-ar", "44100", "-ac", "2", str(wav)], check=True, capture_output=True)
            job["status"] = "Separando com IA (pode levar vários minutos)"
            modelo = MODELS[modo]
            cmd = [sys.executable, "-m", "demucs", "-n", modelo, "--int24",
                   "--clip-mode", "rescale", "-o", str(pasta), str(wav)]
            if modo == "2":
                cmd[5:5] = ["--two-stems", "vocals"]
            with open(pasta / "log.txt", "w", encoding="utf-8") as log:
                subprocess.run(cmd, check=True, stdout=log, stderr=log)
            job["pistas"] = sorted(p.stem for p in (pasta / modelo / "entrada").glob("*.wav"))
            job["dir"] = pasta / modelo / "entrada"
            shutil.make_archive(str(pasta / "pistas"), "zip", job["dir"])
            job["status"] = "pronto"
        except Exception as e:
            print(e)
            job["status"] = "erro"

@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.post("/separar")
def enviar():
    f = request.files.get("audio")
    modo = request.form.get("modo", "2")
    if not f or modo not in MODELS:
        abort(400)
    job_id = uuid.uuid4().hex[:10]
    pasta = JOBS / job_id
    pasta.mkdir(parents=True)
    origem = pasta / ("original" + Path(f.filename).suffix.lower())
    f.save(origem)
    jobs[job_id] = {"status": "Na fila"}
    threading.Thread(target=separar, args=(job_id, origem, modo), daemon=True).start()
    return jsonify(id=job_id)

@app.get("/status/<job_id>")
def status(job_id):
    j = jobs.get(job_id) or abort(404)
    return jsonify(status=j["status"], pistas=j.get("pistas", []))

@app.get("/pista/<job_id>/<nome>")
def pista(job_id, nome):
    j = jobs.get(job_id) or abort(404)
    if nome not in j.get("pistas", []):
        abort(404)
    return send_file(j["dir"] / f"{nome}.wav", download_name=f"{nome}.wav")

@app.get("/zip/<job_id>")
def zipar(job_id):
    if jobs.get(job_id, {}).get("status") != "pronto":
        abort(404)
    return send_file(JOBS / job_id / "pistas.zip", as_attachment=True, download_name="NMSTEMS.zip")

if __name__ == "__main__":
    threading.Timer(1.5, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(host="127.0.0.1", port=5000)
