from PIL import Image
img = Image.open("photo.jpg").convert("RGB")
img.save("photo_original.png")
img.save("photo_jpeg50.jpg", quality=50)
img.save("photo_jpeg10.jpg", quality=10)