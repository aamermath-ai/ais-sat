// Minifies inline <script> and <style> code for source/perf.py.
// Reads JSON [{k:"js"|"css", c:"code"}] on stdin, writes JSON [minified code or null] on stdout.
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const esbuild = require("esbuild");
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", d => (input += d));
process.stdin.on("end", () => {
  const items = JSON.parse(input);
  const out = items.map(({ k, c }) => {
    try {
      return esbuild.transformSync(c, { loader: k, minify: true, legalComments: "inline", charset: "utf8" }).code.trim();
    } catch (e) {
      return null; // keep the original code if esbuild cannot parse it
    }
  });
  process.stdout.write(JSON.stringify(out));
});
