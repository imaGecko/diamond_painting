from PIL import Image
from typing import Dict, cast
from oklab_lite import RGB
from colours import find_nearest_dmc

def create_sample_image() -> Image.Image:
    print("Creating sample image")
    w = 1024
    h = 1024
    im = Image.new("RGB", (w,h))
    for x in range(w):
        for y in range(h):
            im.putpixel((x,y),(x%256, y%256, (x+y)%256))
    return im

def convert(im:Image.Image) -> Image.Image:
    print("Converting image")
    if im.mode != "RGB": raise Exception(f"Expected RGB image, got {im.mode} instead")

    nearest_cache:Dict[RGB,RGB] = dict()
    im = im.copy()
    pixels = im.load()
    if pixels == None: raise Exception("Image is empty")
    (w,h) = im.size

    last_progress = 0
    for x in range(w):
        progress = int((x/w)*100)
        if progress >= last_progress + 10:
            print(f"{progress}%")
            last_progress = progress

        for y in range(h):
            pixel = cast(RGB, pixels[x,y])
            if pixel not in nearest_cache:
                _, _, colour = find_nearest_dmc(pixel)
                nearest_cache[pixel] = colour["rgb"]

            pixels[x,y] = nearest_cache[pixel]

    print("Done")
    return im

if __name__ == "__main__":
    sample = create_sample_image()
    sample.save("images/sample.png")
    converted = convert(sample)
    converted.save("images/converted.png")

