const fs = require('fs');
const path = require('path');

const src = path.join(__dirname, 'index.js');
const outDir = path.join(__dirname, 'dist');
const outFile = path.join(outDir, 'bundle.js');

if (!fs.existsSync(outDir)) {
  fs.mkdirSync(outDir);
}

fs.copyFileSync(src, outFile);
console.log('Build completed.');

