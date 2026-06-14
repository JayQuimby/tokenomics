from flask import Flask, render_template, jsonify

app = Flask(__name__)

MODEL_LIBRARY = [
    {"name": "gpt-oss-20b", "total": "20.9", "active": "3.6", "layers": "24", "dmodel": "2880", "kvHeads": "8", "headDim": "64", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "gpt-oss-120b", "total": "116.8", "active": "5.1", "layers": "36", "dmodel": "2880", "kvHeads": "8", "headDim": "64", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Gemma 4 26B-A4B *", "total": "26", "active": "4", "layers": "30", "dmodel": "2304", "kvHeads": "4", "headDim": "256", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Gemma 3 27B", "total": "27", "active": "27", "layers": "62", "dmodel": "5376", "kvHeads": "16", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Gemma 3 12B", "total": "12", "active": "12", "layers": "48", "dmodel": "3840", "kvHeads": "8", "headDim": "256", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Mistral Small 3.2 24B", "total": "24", "active": "24", "layers": "40", "dmodel": "5120", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Nemotron 3 Nano 31B-A5B *", "total": "31.6", "active": "5", "layers": "4", "dmodel": "4096", "kvHeads": "8", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Nemotron 3 Super 120B-A12B *", "total": "120", "active": "12", "layers": "8", "dmodel": "4096", "kvHeads": "8", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Nemotron 3 Ultra 550B-A55B *", "total": "550", "active": "55", "layers": "12", "dmodel": "8192", "kvHeads": "8", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "LFM2-8B-A1B *", "total": "8.3", "active": "1.5", "layers": "24", "dmodel": "2048", "kvHeads": "8", "headDim": "64", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "Llama 3.3 70B", "total": "70.6", "active": "70.6", "layers": "80", "dmodel": "8192", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp8", "kvOvr": "0"},
    {"name": "Llama 3.1 8B", "total": "8", "active": "8", "layers": "32", "dmodel": "4096", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp8", "kvOvr": "0"},
    {"name": "Qwen3-235B-A22B (MoE)", "total": "235", "active": "22", "layers": "94", "dmodel": "4096", "kvHeads": "4", "headDim": "128", "prec": "fp8", "kvPrec": "fp8", "kvOvr": "0"},
    {"name": "Qwen3-32B", "total": "32.8", "active": "32.8", "layers": "64", "dmodel": "5120", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp8", "kvOvr": "0"},
    {"name": "DeepSeek-R1 671B (MoE, MLA)", "total": "671", "active": "37", "layers": "61", "dmodel": "7168", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "70272"},
    {"name": "Kimi K2 (1T MoE, MLA)", "total": "1000", "active": "32", "layers": "61", "dmodel": "7168", "kvHeads": "64", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "70272"},
    {"name": "Kimi K2.7-Code * (INT4, MLA)", "total": "1000", "active": "32", "layers": "61", "dmodel": "7168", "kvHeads": "64", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "70272"},
    {"name": "MiniMax M2.7 (230B-A10B)", "total": "229.9", "active": "10", "layers": "62", "dmodel": "3072", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "MiniMax M3 * (GQA+MSA)", "total": "230", "active": "10", "layers": "62", "dmodel": "3072", "kvHeads": "8", "headDim": "128", "prec": "fp8", "kvPrec": "fp16", "kvOvr": "0"},
    {"name": "DeepSeek V4 Pro * (1.6T, FP4)", "total": "1600", "active": "49", "layers": "61", "dmodel": "7168", "kvHeads": "8", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "21000"},
    {"name": "DeepSeek V4 Flash * (FP4)", "total": "284", "active": "13", "layers": "48", "dmodel": "6144", "kvHeads": "8", "headDim": "128", "prec": "fp4", "kvPrec": "fp16", "kvOvr": "16000"},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/presets")
def presets():
    return jsonify(MODEL_LIBRARY)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=False)
