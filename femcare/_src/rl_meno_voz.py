import sys;sys.path.insert(0,'/home/claude/fem')
from fcreel import *
sc=[(4.0,hook('ETAPAS DE LA MUJER',['Perimenopausia','y menopausia:','¿qué esperar?'],{'¿qué','esperar'},None)),
 (8.5,split('No es lo mismo',('PERIMENOPAUSIA','Es la transición y suele empezar en los 40'),('MENOPAUSIA','Se confirma tras 12 meses sin menstruación'),ts=[0.1,4.4])),
 (5.95,points('Síntomas comunes',['Bochornos','Cambios de ánimo','Problemas para dormir'],ts=[2.2,3.3,4.4])),
 (3.6,statement(['No tienes que','pasarla sola'],{'sola'},'Tu doctora te orienta'))]
print(render('rl_meno_voz','crema',sc,'',voice='/home/claude/fem/meno_voz.mp3',seed=8,dur_override=True))
