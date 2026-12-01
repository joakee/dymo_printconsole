from wand.color import Color
from wand.drawing import Drawing
from wand.image import Image
from wand.font import Font
import time



def main():
    dpi, mm_per_inch = 300, 25.4
    dimensions = [36, 89]    # height * width\
    
    dimensions_px = [
        round((dimensions[1] / mm_per_inch) * dpi),      # width
        round((dimensions[0] / mm_per_inch) * dpi)       # height
    ]

    while True:
        prompt = input("> ")

        create_label(prompt, dimensions_px[0], dimensions_px[1])


def create_label(text, wdth, hght):
    with Image(width=wdth, height=hght) as pdf:
        pdf.format = 'pdf'
        font = Font(path='Maple Mono', size=48, color=Color('black'))
        pdf.caption(
            text,
            font=font,
            gravity='center'
        )
        outname = f'output_{int(time.time())}.pdf'
        pdf.save(filename=outname)


        # with Image(
        #     width = wdth, 
        #     height = hght, 
        #     background=Color('white')
        # ) as page:
        #     with Drawing as draw:
        #         draw.font_family = "Maple Mono"
        #         draw.font_size   = 48
        #         draw.fill_color  = Color('black')

        #         draw.text((100, 150, 'hello world'));
            
    

#def dispatch():

main();