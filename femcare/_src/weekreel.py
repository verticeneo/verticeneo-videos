# -*- coding: utf-8 -*-
import sys;sys.path.insert(0,'/home/claude/fem')
from fcreel import *
R={
'tipos':('vino','lofi',[(4.0,hook('SALUD GINECOLÓGICA',['No todos','los VPH','son iguales'],{'VPH','iguales'},'Conoce la diferencia')),
  (7.0,split('Bajo y alto riesgo',('BAJO RIESGO','Pueden causar verrugas genitales'),('ALTO RIESGO','Algunos tipos, como el 16 y el 18, requieren seguimiento'))),
  (5.0,statement(['La tipificación','te dice qué','tipo tienes'],{'tipificación','tipo'},'Tu doctora te explica tu resultado'))]),
'vacuna':('malva','motiv',[(4.0,hook('PREVENCIÓN',['Vacuna contra','el VPH:','9 tipos'],{'VPH','9'},'Gardasil 9')),
  (7.0,points('¿Quién puede vacunarse?',['Niñas y niños desde los 9 años','Adolescentes','Adultos: según cada caso'])),
  (5.0,statement(['Prevenir','es cuidarte'],{'cuidarte'},'No sustituye tu papanicolaou'))]),
'diu':('morado','lofi',[(4.0,hook('PLANIFICACIÓN FAMILIAR',['DIU:','¿lo conoces?'],{'DIU','conoces'},'Larga duración y reversible')),
  (7.0,points('Lo que debes saber',['Pequeño dispositivo en forma de T','Más del 99% de efectividad','Reversible: la fertilidad regresa'])),
  (5.0,statement(['¿Es el método','para ti?'],{'ti'},'Tu ginecóloga lo valora contigo'))]),
'sop':('rosa','upbeat',[(4.0,hook('SALUD HORMONAL',['¿Ciclos','irregulares y','acné?'],{'irregulares','acné'},'Conoce el síndrome ovárico metabólico poliendocrino')),
  (7.0,points('Señales frecuentes',['Ciclos irregulares','Acné','Vello excesivo'])),
  (5.0,statement(['No te','automediques'],{'automediques'},'Una valoración a tiempo te ayuda'))]),
'clinica':('choco','motiv',[(4.0,hook('FEM CARE INTEGRAL',['Tu salud íntima,','en manos','expertas'],{'íntima','expertas'},'Ginecología y estética')),
  (7.0,points('En FemCare encuentras',['Ultrasonido y chequeo ginecológico','Botox, láser CO2 y plasma','Rejuvenecimiento facial y vaginal'])),
  (5.0,statement(['Cuidamos de ti,','por dentro','y por fuera'],{'dentro','fuera'},'Agenda tu cita'))]),
}
if __name__=='__main__':
    k=sys.argv[1];pal,mus,sc=R[k];print(k,render('rl_'+k,pal,sc,'',music=mus,seed=hash(k)%50))
