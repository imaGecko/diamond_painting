from typing import Tuple
from oklab_lite import RGB, Oklab, rgb_to_oklab, delta_e, hex_code_to_rgb
from data_loader import DMC, Colour, Palette, load_data

data = load_data()

def find_nearest(c:Oklab, palette: Palette) -> Tuple[DMC, float, Colour]:
    '''
    Finds the colour of a given palette that is the closest match of the given colour c. The colour is matched by finding the minimum delta e.
    
    :param c: Colours to match with the given palette
    :type c: Oklab
    :param palette: Palette to match given colour to
    :type palette: Palette
    :return: dmc code of matched colour, delta e of c and matched colour, matched colour
    :rtype: Tuple[DMC, float, Colour]
    '''
    code, nearest = min(
        palette.items(),
        key=lambda item: delta_e(c, item[1]["oklab"], 0.5)
    )
    return code, delta_e(c, nearest["oklab"]), nearest

def find_nearest_dmc(c:RGB) -> Tuple[DMC, float, Colour]:
    '''
    Finds the colour of the DMC colour palette that is the closest match of the given colour c.
    The colour is matched by finding the minimum delta e in the oklab colour space.
    
    :param c: Colours to match with the given palette
    :type c: RGB
    :return: dmc code of matched colour, delta e of c and matched colour, matched colour
    :rtype: Tuple[DMC, float, Colour]
    '''
    return find_nearest(rgb_to_oklab(c), data["colours"])

if __name__ == "__main__":
    data = load_data()
    c = "#D1C40E"
    print(f"Searching closest colour to {c}")
    print(find_nearest(rgb_to_oklab(hex_code_to_rgb(c)), data["colours"]))
