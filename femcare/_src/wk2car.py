# -*- coding: utf-8 -*-
import sys;sys.path.insert(0,'/home/claude/fem')
import fc
def mk(key,pal,kick,title,sub,mid,seed):
    tot=len(mid)+2;S=[fc.cover(pal,kick,title,sub,seed)]
    for i,(typ,*a) in enumerate(mid,2):
        f={'text':fc.textslide,'list':fc.listslide,'split':fc.splitslide,'stat':fc.statslide}[typ]
        S.append(f(pal,i,tot,*a,seed=seed+i))
    S.append(fc.closing(1080,1350,pal));fc.build('/home/claude/fem/out/car_'+key,S)
CARS={
'candida':('rosa','SALUD GINECOLÓGICA',['Cándida','vaginal:','lo que debes saber'],'Una infección frecuente y tratable',[
 ('text','¿Qué es?','Es una infección causada por un hongo llamado Candida, que vive normalmente en la vagina en pequeñas cantidades. Aparece cuando crece más de lo habitual.'),
 ('list','Síntomas frecuentes',['Picazón o comezón intensa','Ardor al orinar o en las relaciones','Flujo blanco y espeso, sin mal olor','Enrojecimiento e inflamación'],'Pueden variar de una mujer a otra.'),
 ('list','¿Por qué aparece?',['Uso de antibióticos','Diabetes mal controlada','Embarazo y cambios hormonales','Humedad y ropa muy ajustada']),
 ('split','Qué hacer y qué evitar',('HAZ',['Ropa interior de algodón','Seca bien la zona','Consulta a tu doctora'],0),('EVITA',['Automedicarte','Duchas vaginales','Productos perfumados'],0)),
 ('text','No te automediques','Otras infecciones dan síntomas parecidos. Con una valoración, tu doctora confirma qué tienes y te indica el tratamiento adecuado.')]),
'vitaminas':('crema','EMBARAZO · PARTE 2',['Las 5 vitaminas','que SÍ necesitas','en el embarazo'],'Vitaminas y minerales clave para ti y tu bebé',[
 ('list','Las 5 clave',['Ácido fólico','Hierro','Calcio','Vitamina D','Omega-3 (DHA)'],'En realidad son vitaminas y minerales.'),
 ('text','Ácido fólico y hierro','El ácido fólico ayuda a prevenir defectos del tubo neural del bebé. El hierro previene la anemia y lleva oxígeno a ti y a tu bebé.'),
 ('text','Calcio y vitamina D','El calcio forma los huesos y dientes del bebé y cuida los tuyos. La vitamina D ayuda a que el cuerpo lo absorba.'),
 ('text','Omega-3 (DHA)','Contribuye al desarrollo del cerebro y de los ojos del bebé. Se encuentra en pescados bajos en mercurio y en algunos suplementos.'),
 ('text','Antes de tomar cualquier suplemento','Las dosis las indica tu doctora según tus análisis. Más no siempre es mejor: algunos excesos pueden hacer daño. No te automediques.')]),
'diabetes':('malva','EMBARAZO · PARTE 5',['Diabetes','gestacional:','no es tu culpa'],'Pero sí hay que controlarla',[
 ('text','¿Qué es?','Es el aumento del azúcar en la sangre que aparece durante el embarazo. Las hormonas de la placenta hacen que el cuerpo use peor la insulina.'),
 ('text','No es tu culpa','Puede aparecer aunque comas bien y te cuides. Hay factores de riesgo, como sobrepeso o antecedentes familiares, pero cualquier embarazada puede tenerla.'),
 ('stat','SE BUSCA ENTRE LAS SEMANAS','24 a 28','de embarazo','Con una prueba de tolerancia a la glucosa. Si tienes factores de riesgo, tu doctora puede pedirla antes.'),
 ('list','Cómo se controla',['Alimentación balanceada','Actividad física, según tu doctora','Medir tu glucosa en casa','Medicamento solo si tu doctora lo indica']),
 ('text','Después del parto','En muchos casos el azúcar se normaliza, pero aumenta el riesgo de diabetes tipo 2. Hazte un control de glucosa después del parto, como te indique tu doctora.')]),
'preeclampsia':('crema','EMBARAZO · PARTE 6',['Preeclampsia:','señales que no','debes ignorar'],'Reconócelas a tiempo y actúa',[
 ('text','¿Qué es?','Es una complicación del embarazo que suele aparecer después de la semana 20, con presión arterial alta y, a veces, afectación de otros órganos.'),
 ('list','Señales de alarma',['Dolor de cabeza fuerte que no se quita','Visión borrosa, luces o manchas','Dolor en la parte alta del abdomen','Hinchazón repentina de cara y manos'],'También: náuseas o vómitos tardíos y falta de aire.'),
 ('split','Qué hacer',('SI TIENES SEÑALES',['Acude de inmediato a urgencias','No esperes a tu próxima cita'],0),('EN TUS CONTROLES',['Te miden la presión','Revisan tus análisis'],0)),
 ('text','Tus controles la detectan','Muchas veces la presión alta aparece antes de dar síntomas. Por eso es tan importante asistir a todas tus citas prenatales.')]),
'peso':('rosa','EMBARAZO · PARTE 7',['¿Cuánto peso','debo subir en','el embarazo?'],'Depende de tu peso al inicio',[
 ('text','Depende de tu IMC inicial','El índice de masa corporal (IMC) se calcula con tu peso y tu estatura antes del embarazo. Con ese dato, tu doctora te indica cuánto es lo ideal para ti.'),
 ('list','Embarazo de un solo bebé',['Bajo peso (IMC menor de 18.5): 12.5 a 18 kg (28 a 40 lb)','Peso normal (18.5 a 24.9): 11.5 a 16 kg (25 a 35 lb)','Sobrepeso (25 a 29.9): 7 a 11.5 kg (15 a 25 lb)','Obesidad (30 o más): 5 a 9 kg (11 a 20 lb)']),
 ('text','Si esperas gemelos','Las metas son distintas y las calcula tu doctora según tu caso.'),
 ('text','No es “comer por dos”','Lo importante es una alimentación balanceada y actividad física según tu doctora. Pesarte en cada control ayuda a ver tu ritmo.')]),
'movimientos':('malva','EMBARAZO · PARTE 8',['Movimientos','del bebé: cuándo','preocuparte'],'Aprende a conocer su ritmo',[
 ('text','¿Cuándo se empiezan a sentir?','Casi siempre entre las semanas 16 y 25. En el primer embarazo suelen notarse un poco más tarde, como burbujitas o aleteos.'),
 ('text','Cada bebé tiene su ritmo','Hay momentos de más actividad y otros de descanso. Lo importante es que conozcas el patrón normal de tu bebé.'),
 ('list','Cómo contar sus movimientos',['Desde la semana 28, elige un momento del día','Acuéstate de lado izquierdo y relájate','Cuenta hasta llegar a 10 movimientos','Lo habitual: 10 en 2 horas o menos']),
 ('split','Cuándo consultar',('CONSULTA DE INMEDIATO',['Si no llegas a 10 en 2 horas','Si disminuyen mucho','Si dejas de sentirlo'],0),('NO ESPERES',['Ni al día siguiente','Acude a tu hospital'],0)),
 ('text','Ante la duda, consulta','Es mejor una consulta de más que una espera de más. Tu doctora o el hospital pueden revisar el bienestar de tu bebé de inmediato.')]),
}
if __name__=='__main__':
    ks=sys.argv[1:] or list(CARS)
    for k in ks:
        a=CARS[k];mk(k,*a,seed=10+list(CARS).index(k)*10);print(k)
