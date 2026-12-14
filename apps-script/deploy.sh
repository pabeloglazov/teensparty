#!/usr/bin/env bash
# Выкладка сервера Apps Script без редактора: код из этой папки → новая версия → тот же адрес публикации.
# Нужен вход: clasp login (один раз на машине). Использование: ./deploy.sh "описание версии"
set -euo pipefail
SCRIPT_ID=11t4ZVKy6krtO7X0wCWSpvXd6iTA0oG359JZYQYrnPrvKqpUt1PDzhkdn
DEPLOY_ID=AKfycbw1J4PnxNLtZ8H8dCWhJpTiAeA2V-X5RWmJdB6VQPr_IFzemiKS-y_SW50PvR0dAnL6Cg
DESC="${1:-update}"
SRC="$(cd "$(dirname "$0")" && pwd)"
W="${GAS_WORKDIR:-$HOME/.gas-sol-teens}"
if [ ! -f "$W/.clasp.json" ]; then mkdir -p "$W"; (cd "$W" && clasp clone "$SCRIPT_ID" >/dev/null); fi
cd "$W"
clasp pull >/dev/null                       # свежие Join.html, Admin.html, appsscript.json из проекта
cp "$SRC/Code.gs" Code.js; cp "$SRC/Teen.gs" Teen.js
clasp push -f >/dev/null
V=$(clasp create-version "$DESC" 2>&1 | grep -oE '[0-9]+' | tail -1)
clasp update-deployment "$DEPLOY_ID" -V "$V" -d "v$V $DESC" >/dev/null
echo "deployed version $V"
