// Genera el PDF de un material gratis + imágenes de vista previa para su landing.
// Uso: node _fuentes/build.js mi-negocio-en-una-pagina
// Luego: python3 _fuentes/campos_pdf.py mi-negocio-en-una-pagina  (agrega los campos rellenables)
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const slug = process.argv[2] || "mi-negocio-en-una-pagina";
const SRC = path.join(__dirname, slug);
const OUT = path.join(__dirname, "..", "materiales", slug);
const TMP = path.join(__dirname, ".build", slug);
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(TMP, { recursive: true });

const asset = f => fs.readFileSync(path.join(__dirname, "assets", f), "utf8");
const X = "M381.83 782.89L344.1 816.29V779.2L361.12 764.43L344.1 749.66V711.92L381.83 745.96L426.46 704.86V743.23L402.06 764.43L426.46 785.62V824Z";
// El nombre del material se toma del <title> de su plantilla.html
const NOMBRE = (fs.readFileSync(path.join(SRC, "plantilla.html"), "utf8").match(/<title>(.*?) ·/) || [, "tu material"])[1];
const CTA_URL = "https://wa.me/56953844427?text=" + encodeURIComponent(`Hola Alexandra, descargué ${NOMBRE} y quiero agendar una ASESORÍA 1 a 1`);
// Precio de la asesoría 1 a 1: déjalo vacío para no mostrarlo. Ej: "$00.000"
const PRECIO_ASESORIA = "$50.000";
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

function sheet(ej) {
  const { CASILLAS, NUMEROS } = require(path.join(SRC, "contenido.js"));
  // f(name, multiline): devuelve el atributo para el campo rellenable o el texto escrito a mano del ejemplo
  const attr = (name, multi) => (ej ? "" : ` data-field="${name}"${multi ? ' data-multi="1"' : ""}`);
  const hand = name => (ej && ej[name] ? `<span class="hand">${esc(ej[name])}</span>` : "");
  const box = key => {
    const c = CASILLAS[key];
    return `<div class="box"><div class="bh"><span class="n">${c.n}</span><h3>${c.t}</h3></div><p class="hint">${c.h}</p><div class="area"${attr(key, true)}>${hand(key)}</div></div>`;
  };
  const nums = NUMEROS.map(([k, l]) => `<div>${l}<span${attr(k)}>${hand(k)}</span></div>`).join("");
  return `
  <div class="sheet">
    ${ej ? '<span class="stamp">EJEMPLO COMPLETADO</span>' : ""}
    <div class="shead">
      <div class="ttl"><svg viewBox="344.1 704.9 82.4 119.1"><path d="${X}"/></svg><h1>Mi negocio en una página</h1></div>
      <div class="meta"><span>Negocio <i style="width:1.5in"${attr("negocio")}>${hand("negocio")}</i></span><span>Fecha <i style="width:.7in"${attr("fecha")}>${hand("fecha")}</i></span></div>
    </div>
    <div class="grid">
      <div class="box full hl"><div class="bh"><span class="n">1</span><h3>Mi negocio en una frase</h3></div>
        <p class="hint">Si alguien te pregunta a qué te dedicas, esto es lo que respondes. Completa los espacios.</p>
        <div class="frase"><span>Ayudo a</span><span class="ln wide"${attr("frase_quien")}>${hand("frase_quien")}</span><span>a</span><span class="ln"${attr("frase_que")}>${hand("frase_que")}</span><span>con</span><span class="ln"${attr("frase_como")}>${hand("frase_como")}</span></div>
      </div>
      ${box("objetivo")}${box("cliente")}
      ${box("propuesta")}${box("oferta")}
      ${box("canales")}
      <div class="box"><div class="bh"><span class="n">7</span><h3>Mis números hoy</h3></div><p class="hint">Del último mes. Sin publicidad: $0. Sin el dato: «no lo sé».</p><div class="nums">${nums}</div></div>
      <div class="box full"><div class="bh"><span class="n">8</span><h3>Mis prioridades comerciales</h3></div>
        <p class="hint">Tres acciones que te acercan al objetivo de la casilla 2, y lo que vas a dejar de hacer para tener tiempo.</p>
        <div class="prio">
          <div><em>PRIORIDAD 1</em><div class="area"${attr("prioridad_1", true)}>${hand("prioridad_1")}</div></div>
          <div><em>PRIORIDAD 2</em><div class="area"${attr("prioridad_2", true)}>${hand("prioridad_2")}</div></div>
          <div><em>PRIORIDAD 3</em><div class="area"${attr("prioridad_3", true)}>${hand("prioridad_3")}</div></div>
          <div class="stop"><em>DEJO DE HACER</em><div class="area"${attr("dejo", true)}>${hand("dejo")}</div></div>
        </div>
      </div>
    </div>
    <div class="next"><b>Mi próximo paso esta semana</b><span class="ln"${attr("proximo")}>${hand("proximo")}</span></div>
  </div>
  <div class="foot"><span><b>alexitta marketing</b> · Plantilla MAPA</span><span>¿Dudas? Escríbeme por WhatsApp: +56 9 5384 4427</span></div>`;
}

(async () => {
  const hasContenido = fs.existsSync(path.join(SRC, "contenido.js"));
  const EJEMPLO = hasContenido ? require(path.join(SRC, "contenido.js")).EJEMPLO : null;
  let html = fs.readFileSync(path.join(SRC, "plantilla.html"), "utf8");
  const logo = asset("logo.svg");
  html = html
    .replaceAll("{{LOGO}}", logo)
    .replaceAll("{{LOGO_COLOR}}", logo)
    .replaceAll("{{X}}", X)
    .replaceAll("{{QR}}", asset("qr-asesoria.svg"))
    .replaceAll("{{QR_RUTA}}", asset("qr-ruta.svg"))
    .replaceAll("{{QR_EQUIPO}}", asset("qr-equipo.svg"))
    .replaceAll("{{PRECIO_ASESORIA}}", PRECIO_ASESORIA ? `<div class="price">${PRECIO_ASESORIA}<small>CLP · 60 minutos</small></div>` : "")
    .replaceAll("{{CTA_URL}}", esc(CTA_URL))
    .replace("{{SHEET_BLANK}}", () => sheet(null))
    .replace("{{SHEET_EXAMPLE}}", () => sheet(EJEMPLO));
  const htmlPath = path.join(TMP, "render.html");
  fs.writeFileSync(htmlPath, html);

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 816, height: 1056 } });
  await page.goto("file://" + htmlPath, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);

  // Posiciones de los campos rellenables (elementos con data-field), en puntos PDF y con su página
  const fields = await page.evaluate(() => {
    const secs = [...document.querySelectorAll("section.page")];
    return secs.flatMap((sec, pageIndex) => {
      const s = sec.getBoundingClientRect();
      return [...sec.querySelectorAll("[data-field]")].map(el => {
        const r = el.getBoundingClientRect();
        return { page: pageIndex, name: el.dataset.field, multi: !!el.dataset.multi, x: (r.left - s.left) * 0.75, y: (r.top - s.top) * 0.75, w: r.width * 0.75, h: r.height * 0.75 };
      });
    });
  });
  fs.writeFileSync(path.join(TMP, "campos.json"), JSON.stringify({ fields }, null, 1));

  await page.pdf({ path: path.join(TMP, "base.pdf"), width: "8.5in", height: "11in", printBackground: true, preferCSSPageSize: true });

  // Vistas previas para la landing (una por página)
  const pages = await page.$$("section.page");
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: path.join(OUT, `vista-${i + 1}.png`), scale: "device" });
  }
  await browser.close();

  // Landing de descarga (materiales/<slug>/index.html)
  const landingSrc = path.join(SRC, "landing.html");
  if (fs.existsSync(landingSrc)) {
    const ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0 5-5m-5 5-5-5M5 20h14"/></svg>';
    const landing = fs.readFileSync(landingSrc, "utf8")
      .replaceAll("{{LOGO}}", logo)
      .replaceAll("{{X}}", X)
      .replaceAll("{{ICON_DL}}", ICON_DL)
      .replaceAll("{{PDF}}", `${slug}.pdf`)
      .replaceAll("{{CTA_URL}}", esc(CTA_URL))
      .replaceAll("{{PRECIO_ASESORIA}}", PRECIO_ASESORIA ? `<div class="price">${PRECIO_ASESORIA}<small>CLP · 60 minutos</small></div>` : "");
    fs.writeFileSync(path.join(OUT, "index.html"), landing);
  }
  console.log("ok", fields.length, "campos,", pages.length, "páginas");
})();
