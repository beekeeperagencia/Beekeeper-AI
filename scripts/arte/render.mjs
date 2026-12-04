// Nami: transforma uma arte feita em HTML/CSS num PNG do tamanho certo (Chrome sem janela).
// Uso: node render.mjs <arte.html> <saida.png> [largura=1080] [altura=1350]
//   feed 1080x1350 · stories e capa de Reels 1080x1920 · carrossel: um HTML por slide
// Use quando o cliente não tiver gerador próprio (ex.: Marrom tem ARTES-MODELOS/...). Fontes do Google carregam pela internet.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const require = createRequire("C:/Users/Jonas/Documents/Beekeeper-AI/scripts/resumo-dia/package.json");
const puppeteer = require("puppeteer-core");
const [src, out, w = "1080", h = "1350"] = process.argv.slice(2);
if (!src || !out || !fs.existsSync(src)) { console.error("uso: node render.mjs <arte.html> <saida.png> [largura] [altura]"); process.exit(1); }
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
const browser = await puppeteer.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: true, args: ["--allow-file-access-from-files"] });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: +w, height: +h, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(path.resolve(src)).href, { waitUntil: "networkidle0", timeout: 30000 }).catch(() => {});
  await page.evaluate(() => document.fonts && document.fonts.ready);
  await page.screenshot({ path: out, clip: { x: 0, y: 0, width: +w, height: +h } });
  console.log(path.resolve(out));
} finally { await browser.close(); }
