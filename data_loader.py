import json
import os
import oklab_lite as ok
from typing import Any, Dict, Tuple, TypedDict, Union

Numeric = Union[int, float]

class ColourNames(TypedDict):
    en: str
    de: str

class Urls(TypedDict):
    en: str
    de: str

class Colour(TypedDict):
    url: Urls
    names: ColourNames
    hex: str
    rgb: ok.RGB       # [0-255]
    srgb: ok.sRGB    # [0-1]
    linear: ok.LinearRGB
    oklab: ok.Oklab

class MetaSrc(TypedDict):
    en: str
    de: str

class Meta(TypedDict):
    src: MetaSrc
    srcNote: str
    oklabSpec: str
    
DMC = str

Palette = Dict[DMC, Colour]

class PaletteData(TypedDict):
    name: str
    version: str
    meta: Meta
    colours: Palette


file_src_de = "dmc_german.json"
file_src_en = "dmc.json"
file_data = "dmc_data.json"
spaces = [
    "rgb",
    "srgb",
    "linear",
    "oklab"
]

#precalculating a dmc json by calculating the rgb, srg, linear rgb and oklab values from their respective hex rgb string
'''
from
{
    "src":url,
    "data":[
        "name":colour name string,
        "dmc": colour code string,
        "rgb": rgb string,
        "url": url
    ]
}
to
{
    "palette": string
    "version": string
    "meta":{
        "src": {
            "en": "https://...",
            "de": "https://..."
        },
        "srcNote": "RGB values are extracted from the website and only provide approximations"
        "oklabSpec": "bottosson-2020"
    }
    "colours": {
        <code>: {
            "url":str,
            "names": { 
                "en": str, 
                "de": str 
            },
            "hex": str,
            "rgb": [int,int,int], # 0-255
            "srgb": [float, float, float], # 0-1
            "linear": [float, float, float],
            "oklab": [float, float, float]
        },
        ...
    }
}
'''

def convert_colour(c:str) -> Dict[str,Tuple[Numeric,Numeric,Numeric]]:
    rgb = ok.hex_code_to_rgb(c)
    srgb = ok.rgb_to_srgb(rgb)
    lin_rgb = ok.srgb_to_linear(srgb)
    oklab = ok.linear_to_oklab(lin_rgb)
    return {
        "rgb": rgb,
        "srgb": srgb,
        "linear": lin_rgb,
        "oklab": oklab
    }

def process_data() -> None:
    data:Dict[str, Any] = {
        "palette": "DMC",
        "version": "1.0.0",
        "meta":{
            "src": {
                "en": "",
                "de": ""
            },
            "srcNote": "RGB values are extracted from the website and only provide approximations",
            "oklabSpec": "bottosson-2020"
        },
        "colours":{}
    }

    with open(file_src_en, "r") as f: src_en = json.load(f)
    with open(file_src_de, "r") as f: src_de = json.load(f)
    data["meta"]["src"]["en"] = src_en["src"]
    data["meta"]["src"]["de"] = src_de["src"]

    for c_en, c_de in zip(src_en["data"],src_de["data"]):
        if c_en["dmc"] != c_de["dmc"] and c_en["dmc"] not in ["white"]: 
            raise Exception(f"Data mismatch: {c_en['dmc']}, {c_de['dmc']}")
        
        converted = convert_colour(c_en["colour"])

        data["colours"][c_en["dmc"]] = {
            "urls": {
                "en": c_en["url"],
                "de": c_de["url"]
            },
            "names": {
                "en": c_en["name"],
                "de": c_de["name"]
            },
            "hex": c_en["colour"],
            "rgb": converted["rgb"],
            "srgb": converted["srgb"],
            "linear": converted["linear"],
            "oklab": converted["oklab"]
        }

    print(data.keys())
    print(len(data["colours"].keys()))
    with open(file_data, "w+") as f:
        json.dump(data, f, indent=2)

def load_data() -> PaletteData:
    if not os.path.isfile(file_data):
        process_data()
    with open(file_data, "r") as f:
        data = json.load(f)
    for key in data["colours"].keys():
        for space in spaces:
            data["colours"][key][space] = tuple(data["colours"][key][space])
    return data

if __name__ == "__main__":
    print(load_data().keys())
