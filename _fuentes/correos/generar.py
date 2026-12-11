import os, html
OUT='/mnt/project-files/comunidad-correo/correos'
BASE='https://alexittamarketing.github.io/adsalexitta/'
WA='https://wa.me/56953844427?text=Hola%20Alexandra%2C%20quiero%20una%20asesor%C3%ADa%201%20a%201'
G=[('mi-negocio-en-una-pagina','Mi negocio en una página','plantilla','Bloquea 30 minutos esta semana, ábrela en el computador y completa las casillas de una vez. Lo que no sepas responder también te dice algo.'),
('cuatro-preguntas-para-ordenar-tu-negocio','Cuatro preguntas para ordenar tu negocio','guía','Responde las cuatro preguntas con tus números reales, aunque sean aproximados. Un número imperfecto sirve más que ninguno.'),
('cuatro-preguntas-para-entender-una-campana','Cuatro preguntas para entender una campaña','guía','Tenla a mano la próxima vez que mires los resultados de un anuncio, antes de decidir si lo apagas o lo dejas.'),
('como-interpretar-el-costo-de-tus-consultas','Cómo interpretar el costo de tus consultas','guía','Parte por el paso 2: calcula tu techo por consulta. Con ese número todo lo demás se ordena.'),
('que-contiene-una-hoja-de-ruta-de-90-dias','Qué contiene una hoja de ruta de 90 días','guía','Revisa tu plan actual (aunque esté en tu cabeza) contra las seis piezas y marca cuáles te faltan.'),
('que-apoyo-necesita-tu-marketing-el-proximo-mes','Qué apoyo necesita tu marketing el próximo mes','guía','Haz el ejercicio de las horas con tu mes real, no con el mes ideal. Ahí aparece lo que te conviene delegar.')]
HOLA='Hola{% if contact.NOMBRE %}, {{ contact.NOMBRE }}{% endif %}:'
def btn(txt,url): return f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:26px 0"><tr><td style="background:#fcee21;border-radius:999px"><a href="{url}" style="display:inline-block;padding:14px 28px;font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;color:#2e0a75;text-decoration:none">{txt}</a></td></tr></table>'
def p(t): return f'<p style="margin:0 0 16px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.6;color:#1d0b4a">{t}</p>'
def wrap(pre, body, foot='porque descargaste una guía gratis de Alexitta Marketing'):
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Alexitta Marketing</title></head>
<body style="margin:0;padding:0;background:#f5f2ff">
<div style="display:none;max-height:0;overflow:hidden">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f5f2ff"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#ffffff;border-radius:16px;overflow:hidden">
<tr><td style="background:#6300ff;padding:22px 32px;font-family:Arial,Helvetica,sans-serif;font-size:26px;font-weight:bold;color:#ffffff;letter-spacing:-0.5px">alexitta<span style="color:#fcee21">.</span></td></tr>
<tr><td style="padding:32px">{body}</td></tr>
<tr><td style="padding:20px 32px;background:#2e0a75;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.6;color:#d9cdfb">Recibes este correo {foot}.<br><a href="{BASE}" style="color:#fcee21">alexittamarketing.github.io/adsalexitta</a> · <a href="{{{{ unsubscribe }}}}" style="color:#fcee21">Darme de baja</a></td></tr>
</table></td></tr></table></body></html>'''
emails=[]
for i,(slug,title,kind,tip) in enumerate(G,1):
    url=f'{BASE}materiales/{slug}/{slug}.pdf'
    art='la' 
    body=p(HOLA)+p(f'Gracias por descargar <b>{title}</b>. Aquí tienes {art} {kind}:')+btn('Descargar '+('la plantilla' if kind=='plantilla' else 'la guía'),url)+p(f'Un consejo para sacarle provecho: no {"la" } leas y {"la"} guardes. {tip}')+p('Si te surge una duda mientras la usas, responde este correo. Lo leo yo.')+p('Alexandra<br>Alexitta Marketing')
    emails.append((f'entrega-g{i}',f'Aquí está tu {kind}: {title}','Ábrela con calma, te dejo un consejo para usarla.',body))
b1=p(HOLA)+p('Soy Alexandra, de Alexitta Marketing. Ayudo a emprendedores y pymes a ordenar su marketing y su publicidad para que cada peso invertido tenga sentido, ya sea que hoy hagan publicidad o que todavía no se atrevan.')+p('Ahora que estás en mi comunidad, esto es lo que te va a llegar:')+'<ul style="margin:0 0 16px;padding-left:20px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.6;color:#1d0b4a"><li>Un correo al mes, el primer martes, con una idea práctica y algo concreto para hacer esa semana.</li><li>Mis guías gratis nuevas, antes que nadie.</li><li>Nada de spam. Si un día no te sirve, te das de baja con un clic al final de cualquier correo.</li></ul>'+p('Un favor pequeño: responde este correo con un «hola». Así tu correo sabe que me conoces y mis mensajes no se van a Spam.')+p('Nos leemos,<br>Alexandra')
emails.append(('bienvenida-1','¿Quién te escribe? (y qué te va a llegar)','Una vez al mes, nada de relleno.',b1))
lis=''.join(f'<li style="margin-bottom:6px"><a href="{BASE}materiales/{s}/" style="color:#6300ff;font-weight:bold">{t}</a>: {d}</li>' for (s,t,_,_),d in zip(G,['hacia dónde vas.','cuánto vale un cliente y dónde se pierden tus ventas.','qué mirar antes de juzgar un anuncio.','si tu publicidad te deja plata.','qué necesita un plan para funcionar.','qué hacer tú y qué delegar.']))
b2=p(HOLA)+p('El error que más veo no es elegir mal la red social ni hacer un mal anuncio. Es empezar a invertir sin saber cuánto puedes pagar, como máximo, por conseguir un cliente.')+p('Sin ese número, cualquier resultado parece bueno o malo según el ánimo del día. Con él, sabes si seguir, ajustar o apagar.')+p('Para llegar a ese número y a otros igual de importantes, armé 6 guías gratis. Aquí están todas, en el orden en que te recomiendo usarlas:')+f'<ol style="margin:0 0 16px;padding-left:20px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.6;color:#1d0b4a">{lis}</ol>'+btn('Ver todas las guías',BASE+'#materiales')+p('Alexandra')
emails.append(('bienvenida-2','El error que más veo en negocios que parten con publicidad','Y no es elegir mal la red social.',b2))
b3=p(HOLA)+p('Te quiero hacer una sola pregunta: <b>¿qué es lo que más te cuesta hoy con el marketing de tu negocio?</b>')+p('Responde este correo con una o dos líneas. Leo todas las respuestas y con ellas decido qué guía hago después.')+p('Y si prefieres verlo conmigo, en vivo y aplicado a tu caso, tengo una asesoría 1 a 1 de 60 minutos ($50.000). Salimos con tus números claros y los próximos pasos definidos.')+btn('Quiero una asesoría',WA)+p('Gracias por estar aquí,<br>Alexandra')
emails.append(('bienvenida-3','¿Qué es lo que más te cuesta hoy?','Tu respuesta decide mi próxima guía.',b3))
idx=[]
for name,subj,pre,body in emails:
    open(f'{OUT}/{name}.html','w').write(wrap(pre,body,*(['porque te sumaste a Negocios que Crecen by Alexitta'] if name.startswith('bienvenida') else []))); idx.append(f'{name}\t{subj}\t{pre}')
open(f'{OUT}/asuntos.tsv','w').write('\n'.join(idx)+'\n')
print('\n'.join(idx))
