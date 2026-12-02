#!/usr/bin/env python3

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import time
import subprocess
import atexit 
import os
import readline

WIDTH, HEIGHT = 89, 36

def main():
    pdfmetrics.registerFont(TTFont('Maple', '/usr/share/fonts/MapleMono-NF-CN/MapleMono-NF-CN-Medium.ttf'))
    font = 'Maple'
    hist = os.path.expanduser('~/.label_history')
    try:   readline.read_history_file(hist)
    except FileNotFoundError: pass
    atexit.register(readline.write_history_file, hist)

    dimensions = (WIDTH * mm, HEIGHT * mm) 


    while True:
        prompt = input("> ")
        if not prompt.strip(): continue
        print_label(create_label(prompt, dimensions, font))


def create_label(text, dimensions, font):
    margin, max_size = 50, 100

    outname = f'output_{int(time.time())}.pdf'

    label = canvas.Canvas(outname, pagesize = dimensions)
    label.setFont(font, 40)

    ascent, descent = pdfmetrics.getAscentDescent(font, 40)
    
    label.drawCentredString(
        dimensions[0]/2,
        dimensions[1]/2 - (ascent + descent) / 2,
        text
    )
    
    label.save()

    return outname




def print_label(filename):
    subprocess.run(['lp', 
                  '-d', 'DYMO-LabelWriter-450', 
                  '-o', 'PageSize=w102h252.1',
                  filename]
    )

main()
