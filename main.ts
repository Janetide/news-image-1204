import { chmodSync, copyFileSync, existsSync, mkdirSync, readdirSync, rmSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = "/output";
const src = join(here, "entry.png");

function makeWritable(p: string): void {
  const st = statSync(p);
  if (st.isDirectory()) {
    for (const e of readdirSync(p)) makeWritable(join(p, e));
    try { chmodSync(p, 0o755); } catch { /* already writable or not ours */ }
  } else {
    try { chmodSync(p, 0o644); } catch { /* unlink needs only the parent dir */ }
  }
}

if (!existsSync(out)) mkdirSync(out, { recursive: true });
for (const e of readdirSync(out)) {
  const p = join(out, e);
  makeWritable(p);
  rmSync(p, { recursive: true, force: true });
}
copyFileSync(src, join(out, "entry.png"));
