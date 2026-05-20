from PIL import Image

img = Image.open("photo.jpg").convert("RGB")
w, h = img.size
small = img.resize((w//4, h//4), Image.Resampling.BICUBIC)

methods = {
    "nearest": Image.Resampling.NEAREST,
    "bilinear": Image.Resampling.BILINEAR,
    "bicubic": Image.Resampling.BICUBIC,
}

for name, method in methods.items():
    up = small.resize((w, h), method)
    up.save(f"resized_{name}.jpg", quality=95)