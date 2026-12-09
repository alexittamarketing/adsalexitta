// Contenido de la plantilla "Mi negocio en una página" y del ejemplo completado.
// Edita los textos aquí y vuelve a correr: node _fuentes/build.js mi-negocio-en-una-pagina

const CASILLAS = {
  objetivo: { n: 2, t: "Mi objetivo para los próximos 90 días", h: "Qué quiero lograr, cuánto y para cuándo. Un solo objetivo principal." },
  cliente: { n: 3, t: "Mi cliente ideal", h: "Quién es, qué problema tiene, dónde lo encuentro y qué lo hace decidir." },
  propuesta: { n: 4, t: "Por qué me eligen", h: "Lo que resuelvo mejor que otros y cómo lo puedo demostrar." },
  oferta: { n: 5, t: "Lo que vendo", h: "Mis productos o servicios principales, sus precios y cuál me deja más margen." },
  canales: { n: 6, t: "Cómo me encuentran hoy", h: "Por dónde llegan hoy: recomendación, redes, anuncios, web… ¿Cuál funciona mejor? Si no haces publicidad, también vale." },
};

const NUMEROS = [
  ["n_ventas", "Ventas al mes"],
  ["n_clientes", "Clientes nuevos al mes"],
  ["n_ticket", "Ticket promedio (venta por cliente)"],
  ["n_inversion", "Inversión en publicidad al mes"],
  ["n_costo", "Costo por cliente (si haces publicidad)"],
];

const EJEMPLO = {
  negocio: "Estudio Núcleo (ejemplo)",
  fecha: "02/12",
  frase_quien: "mujeres de 35 a 55 que trabajan",
  frase_que: "recuperar fuerza y aliviar el dolor de espalda",
  frase_como: "pilates en grupos de máximo 6",
  objetivo: "Pasar de 48 a 70 alumnas con plan mensual al 31 de marzo. Que más de la mitad tome el plan de 8 clases.",
  cliente: "Mujer de 35 a 55, trabaja en oficina, con dolor de espalda. Ya probó el gimnasio y lo dejó. Vive o trabaja cerca de Providencia. Decide cuando una amiga se lo recomienda.",
  propuesta: "Grupos chicos: la profe corrige a cada una. Horarios antes y después de la oficina. Primera clase con evaluación de kinesióloga.",
  oferta: "Plan 8 clases: $64.000 al mes (el que más deja). Plan 4 clases: $38.000. Clase suelta: $12.000.",
  canales: "Recomendación de alumnas (la mayoría). Instagram sin anuncios. Anuncios en Meta: $150.000 al mes, no sé cuántas alumnas llegan por ahí.",
  n_ventas: "$2.650.000",
  n_clientes: "9",
  n_ticket: "$55.000",
  n_inversion: "$150.000",
  n_costo: "¿? no lo sé",
  prioridad_1: "Programa de referidos: 1 clase gratis por cada amiga que se inscriba.",
  prioridad_2: "Medir cuántas alumnas llegan desde los anuncios.",
  prioridad_3: "Llenar el horario de 7:30 am (hoy al 40%).",
  dejo: "Publicar todos los días sin plan. Descuentos de fin de mes.",
  proximo: "Preguntar a cada alumna nueva cómo nos conoció y anotarlo.",
};

module.exports = { CASILLAS, NUMEROS, EJEMPLO };
