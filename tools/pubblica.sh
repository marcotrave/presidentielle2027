#!/usr/bin/env bash
# Pubblica sul sito le modifiche in corso: controllo, commit, allineamento con GitHub, push.
# Uso:  bash tools/pubblica.sh "Aggiornamento 2026-12-04"
# Esce con 0 e stampa PUBBLICATO solo se il commit è davvero su GitHub.
set -u
msg="${1:?serve un messaggio di commit}"
cd "$(git rev-parse --show-toplevel)" || exit 2
G=(git -c user.name="Osservatorio Présidentielle (Claude)" -c user.email="noreply@anthropic.com")
python3 tools/controlla.py >/tmp/controllo.txt || { echo "ERRORE: i dati non passano il controllo, non pubblico"; sed -n '/^ERRORI/,$p' /tmp/controllo.txt; exit 3; }
git add -A
if git diff --cached --quiet; then echo "Niente da pubblicare."; else "${G[@]}" commit -q -m "$msg" || { echo "ERRORE: commit fallito"; exit 4; }; fi
for tentativo in 1 2 3; do
  if git fetch -q origin main 2>/dev/null; then
    "${G[@]}" rebase -q FETCH_HEAD >/dev/null 2>&1 || { git rebase --abort 2>/dev/null; echo "ERRORE: conflitto con GitHub, rebase annullato"; exit 5; }
  fi
  if git -c push.negotiate=true push -q origin HEAD:main 2>/dev/null; then
    git fetch -q origin main
    [ "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" ] && { echo "PUBBLICATO: $(git log -1 --format='%h %s')"; exit 0; }
  fi
  sleep 5
done
echo "ERRORE: push non riuscito dopo 3 tentativi"; exit 6
