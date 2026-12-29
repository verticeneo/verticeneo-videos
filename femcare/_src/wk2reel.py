# -*- coding: utf-8 -*-
import sys;sys.path.insert(0,'/home/claude/fem')
from fcreel import *
R={
'laser':('choco','motiv',[(4.0,hook('ESTÉTICA Y GINECOLOGÍA',['Láser CO2:','¿para qué sirve?'],{'CO2','sirve'},'Usos estéticos y ginecológicos')),
  (6.5,split('Dos usos',('ESTÉTICO','Mejora la textura de la piel, cicatrices y líneas finas'),('GINECOLÓGICO','Puede ayudar con la resequedad y molestias de la menopausia'))),
  (6.5,points('Sus beneficios',['Estimula el colágeno de la piel','Se realiza en consulta','Con valoración personalizada'])),
  (4.0,statement(['Tu doctora','valora si es','para ti'],{'ti'},'Los resultados varían en cada persona'))]),
'silla':('choco','lofi',[(4.0,hook('SUELO PÉLVICO',['Silla','electromagnética:','¿qué hace?'],{'electromagnética'},'Para mujeres y hombres')),
  (6.5,points('Cómo funciona',['Estimula el suelo pélvico con campos magnéticos','Sesión sentado y vestido','Sin dolor y sin esfuerzo'])),
  (8.0,split('Sus beneficios',('EN MUJERES','Ayuda con la incontinencia urinaria y la pérdida de fuerza tras el parto'),('EN HOMBRES','Ayuda con la incontinencia urinaria, por ejemplo tras cirugía de próstata. Ayuda en disfunciones sexuales de origen muscular o vascular leve'))),
  (4.0,statement(['Las sesiones','dependen de','cada caso'],{'caso'},'Tu doctora te valora primero'))]),
'p1':('malva','lofi',[(4.0,hook('EMBARAZO · PARTE 1',['Ultrasonido del','primer trimestre:','¿qué se ve?'],{'primer','trimestre'},None)),
  (6.0,points('Lo que se puede ver',['Saco gestacional','Saco vitelino','Embrión y su latido'])),
  (7.0,points('¿Para qué sirve?',['Confirmar que el embarazo está en el útero','Calcular las semanas de embarazo','Saber cuántos bebés hay'])),
  (4.0,statement(['Alrededor de la','semana 6 ya puede','verse el latido'],{'latido'},'Tu doctora te explica cada hallazgo'))]),
'p3':('rosa','upbeat',[(4.0,hook('EMBARAZO · PARTE 3',['Ultrasonido de','11 a 14 semanas:','¿para qué sirve?'],{'11','14','sirve'},None)),
  (6.0,points('Qué se evalúa',['Translucencia nucal','Hueso nasal del bebé','Latido y crecimiento'])),
  (7.0,split('Es un tamizaje',('NO DIAGNOSTICA','Calcula la probabilidad de algunas alteraciones cromosómicas'),('SE COMPLEMENTA','Con análisis de sangre y tu edad'))),
  (4.0,statement(['Tu doctora te','explica tus','resultados'],{'resultados'},None))]),
'p4':('choco','motiv',[(4.0,hook('EMBARAZO · PARTE 4',['¿Parto normal','si mi primer bebé','fue cesárea?'],{'normal','cesárea'},None)),
  (5.0,statement(['En muchos casos','sí es posible'],{'posible'},'Se llama parto vaginal después de cesárea')),
  (7.0,points('Depende de',['El motivo de tu cesárea anterior','El tipo de cicatriz en el útero','Que tu embarazo y tu bebé estén bien'])),
  (4.5,statement(['Decídelo con','tu doctora'],{'doctora'},'En un hospital preparado para una cesárea de urgencia'))]),
}
if __name__=='__main__':
    k=sys.argv[1];pal,mus,sc=R[k];print(k,render('rl_'+k,pal,sc,'',music=mus,seed=abs(hash(k))%50))
