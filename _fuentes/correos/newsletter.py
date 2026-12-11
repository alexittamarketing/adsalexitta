# Newsletter mensual «Negocios que Crecen by Alexitta». Uso: python3 newsletter.py  -> newsletter-2027-01.html
import re
src=open('generar.py').read()
ns={}; exec(src.split('emails=[]')[0].replace("OUT='/mnt/project-files/comunidad-correo/correos'","OUT='.'"), ns)
p,btn,wrap,HOLA,BASE,WA=ns['p'],ns['btn'],ns['wrap'],ns['HOLA'],ns['BASE'],ns['WA']
F='font-family:Arial,Helvetica,sans-serif'
def h(t): return f'<p style="margin:28px 0 10px;{F};font-size:12px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:#6300ff">{t}</p>'
def news(n,tit,que,haz): return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 14px;background:#f5f2ff;border-radius:12px"><tr><td style="padding:18px 20px">
<p style="margin:0 0 6px;{F};font-size:17px;font-weight:bold;line-height:1.35;color:#2e0a75">{n}. {tit}</p>
<p style="margin:0 0 10px;{F};font-size:15px;line-height:1.6;color:#1d0b4a">{que}</p>
<p style="margin:0;{F};font-size:15px;line-height:1.6;color:#1d0b4a"><b style="color:#6300ff">Qué haría yo:</b> {haz}</p></td></tr></table>'''
body=(p(HOLA)
+p('Este es el primer newsletter de <b>Negocios que Crecen</b>. La idea es simple: una vez al mes te cuento lo que cambió en marketing digital y sí te afecta, un tip para aplicar esa misma semana y un recurso que vale la pena guardar. Lo lees en 5 minutos.')
+h('Lo que cambió y sí te afecta')
+news(1,'Instagram ya no recomienda contenido con IA realista sin etiqueta',
 'Desde el 2 de diciembre, si publicas una imagen o video hecho con IA que parece real y no lo marcas como tal, Instagram no lo muestra a personas que no te siguen. Aplica a todas las cuentas.',
 'si usas IA para tus fotos de producto o tus Reels, actívale la etiqueta "Información de IA" al publicar. Perder alcance por no marcarla es un error fácil de evitar.')
+news(2,'WhatsApp mueve los Estados a la pestaña Chats',
 'Desde comienzos de diciembre, WhatsApp está mostrando los Estados arriba de tus conversaciones, donde todos miran varias veces al día. Con este cambio también se vienen anuncios entre los Estados, pero llegan de a poco y todavía no hay fecha confirmada para Chile.',
 'si tu negocio vende por WhatsApp, vuelve a publicar Estados: una novedad, un antes y después o una pregunta frecuente, dos o tres veces por semana. Ahora se ven mucho más.')
+news(3,'Google empieza a mostrar anuncios dentro de sus respuestas con IA',
 'Google confirmó en diciembre que los anuncios de búsqueda pueden aparecer dentro de las respuestas de IA cuando alguien busca algo con intención de compra. Por ahora funciona solo en 12 mercados en inglés, no en Chile.',
 'no cambies nada todavía en tus campañas. Lo que sí sirve desde hoy: que tu página responda con claridad las preguntas que te hacen tus clientes. Eso es lo que la IA lee para recomendar.')
+h('El tip del mes')
+p('Enero es el mes en que más gente "parte de cero" con la publicidad y la apaga en febrero porque "no funcionó". Antes de poner un peso, define un solo número: <b>cuánto puedes pagar, como máximo, por una consulta</b>. Se calcula así: lo máximo que pagarías por conseguir un cliente, multiplicado por cuántas de cada 10 consultas terminan comprando.')
+p('Ejemplo: si un cliente te deja $60.000 de margen y podrías pagar hasta $20.000 por conseguirlo, y cierras 3 de cada 10 consultas, tu techo es $20.000 × 0,3 = <b>$6.000 por consulta</b>. Con ese número sabes en la primera semana si vas bien, sin depender del ánimo.')
+h('El recurso del mes')
+p('Para hacer ese cálculo con tus números, con un ejemplo completo y un semáforo para revisar semana a semana, usa mi guía gratis <b>Cómo interpretar el costo de tus consultas</b>.')
+btn('Abrir la guía gratis',BASE+'materiales/como-interpretar-el-costo-de-tus-consultas/')
+p('Y si quieres que lo veamos juntos aplicado a tu negocio, tengo una asesoría 1 a 1 de 60 minutos. <a href="'+WA+'" style="color:#6300ff;font-weight:bold">Escríbeme por WhatsApp</a>.')
+p('¿Hay algún tema que quieras que trate el próximo mes? Responde este correo y cuéntame. Leo todas las respuestas.')
+p('Que tengas un gran comienzo de año,<br>Alexandra<br>Alexitta Marketing'))
asunto='Lo que cambió en diciembre (y el único número que necesitas en enero)'
pre='3 cambios que sí te afectan, un tip y un recurso. Se lee en 5 minutos.'
open('newsletter-2027-01.html','w').write(wrap(pre,body,'porque te sumaste a Negocios que Crecen by Alexitta'))
print(asunto); print(pre)
