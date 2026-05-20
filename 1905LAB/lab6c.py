from PIL import Image, ImageFilter
img = Image.open("photo.jpg").convert("RGB")
blurred = img.filter(ImageFilter.GaussianBlur(radius=2))
sharpened = img.filter(ImageFilter.SHARPEN)
blurred.save("blurred.jpg", quality=95)
sharpened.save("sharpened.jpg", quality=95)