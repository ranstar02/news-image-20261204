// news-image-20261204: copies the pre-rendered front-page image to the
// make.fun output directory. Node 22, standard library only. The copy is
// byte-for-byte deterministic: the same entry.png is shipped in the repo
// and copied unchanged on every run.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
