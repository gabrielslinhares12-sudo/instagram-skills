import { chromium } from 'playwright-core';
import { resolve } from 'node:path';
let b; try { b = await chromium.launch({ channel: 'chrome' }); } catch { b = await chromium.launch(); }
const p = await b.newPage({ viewport: { width: 2160, height: 2700 } });
await p.goto('file://' + resolve(process.argv[2])); await p.waitForTimeout(1200);
await p.screenshot({ path: process.argv[3], type: 'jpeg', quality: 95 }); await b.close();
