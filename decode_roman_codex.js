const fs = require('fs');
const path = require('path');

const inputFile = path.join(__dirname, 'roman_codex_base64.txt');
const outputFile = path.join(__dirname, 'src', 'roman_codex_table.md');

try {
  const base64Data = fs.readFileSync(inputFile, 'utf8').replace(/\s+/g, '');
  const decoded = Buffer.from(base64Data, 'base64').toString('utf8');
  fs.writeFileSync(outputFile, decoded);
  console.log(`Decoded data written to ${outputFile}`);
} catch (err) {
  console.error('Failed to decode codex:', err.message);
  process.exit(1);
}
