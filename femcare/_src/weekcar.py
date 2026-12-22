# -*- coding: utf-8 -*-
import sys;sys.path.insert(0,'/home/claude/fem')
import fc
def mk(key,pal,kick,title,sub,mid,seed):
    tot=len(mid)+2;S=[fc.cover(pal,kick,title,sub,seed)]
    for i,(typ,*a) in enumerate(mid,2):
        f={'text':fc.textslide,'list':fc.listslide,'split':fc.splitslide,'stat':fc.statslide}[typ]
        S.append(f(pal,i,tot,*a,seed=seed+i)) if typ!='stat' else S.append(f(pal,i,tot,*a,seed=seed+i))
    S.append(fc.closing(1080,1350));fc.build('/home/claude/fem/out/car_'+key,S)
CARS={
'vph':('morado','SALUD GINECOLÓGICA',['VPH:','lo que toda mujer','debe saber'],'Información clara, sin miedo y sin mitos',[
 ('text','¿Qué es el VPH?','El virus del papiloma humano es una de las infecciones de transmisión sexual más comunes. Existen muchos tipos y la mayoría no causa problemas.'),
 ('list','Lo que casi nadie dice',['Muchas veces no da síntomas','Casi siempre el cuerpo lo elimina solo','Algunos tipos sí pueden causar cambios en el cuello uterino'],'Por eso no se trata de tener miedo: se trata de revisarse.'),
 ('list','¿Cómo se detecta?',['Papanicolaou: revisa las células del cuello uterino','Prueba de VPH: identifica el virus','Tu doctora decide cuál necesitas y cada cuánto']),
 ('list','¿Cómo cuidarte?',['Chequeo ginecológico periódico','Vacunación contra el VPH','Protección en tus relaciones','Resolver tus dudas con tu doctora']),
 ('split','Mitos y realidad',('MITO',['“Si no tengo síntomas, no hay nada”'],0),('REALIDAD',['Muchas veces no hay síntomas','Por eso la revisión es la clave'],0))]),
'tipos':('crema','SALUD GINECOLÓGICA',['No todos los','VPH son','iguales'],'Conoce la diferencia entre los tipos de virus',[
 ('text','¿Cuántos tipos hay?','Existen más de 200 tipos de VPH y más de 40 pueden afectar la zona genital. Algunos no causan ningún problema.'),
 ('split','Bajo y alto riesgo',('BAJO RIESGO',['Pueden causar verrugas genitales','No se relacionan con cáncer'],0),('ALTO RIESGO',['Algunos tipos, como el 16 y el 18, pueden causar cambios en el cuello uterino','Requieren seguimiento'],0)),
 ('text','¿Qué es la tipificación?','Es una prueba que identifica qué tipo de VPH tienes, para saber si es de bajo o de alto riesgo.'),
 ('list','¿Para qué sirve?',['Saber qué tipo de virus está presente','Decidir cada cuánto revisarte','Planear el seguimiento adecuado para ti']),
 ('text','Un resultado positivo no es una condena','En muchos casos el cuerpo elimina el virus por sí solo. Tu doctora te explica tu resultado y los siguientes pasos.')]),
'vacuna':('rosa','PREVENCIÓN',['Vacuna contra','el VPH: protección','de 9 tipos'],'Gardasil 9: lo que debes saber',[
 ('text','¿Qué protege?','Gardasil 9 protege contra 9 tipos de VPH, incluidos los que más se relacionan con el cáncer de cuello uterino y con las verrugas genitales.'),
 ('stat','PROTEGE CONTRA','9','tipos de VPH','Una vacuna que ayuda a prevenir, no a tratar una infección ya presente.'),
 ('list','¿Quién puede vacunarse?',['Niñas y niños desde los 9 años','Adolescentes','Adultas y adultos: se valora cada caso con tu doctora']),
 ('text','¿Cuándo es lo ideal?','Lo ideal es vacunarse antes de iniciar la vida sexual, pero también puede beneficiar a las adultas. Tu doctora valora tu caso.'),
 ('list','Recuerda',['No sustituye el papanicolaou','Sigue con tus revisiones periódicas','Pregunta por el esquema de dosis que te corresponde'])]),
'diu':('terra','PLANIFICACIÓN FAMILIAR',['DIU:','planificación','a largo plazo'],'Un método seguro, reversible y de larga duración',[
 ('text','¿Qué es el DIU?','Es un pequeño dispositivo en forma de T que tu ginecóloga coloca dentro del útero para prevenir el embarazo.'),
 ('split','Hay dos tipos',('DE COBRE',['No contiene hormonas'],0),('HORMONAL',['Libera una pequeña cantidad de hormona'],0)),
 ('stat','EFICACIA','+99%','de efectividad','Es uno de los métodos anticonceptivos más eficaces que existen.'),
 ('list','Ventajas',['Larga duración, según el tipo','Reversible: la fertilidad regresa al retirarlo','Se coloca en consulta, en pocos minutos']),
 ('text','¿Es para ti?','La mejor opción depende de tu salud y de tus planes. Recuerda que el DIU no protege contra infecciones de transmisión sexual.')]),
'sop':('vino','SALUD HORMONAL',['Síndrome','ovárico metabólico','poliendocrino'],'Lo que debes saber',[
 ('text','¿Qué es este síndrome?','El síndrome ovárico metabólico poliendocrino es un trastorno hormonal y metabólico muy frecuente en mujeres en edad fértil.'),
 ('list','Señales frecuentes',['Ciclos menstruales irregulares o ausentes','Acné','Vello excesivo en rostro o cuerpo','Aumento de peso'],'Pueden variar de una mujer a otra.'),
 ('text','¿Por qué “metabólico”?','Puede relacionarse con resistencia a la insulina, por eso se valora todo el cuerpo, no solo los ovarios.'),
 ('list','¿Cómo se diagnostica?',['Historia clínica y revisión','Exámenes de laboratorio','Ultrasonido']),
 ('text','Tiene manejo','El plan es individual. No te automediques: una valoración a tiempo te ayuda a sentirte mejor.')]),
'meno':('malva','ETAPAS DE LA MUJER',['Perimenopausia','y menopausia:','¿qué esperar?'],'Una etapa natural que puedes vivir con bienestar',[
 ('split','No es lo mismo',('PERIMENOPAUSIA',['Es la transición, suele empezar en los 40','Ciclos irregulares'],0),('MENOPAUSIA',['12 meses sin menstruación','En promedio, alrededor de los 51 años'],0)),
 ('list','Síntomas comunes',['Bochornos y sudoración nocturna','Cambios de ánimo','Problemas para dormir','Resequedad vaginal'],'No todas las mujeres los sienten igual.'),
 ('stat','MENOPAUSIA','12','meses sin regla','Se confirma después de un año completo sin menstruación.'),
 ('list','Cuida tu bienestar',['Chequeos ginecológicos periódicos','Actividad física regular','Alimentación equilibrada','Cuenta tus síntomas a tu doctora']),
 ('text','No tienes que pasarla sola','Existen opciones para sentirte mejor. Tu doctora te orienta según tu caso.')]),
'clinica':('choco','FEM CARE INTEGRAL',['Tu salud íntima,','en manos','expertas'],'Ginecología y estética en un solo lugar',[
 ('list','Ginecología',['Ultrasonido','Chequeo ginecológico','Tratamiento de enfermedades ginecológicas','Atención cálida y confidencial']),
 ('list','Estética',['Botox','Láser CO2','Plasma y exosomas','Rejuvenecimiento facial y vaginal']),
 ('text','Cuidamos de ti,','por dentro y por fuera. Una atención integral, pensada para que te sientas segura y bien contigo misma.'),
 ('text','Visítanos','Hospital La Paz, Clínica 609. Km. 22.5 Carretera a El Salvador. Escríbenos o llámanos para agendar tu cita.')]),
}
if __name__=='__main__':
    ks=sys.argv[1:] or list(CARS)
    for i,k in enumerate(ks):
        a=CARS[k];mk(k,*a,seed=10+list(CARS).index(k)*10);print(k)
