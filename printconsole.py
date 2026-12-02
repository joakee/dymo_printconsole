#!/usr/bin/env python3

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, KeepInFrame
from xml.sax.saxutils import escape
import time
import subprocess
import atexit 
import os
import readline
import glob

WIDTH, HEIGHT = 89, 36      # dymo 99012 label dimensions
KEEP_OUTPUTS  = False

def main():
    pdfmetrics.registerFont(TTFont('Maple', '/usr/share/fonts/MapleMono-NF-CN/MapleMono-NF-CN-Medium.ttf'))
    font = 'Maple'
    hist = os.path.expanduser('~/.label_history')
    try:   readline.read_history_file(hist)
    except FileNotFoundError: pass
    atexit.register(readline.write_history_file, hist)
    dimensions = (WIDTH * mm, HEIGHT * mm) 
    
    while True:
        try:
            prompt = input("> ")
            if not prompt.strip(): continue
            print_label(create_label(prompt, dimensions, font))
            
        except (KeyboardInterrupt, EOFError) as exit_signal:
            if KEEP_OUTPUTS: 
                print("\nExiting...")
                break
            else:
                print("\nCleaning output files...")
                for file in glob.glob('output*.pdf'): os.remove(file)
                print("Exiting...")
                break
        


def create_label(text, dimensions, font):
    max_size = 40
    margin = 4 * mm
    width, height = dimensions
    boxw, boxh = width - 2*margin, height - 2*margin 
    outname = f'output_{int(time.time_ns())}.pdf'

    style = ParagraphStyle(
        'label',
        fontName=font,
        fontSize = max_size,
        leading = max_size * 1.2,
        alignment = TA_CENTER
    )

    para = Paragraph(
        escape(text),
        style
    )

    frame = KeepInFrame(
        boxw,
        boxh,
        [para],
        mode   = 'shrink',
        hAlign = 'CENTER',
        vAlign = 'MIDDLE'
    )

    w, h = frame.wrapOn(None, boxw, boxh)
    label = canvas.Canvas(outname, pagesize = dimensions)
    frame.drawOn(
        label, 
        (width - w) / 2,
        (height - h) / 2 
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
