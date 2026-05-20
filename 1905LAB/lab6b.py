from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
img = Image.open("photo.jpg").convert("L")
arr = np.asarray(img).astype(np.float32)
imin, imax = arr.min(), arr.max()
out = (arr - imin) / (imax - imin) * 255
out = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(out).save("contrast_stretched.png")
plt.hist(arr.ravel(), bins=256)
plt.title("Original grayscale histogram")
plt.xlabel("Intensity")
plt.ylabel("Pixel count")
plt.savefig("histogram.png", dpi=150, bbox_inches="tight")