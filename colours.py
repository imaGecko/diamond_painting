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
    }
    "colours": [
        {
            "id": str,
            "code":str,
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
    ]
}
'''

