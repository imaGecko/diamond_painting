from PIL import Image
from typing import Any, Dict, cast
from oklab_lite import RGB
from colours import find_nearest_dmc
import numpy as np

def create_sample_image() -> Image.Image:
    print("Creating sample image")
    w = 512
    h = 512
    im = Image.new("RGB", (w,h))
    for x in range(w):
        for y in range(h):
            im.putpixel((x,y),(x%256, y%256, (x+y)%256))
    return im

def convert_np(im:Image.Image) -> Image.Image:
    print("Converting image")
    if im.mode != "RGB": raise Exception(f"Expected RGB image, got {im.mode} instead")
    arr = np.asarray(im, dtype=np.uint8)
    h,w,_ = arr.shape
    flat = arr.reshape(-1, 3) #rgb array
    unique_c = np.unique(flat, axis=0) #all rgb values
    unique_mapped = [find_nearest_dmc(c) for c in unique_c]
    print(len(unique_mapped))
    print("Done")
    return im

def convert_quantized(im: Image.Image) -> Image.Image:
    """
    Convert a P-mode (palette) image to nearest DMC colors by remapping the palette.
    Pixels remain indices; only the palette changes.
    """
    print("Converting palette")
    if im.mode != "P":
        raise Exception(f"Expected P image, got {im.mode} instead")

    im = im.copy()  # avoid modifying original

    palette = im.getpalette()  # flat list: [R0,G0,B0,R1,G1,B1,...]
    if palette is None:
        raise Exception(f"Palette is empty, check quantization")
    
    for i in range(len(palette)//3):
        r, g, b = palette[i*3:i*3+3]
        key = (r, g, b)
        _, _, colour = find_nearest_dmc(key)
        new_r, new_g, new_b = colour["rgb"]
        palette[i*3:i*3+3] = [new_r, new_g, new_b]

    im.putpalette(palette)
    print("Done")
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
    quantized = sample.quantize(colors=50)
    quantized.save("images/quantized.png")
    converted = convert_quantized(quantized)
    converted.save("images/converted_quantized.png")
    direct = convert(sample)
    direct.save("images/converted.png")
