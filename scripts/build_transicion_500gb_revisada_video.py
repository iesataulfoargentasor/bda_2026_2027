"""Narración continua: las escenas siguen las marcas de la voz, sin cortar el audio."""
import argparse,asyncio,json
from pathlib import Path
import build_ut2_almacenamiento_video as video
import build_caso_hotel_resumen as base
base.BUILD=base.ROOT/'.venv/transicion-500gb-natural-video'
base.BUILD.mkdir(parents=True,exist_ok=True)
B=base.BUILD
OUT=base.OUT
NAME='transicion-500gb-revisada'
SCENES=json.loads((base.ROOT/'scripts/transicion_500gb_revisada_video.json').read_text(encoding='utf-8'))
NARRATIONS=[s['narration'] for s in SCENES]
base.SCENES=SCENES

def render(s,i):
 im=base.Image.new('RGB',(1280,720),base.BG);d=base.ImageDraw.Draw(im)
 d.rectangle((0,0,1280,8),fill=base.TEAL)
 base.text(d,(44,24),'UT1 → UT2 / 500 GB Y UN PORTÁTIL',18,base.MUTED,bold=True)
 d.text((1235,25),f'{i+1} / {len(SCENES)}',font=base.font(18),fill=base.MUTED,anchor='ra')
 base.text(d,(44,71),s['title'],35,base.INK,1190,True)
 base.text(d,(46,130),s['label'],23,base.TEAL,1180)
 if s.get('kind')=='etl':
  for row,(label,steps) in enumerate([('ETL',['EXTRAER','TRANSFORMAR','CARGAR']),('ELT',['EXTRAER','CARGAR','TRANSFORMAR'])]):
   y=225+row*145
   base.text(d,(50,y+28),label,34,base.TEAL,120,True)
   for j,t in enumerate(steps):
    x=200+j*345
    d.rounded_rectangle((x,y,x+290,y+100),radius=14,fill=base.TEAL if t=='TRANSFORMAR' else '#DFE6E3')
    d.text((x+145,y+50),t,font=base.font(25,True),fill='white' if t=='TRANSFORMAR' else base.INK,anchor='mm')
    if j<3:base.arrow(d,x+300,y+50,30)
 else:
  for j,t in enumerate(['ENTENDER','COMPARAR','COMPROBAR','DECIDIR']):
   x=45+j*310;active=s['active'] in (-1,j)
   d.rounded_rectangle((x,207,x+265,277),radius=12,fill=base.TEAL if active else '#DFE6E3')
   d.text((x+132,241),t,font=base.font(21,True),fill='white' if active else base.MUTED,anchor='mm')
   if j<3:base.arrow(d,x+276,242,22)
   elif j==2:d.ellipse((x+283,239,x+289,245),fill=base.MUTED)
  base.card(d,65,325,1150,170,s['heading'],s['body'])
 base.text(d,(65,528),s['takeaway'],25,base.INK,1160,True)
 d.rectangle((0,585,1280,720),fill=base.INK)
 d.rectangle((0,714,int(1280*(i+1)/len(SCENES)),719),fill=base.TEAL)
 return im
base.render=render

# Mismo ritmo natural y montaje comprobado que el vídeo 2.1. Requiere edge-tts 7.4.2.
video.NAME = NAME
video.BUILD = B
video.OUTPUT = OUT
video.VOICE = "es-ES-XimenaNeural"
video.RATE = "+0%"
video.NARRATION_SEPARATOR = "\n\n"
video.PRESERVE_NATURAL_PAUSES = True
video.TRANSCRIPT_TITLE = "TRANSICIÓN A LA UT2: 500 GB Y UN PORTÁTIL"
video.SOURCE_URL = "https://iesataulfoargentasor.github.io/bda_2026_2027/ut1/transicion-ut2/"
video.SCENES = SCENES
video.NARRATIONS = NARRATIONS
video.base.BUILD = B
video.reference.B = B
video.reference.NARRATIONS = NARRATIONS
video.render = render

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    arguments = parser.parse_args()
    if arguments.preview:
        video.render_preview()
    else:
        asyncio.run(video.main())
