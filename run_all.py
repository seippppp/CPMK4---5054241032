"""Menjalankan eksperimen lengkap atau demo inpainting dengan citra dan mask baru."""

import argparse
import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "models" / "big-lama.pt"
MODEL_URL = (
    "https://huggingface.co/okaris/simple-lama/resolve/"
    "d5706085cdbdd5eb72503fdcd9fa648e952cfa53/big-lama.pt"
)
MODEL_SHA256 = "7ba7aa7ac37a4d41fdbbeba3a2af7ead18058552997e3a3cd1a3b2210c9e6b4c"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ensure_model():
    """Unduh bobot yang identik dengan bobot eksperimen jika belum tersedia."""
    if MODEL.is_file():
        if sha256(MODEL) != MODEL_SHA256:
            raise ValueError(f"SHA-256 bobot LaMa tidak sesuai: {MODEL}")
        return MODEL

    MODEL.parent.mkdir(parents=True, exist_ok=True)
    print("Mengunduh bobot LaMa (sekitar 206 MB)...", flush=True)
    with tempfile.NamedTemporaryFile(dir=MODEL.parent, suffix=".part", delete=False) as file:
        temporary = Path(file.name)
        try:
            with urlopen(MODEL_URL, timeout=120) as response:
                shutil.copyfileobj(response, file)
        except BaseException:
            file.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        if sha256(temporary) != MODEL_SHA256:
            raise ValueError("SHA-256 bobot hasil unduhan tidak sesuai.")
        temporary.replace(MODEL)
    finally:
        temporary.unlink(missing_ok=True)
    return MODEL


def load_lama(model_path, device):
    import torch

    return torch.jit.load(str(model_path), map_location=device).eval()


def inpaint_lama(img, mask, model, device):
    import torch
    import torch.nn.functional as F

    h, w = mask.shape
    pad = (0, -w % 8, 0, -h % 8)
    with torch.inference_mode():
        x = torch.from_numpy(img).permute(2, 0, 1)[None].float() / 255
        m = torch.from_numpy(mask)[None, None].float() / 255
        x = F.pad(x, pad, mode="replicate").to(device)
        m = F.pad(m, pad, mode="replicate").to(device)
        pred = model(x, m)[0, :, :h, :w].permute(1, 2, 0)
        return (pred.clamp(0, 1) * 255).round().byte().cpu().numpy().copy()


def run_notebook(workdir=ROOT):
    """Jalankan sel notebook secara berurutan dengan backend grafik noninteraktif."""
    import matplotlib
    import IPython.display
    import pandas as pd

    matplotlib.use("Agg", force=True)
    notebook = json.loads((ROOT / "inpainting.ipynb").read_text(encoding="utf-8-sig"))
    previous_dir = Path.cwd()
    previous_display = IPython.display.display

    def display_table(*items, **kwargs):
        for item in items:
            if isinstance(item, (pd.DataFrame, pd.Series)):
                print(item.to_string())

    scope = {"__name__": "__main__"}
    try:
        os.chdir(workdir)
        IPython.display.display = display_table
        for index, cell in enumerate(notebook["cells"], 1):
            if cell["cell_type"] == "markdown":
                heading = "".join(cell["source"]).splitlines()
                if heading:
                    print(heading[0], flush=True)
            elif cell["cell_type"] == "code":
                source = "".join(cell["source"])
                exec(compile(source, f"inpainting.ipynb:cell {index}", "exec"), scope)
    finally:
        IPython.display.display = previous_display
        os.chdir(previous_dir)


def run_demo(image_path, mask_path, radius, output, model_path):
    """Jalankan ketiga metode pada gambar dan mask biner dari dosen."""
    import csv
    import platform
    from time import perf_counter

    import cv2
    import numpy as np
    import torch
    from matplotlib.figure import Figure
    from PIL import Image, ImageOps
    from pillow_heif import register_heif_opener

    register_heif_opener()
    np.random.seed(42)
    cv2.setRNGSeed(42)
    torch.manual_seed(42)

    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    with Image.open(mask_path) as source:
        mask_image = ImageOps.exif_transpose(source).convert("L")
    if image.size != mask_image.size:
        raise ValueError("Ukuran citra dan mask harus sama.")
    image.thumbnail((768, 768))
    mask_image = mask_image.resize(image.size, Image.Resampling.NEAREST)
    asli = np.array(image)
    mask = np.where(np.array(mask_image) >= 128, 255, 0).astype(np.uint8)
    if not mask.any() or mask.all():
        raise ValueError("Mask harus memiliki area putih yang diisi dan area hitam sebagai konteks.")

    rusak = asli.copy()
    rusak[mask > 0] = 0
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = load_lama(model_path, device)
    methods = {
        "telea": lambda img, m: cv2.inpaint(img, m, radius, cv2.INPAINT_TELEA),
        "navier_stokes": lambda img, m: cv2.inpaint(img, m, radius, cv2.INPAINT_NS),
        "lama": lambda img, m: inpaint_lama(img, m, model, device),
    }
    output.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rusak).save(output / "input.png")
    Image.fromarray(mask).save(output / "mask.png")
    hasil = {}
    times = []
    for name, method in methods.items():
        method(rusak, mask)  # pemanasan
        start = perf_counter()
        prediction = method(rusak, mask)
        seconds = perf_counter() - start
        prediction[mask == 0] = asli[mask == 0]
        Image.fromarray(prediction).save(output / f"{name}.png")
        hasil[name] = prediction
        hardware = torch.cuda.get_device_name() if name == "lama" and device == "cuda" else (
            "CPU " + (platform.processor() or platform.machine())
        )
        times.append((name, radius if name != "lama" else "", seconds, hardware))
        print(f"{name}: {seconds:.4f} detik")

    with (output / "waktu.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["metode", "radius", "detik", "perangkat"])
        writer.writerows(times)

    x, y, w, h = cv2.boundingRect(mask)
    margin = max(1, min(w, h) // 5)
    zoom = np.s_[max(0, y-margin):y+h+margin, max(0, x-margin):x+w+margin]
    figure = Figure(figsize=(15, 6))
    axes = figure.subplots(2, 5)
    columns = [("Input", rusak), *[(name.replace("_", " ").title(), img)
                                   for name, img in hasil.items()], ("Citra masukan", asli)]
    for i, (label, img) in enumerate(columns):
        axes[0, i].set_title(label)
        axes[0, i].imshow(img)
        axes[1, i].imshow(img[zoom])
    for ax in axes.flat:
        ax.axis("off")
    figure.tight_layout()
    figure.savefig(output / "perbandingan.png", dpi=150)
    print(f"Hasil demo: {output.resolve()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download-model", action="store_true", help="Unduh/verifikasi bobot LaMa saja")
    parser.add_argument("--image", type=Path, help="Citra baru untuk demo")
    parser.add_argument("--mask", type=Path, help="Mask putih pada area yang akan diisi")
    parser.add_argument("--radius", type=int, default=3, help="Radius Telea dan Navier-Stokes pada demo")
    parser.add_argument("--output", type=Path, default=ROOT / "hasil" / "demo", help="Folder hasil demo")
    args = parser.parse_args()
    if bool(args.image) != bool(args.mask):
        parser.error("--image dan --mask harus diberikan bersama.")
    if args.radius < 1:
        parser.error("--radius minimal 1.")
    if args.download_model and args.image:
        parser.error("--download-model digunakan tanpa argumen demo.")

    model_path = ensure_model()
    if args.download_model:
        print(f"Bobot LaMa siap: {model_path}")
    elif args.image:
        run_demo(args.image, args.mask, args.radius, args.output, model_path)
    else:
        run_notebook()


if __name__ == "__main__":
    main()
