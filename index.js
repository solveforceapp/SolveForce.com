const fs = require('fs');
const path = require('path');

function displayCodex() {
  const codexPath = path.join(__dirname, 'Language_Fusion_Codex.md');
  if (!fs.existsSync(codexPath)) {
    console.error('Codex file not found.');
    return;
  }
  const content = fs.readFileSync(codexPath, 'utf-8');
  const lines = content.split('\n').slice(0, 20).join('\n');
  console.log('=== Language Fusion Codex Preview ===');
  console.log(lines);
  console.log('\n...');
}

if (require.main === module) {
  displayCodex();
}

module.exports = { displayCodex };
