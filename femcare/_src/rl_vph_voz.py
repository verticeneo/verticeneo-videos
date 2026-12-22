import sys;sys.path.insert(0,'/home/claude/fem')
from fcreel import *
sc=[(4.8,hook('SALUD GINECOLÓGICA',['VPH: 4 cosas','que toda mujer','debe saber'],{'VPH','4','mujer'},'Información clara, sin miedo')),
 (8.2,points('Lo esencial',['Es muy común','Muchas veces no da síntomas','Algunos tipos requieren seguimiento'],ts=[0.3,1.9,5.2])),
 (3.6,statement(['La revisión','a tiempo','lo cambia todo'],{'revisión','todo'},None)),
 (2.7,statement(['Pregunta a tu','doctora qué','prueba necesitas'],{'doctora'},None))]
print(render('rl_vph_voz','terra',sc,'',voice='/home/claude/fem/vph_voz.mp3',seed=5,dur_override=True))
