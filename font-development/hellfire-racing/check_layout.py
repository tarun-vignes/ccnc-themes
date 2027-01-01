"""Approximate ccNC welcome-card text fit; Android rendering may differ."""
import sys
sys.modules['numpy'] = None
from pathlib import Path
from PIL import ImageFont

font_path=Path(__file__).resolve().parent/'HellfireRacing-Prototype.ttf'
available_dp=278  # Maximum 330 dp card minus two 26 dp paddings in WelcomePage.
samples=[('Weather',22),('Bluetooth Audio',22),('Example conditions',18),
         ('Heavy rain and thunderstorms',18),('61°F',64),('100%',64)]
for text,size in samples:
    f=ImageFont.truetype(str(font_path),size*10)
    width=f.getlength(text)/10
    # WelcomePage.fit shrinks to at least 60%; ellipsize may still be required.
    scale=1 if width<=available_dp else max(.6,.97*available_dp/width)
    print(f'{text!r}: width {width:.1f}dp, card {available_dp}dp, fit scale {scale:.3f}, '
          f'{"fits" if width*scale<=available_dp else "may ellipsize"}')
print('Approximation only: smaller cards, Android shaping and device font fallback are not tested.')
