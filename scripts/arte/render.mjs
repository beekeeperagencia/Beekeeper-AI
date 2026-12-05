// Nami: transforma uma arte feita em HTML/CSS num PNG do tamanho certo (Chrome sem janela).
// Uso: node render.mjs <arte.html> <saida.png> [largura=1080] [altura=1350]
//   feed 1080x1350 · stories e capa de Reels 1080x1920 · carrossel: um HTML por slide
// Use quando o cliente não tiver gerador próprio (ex.: Marrom tem ARTES-MODELOS/...). Fontes do Google carregam pela internet.
// Roda no notebook (Chrome instalado + puppeteer-core do resumo-dia) e na nuvem (puppeteer desta pasta, com Chrome próprio).
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const CANDIDATOS_CHROME = [
  process.env.CHROME_PATH,
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium", "/usr/bin/chromium-browser",
].filter(Boolean);

function carregarPuppeteer() {
  const lugares = [path.join(AQUI, "package.json"), path.join(AQUI, "..", "resumo-dia", "package.json")];
  for (const lugar of lugares) {
    const req = createRequire(lugar);
    for (const nome of ["puppeteer", "puppeteer-core"]) {
      try { return { puppeteer: req(nome), nome }; } catch { /* tenta o próximo */ }
    }
  }
  console.error("puppeteer não encontrado: rode 'npm install' em scripts/arte");
  process.exit(1);
}

const [src, out, w = "1080", h = "1350"] = process.argv.slice(2);
if (!src || !out || !fs.existsSync(src)) { console.error("uso: node render.mjs <arte.html> <saida.png> [largura] [altura]"); process.exit(1); }
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });

const { puppeteer, nome } = carregarPuppeteer();
const chrome = CANDIDATOS_CHROME.find((p) => fs.existsSync(p));
const opcoes = { headless: true, args: ["--allow-file-access-from-files", "--no-sandbox"] };
if (chrome) opcoes.executablePath = chrome;
else if (nome === "puppeteer-core") { console.error("Chrome não encontrado: defina CHROME_PATH"); process.exit(1); }

const browser = await puppeteer.launch(opcoes);
try {
  const page = await browser.newPage();
  await page.setViewport({ width: +w, height: +h, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(path.resolve(src)).href, { waitUntil: "networkidle0", timeout: 30000 }).catch(() => {});
  await page.evaluate(() => document.fonts && document.fonts.ready);
  await page.screenshot({ path: out, clip: { x: 0, y: 0, width: +w, height: +h } });
  console.log(path.resolve(out));
} finally { await browser.close(); }
