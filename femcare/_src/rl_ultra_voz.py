import sys;sys.path.insert(0,'/home/claude/fem')
from fcreel import *
sc=[(4.49,hook('ECOGRAFÍAS',['Ultrasonido pélvico','y obstétrico:','¿en qué se','diferencian?'],{'pélvico','obstétrico'},None)),
 (14.23,split('Dos estudios distintos',('PÉLVICO','Revisa útero, ovarios y zona pélvica. Ayuda a estudiar molestias, quistes o miomas'),('OBSTÉTRICO','Durante el embarazo: ve al bebé, su latido, su crecimiento y la placenta'),ts=[0.3,7.35])),
 (2.2,statement(['Ambos son seguros','y no duelen'],{'seguros'},None)),
 (2.9,statement(['Tu doctora te','indica cuál','necesitas'],{'necesitas'},None))]
print(render('rl_ultra_voz','crema',sc,'',voice='/home/claude/fem/ultra.mp3',seed=11,dur_override=True))
