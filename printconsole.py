#!/usr/bin/env python3

from wand.color import Color
from wand.drawing import Drawing
from wand.image import Image
from wand.font import Font
import time
import subprocess

def main():
    dpi, mm_per_inch = 300, 25.4
    dimensions = [36, 89]    # height * width\
    
    dimensions_px = [
        round((dimensions[1] / mm_per_inch) * dpi),      # width
        round((dimensions[0] / mm_per_inch) * dpi)       # height
    ]

    while True:
        prompt = input("> ")
        print_label(create_label(prompt, dimensions_px[0], dimensions_px[1]))


def create_label(text, wdth, hght):
    with Image(width=wdth, height=hght) as pdf:
        pdf.format, pdf.resolution, pdf.units =  (
            'pdf', 
             (300, 300), 
            'pixelsperinch'
        )

        font = Font(path='Maple Mono NF', size=72, color=Color('black'))

        pdf.caption(
            text,
            font=font,
            gravity='center'
        )
        outname = f'output_{int(time.time())}.pdf'
        pdf.save(filename=outname)
    return outname


def print_label(filename):
    subprocess.run(['lp', '-d',
                  'DYMO-LabelWriter-450', 
                  '-o', 'PageSize=w102h252.1',
                  filename]
    )

main();