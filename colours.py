from typing import Tuple
from oklab_lite import Oklab, rgb_to_oklab, delta_e
from data_loader import Colour, Palette, load_data

def find_nearest(c:Oklab, palette: Palette) -> Tuple[str,Colour]:
    return min(
        palette.items(),
        key=lambda item: delta_e(c, item[1]["oklab"])
    )

if __name__ == "__main__":
    data = load_data()
    c = rgb_to_oklab((253,255,216))
    print(find_nearest(c, data["colours"]))