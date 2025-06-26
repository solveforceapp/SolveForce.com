const fs = require('fs');
const path = require('path');

const codexPath = path.join(__dirname, 'logos_genesis_codex.json');

function printCodex() {
  const data = JSON.parse(fs.readFileSync(codexPath, 'utf8'));
  console.log(`Codex: ${data.codex_id}`);
  console.log(`Version: ${data.version}`);
  console.log('Modules:');
  data.modules.forEach((mod) => {
    console.log(`- [${mod.module_id}] ${mod.name} (${mod.type})`);
  });
}

if (require.main === module) {
  printCodex();
}
