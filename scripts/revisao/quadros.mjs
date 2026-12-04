// Amora: tira quadros de um vídeo para olhar (placa, rosto, legenda sobre o rosto, logo, texto na tela).
// Uso: node quadros.mjs <video> [quantos=12]   ->  imprime a pasta com os PNGs (540 px de largura) e a duração.
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const [video, n = "12"] = process.argv.slice(2);
if (!video || !fs.existsSync(video)) { console.error("uso: node quadros.mjs <video> [quantos]"); process.exit(1); }
const info = execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration:stream=width,height", "-of", "json", video], { encoding: "utf8" });
const j = JSON.parse(info);
const dur = parseFloat(j.format.duration);
const st = j.streams.find((s) => s.width) || {};
const out = fs.mkdtempSync(path.join(os.tmpdir(), "amora-quadros-"));
const k = Math.max(1, Math.min(40, parseInt(n, 10)));
for (let i = 0; i < k; i++) {
  const t = ((i + 0.5) * dur) / k;
  execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", t.toFixed(2), "-i", video, "-frames:v", "1", "-vf", "scale=540:-2", path.join(out, `q${String(i + 1).padStart(2, "0")}_${t.toFixed(1)}s.png`)]);
}
console.log(JSON.stringify({ pasta: out, duracao_s: +dur.toFixed(1), largura: st.width, altura: st.height, quadros: k }));
