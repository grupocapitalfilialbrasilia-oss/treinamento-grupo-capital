"""Voz da Sarah: fala brasileira do Kokoro (pf_dora, pt-br) com o timbre escolhido pelo Grupo Capital DF.

O timbre é aplicado pelo conversor do OpenVoice V2 (licença MIT); os dois vetores ficam em timbre-sarah.npz.
Precisa de: pip install kokoro-onnx torch librosa huggingface_hub soundfile inflect unidecode eng_to_ipa pypinyin jieba cn2an
  - KOKORO_DIR (padrão /tmp/kmodel): kokoro-v1.0.onnx e voices-v1.0.bin
    (github.com/thewh1teagle/kokoro-onnx, releases model-files-v1.0)
  - OPENVOICE_DIR (padrão /tmp/openvoice): clone de github.com/myshell-ai/OpenVoice. Em versões novas do
    PyTorch, apague as linhas "@torch.jit.script".
"""
import os, sys


class Voz:
    def __init__(self, velocidade, threads=0):
        import numpy as np
        import torch
        from huggingface_hub import hf_hub_download
        from kokoro_onnx import Kokoro
        sys.path.insert(0, os.environ.get("OPENVOICE_DIR", "/tmp/openvoice"))
        from openvoice.api import OpenVoiceBaseClass, ToneColorConverter
        if threads:
            torch.set_num_threads(threads)
        kdir = os.environ.get("KOKORO_DIR", "/tmp/kmodel")
        self.k = Kokoro(os.path.join(kdir, "kokoro-v1.0.onnx"), os.path.join(kdir, "voices-v1.0.bin"))
        if threads:
            import onnxruntime as ort
            op = ort.SessionOptions()
            op.intra_op_num_threads = threads
            self.k.sess = ort.InferenceSession(os.path.join(kdir, "kokoro-v1.0.onnx"), op, providers=["CPUExecutionProvider"])
        r = "myshell-ai/OpenVoiceV2"
        self.c = ToneColorConverter.__new__(ToneColorConverter)
        OpenVoiceBaseClass.__init__(self.c, hf_hub_download(r, "converter/config.json"), device="cpu")
        self.c.watermark_model = None
        self.c.load_ckpt(hf_hub_download(r, "converter/checkpoint.pth"))
        d = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "timbre-sarah.npz"))
        self.origem, self.alvo = torch.tensor(d["origem"]), torch.tensor(d["alvo"])
        self.vel = velocidade

    def dizer(self, texto, sr_saida):
        """Devolve o áudio mono da frase em sr_saida."""
        import tempfile
        import librosa
        import numpy as np
        import soundfile as sf
        w, sr = self.k.create(texto, voice="pf_dora", speed=self.vel, lang="pt-br", trim=False)
        folga = np.zeros(sr // 4, dtype=w.dtype)  # sem folga, o conversor estraga a primeira consoante
        w = np.concatenate([folga, w, folga])
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            sf.write(f.name, w, sr)
            y = self.c.convert(f.name, self.origem, self.alvo, tau=0.1)
        return librosa.resample(y.astype("float64"), orig_sr=self.c.hps.data.sampling_rate, target_sr=sr_saida)
