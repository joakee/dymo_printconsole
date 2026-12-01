from wand.color import Color
from wand.drawing import Drawing
from wand.image import Image


def main():
    dpi, mm_per_inch = 300, 25.4
    dimensions = [36, 89]    # height * width\
    
    dimensions_px = [
        round((dimensions[1] / mm_per_inch) * dpi),      # width
        round((dimensions[0] / mm_per_inch) * dpi)       # height
    ]

    while True:
        prompt = input("> ")



        
def create_label(text, wdth, hght):

    with Image() as pdf:
        with Image(
            width = wdth, 
            height = hght, 
            background=Color('white'))
        ) as page:
            with Drawing
    

def dispatch():