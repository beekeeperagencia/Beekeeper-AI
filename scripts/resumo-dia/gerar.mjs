// Creuza: gera a imagem "O que foi feito hoje" de um cliente a partir de um JSON de resumo.
// Uso: node gerar.mjs <resumo.json>   ->  reports/<slug>/resumo-dia/AAAA-MM-DD.png (1080 px de largura)
// O JSON (montado pela Creuza a partir do livro do dia):
// { cliente, slug, data:"AAAA-MM-DD", subtitulo, logo:"caminho absoluto do logo",
//   tema:{fundo, fundo2, destaque, texto, fonte}, kpis:[{numero, rotulo}] (0 a 4),
//   blocos:[{icone:"site|busca|google|redes|anuncios|video|arte|atendimento|relatorio", titulo,
//            itens:[{destaque, texto}], imagens:[{arquivo, legenda}]}],
//   proximos:["..."], site:"dominio.com.br" }
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer-core";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const RAIZ = "C:/Users/Jonas/Documents/Beekeeper-AI";
const MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"];

const fonte = process.argv[2];
if (!fonte) { console.error("uso: node gerar.mjs <resumo.json>"); process.exit(1); }
const R = JSON.parse(fs.readFileSync(fonte, "utf8"));
for (const c of ["cliente", "slug", "data"]) if (!R[c]) throw new Error("falta " + c);
const blob = JSON.stringify(R);
if (/[—–]/.test(blob)) throw new Error("sem travessão no texto");
if (!(R.blocos || []).length) { console.log("nada produzido: sem imagem"); process.exit(0); }
const [a, m, d] = R.data.split("-");
R.dataExtenso = `${+d} de ${MESES[+m - 1]} de ${a}`;
const url = (p) => (p && fs.existsSync(p) ? pathToFileURL(p).href : null);
R.logo = url(R.logo);
for (const b of R.blocos) for (const im of b.imagens || []) im.arquivo = url(im.arquivo);
for (const b of R.blocos) b.imagens = (b.imagens || []).filter((x) => x.arquivo);

const pasta = path.join(RAIZ, "reports", R.slug, "resumo-dia");
fs.mkdirSync(pasta, { recursive: true });
const html = fs.readFileSync(new URL("./modelo.html", import.meta.url), "utf8")
  .replace("<script>\nconst R=window.RESUMO;", "<script>window.RESUMO=" + JSON.stringify(R).replace(/</g, "\\u003c") + ";\nconst R=window.RESUMO;");
const tmp = path.join(pasta, `.${R.data}.html`);
fs.writeFileSync(tmp, html);

const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ["--allow-file-access-from-files"] });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1350, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(tmp).href, { waitUntil: "networkidle0", timeout: 30000 }).catch(() => {});
  await page.evaluate(() => document.fonts && document.fonts.ready);
  const saida = path.join(pasta, `${R.data}.png`);
  await page.screenshot({ path: saida, fullPage: true });
  console.log(saida);
} finally {
  await browser.close();
  fs.rmSync(tmp, { force: true });
}
