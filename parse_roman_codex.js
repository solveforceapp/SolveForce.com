const fs = require('fs');
const path = require('path');

const file = path.join(__dirname, 'src', 'roman_codex_table.md');
const content = fs.readFileSync(file, 'utf8');

const lines = content.split(/\r?\n/);
const entries = [];
for (const line of lines) {
  const trimmed = line.trim();
  if (!trimmed.startsWith('|') || trimmed.startsWith('|--')) continue;
  const parts = trimmed.split('|').map(part => part.trim());
  if (parts[1] === 'Roman') continue;
  if (parts.length < 5) continue;
  const [ , roman, value, concept, interpretation ] = parts;
  entries.push({ roman, value, concept, interpretation });
}

const outFile = path.join(__dirname, 'roman_codex.json');
fs.writeFileSync(outFile, JSON.stringify(entries, null, 2));
console.log(`Parsed ${entries.length} entries to ${outFile}`);
