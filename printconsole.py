#!/usr/bin/env python3

from wand.color import Color
from wand.drawing import Drawing
from wand.image import Image
from wand.font import Font
from wand.api import library
import time
import subprocess
import atexit 
import os
import readline

def main():
    hist = os.path.expanduser('~/.label_history')
    try:   readline.read_history_file(hist)
    except FileNotFoundError: pass
    atexit.register(readline.write_history_file, hist)

    dpi, mm_per_inch = 300, 25.4
    dimensions = [36, 89]    # height * width\
    
    dimensions_px = [
        round((dimensions[1] / mm_per_inch) * dpi),      # width
        round((dimensions[0] / mm_per_inch) * dpi)       # height
    ]

    while True:
        prompt = input("> ")
        if not prompt.strip(): continue
        print_label(create_label(prompt, dimensions_px[0], dimensions_px[1]))


def create_label(text, wdth, hght):
    margin, max_size = 50, 100 
    box_w, box_h =  wdth - 2 * margin, hght - 2 * margin
    font_path = '/usr/share/fonts/MapleMono-NF-CN/MapleMono-NF-CN-Medium.ttf'
    font = Font(path=font_path, size=0, color=Color('black'))


    # calculate "appropriate" font size 
    with Image() as tb:
        library.MagickSetSize(tb.wand, box_w, box_h)
        tb.font = Font(path=font_path, size=0)
        tb.read(filename='caption:' + text)
        size = min(float(tb.metadata['caption:pointsize']), max_size)

    font = Font(path=font_path, size=size, color=Color('black'))
    
    with Image(width=wdth, height=hght) as pdf:
        pdf.format, pdf.resolution, pdf.units =  (
            'pdf', (300, 300), 'pixelsperinch'
        )
        pdf.caption(
            text,
            left=margin, top=margin,
            width=box_w, height=box_h,
            font=font,
            gravity='center'
        )
        outname = f'output_{int(time.time())}.pdf'
        pdf.save(filename=outname)
    return outname


def print_label(filename):
    subprocess.run(['lp', 
                  '-d', 'DYMO-LabelWriter-450', 
                  '-o', 'PageSize=w102h252.1',
                  filename]
    )

main();