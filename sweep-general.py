import os, sys, json, time, urllib.request, urllib.parse
sys.path.insert(0, "/mnt/d/0_PROJECT/openarms/src")
TOKEN = os.environ.get("OPENARMS_TELEGRAM_BOT_TOKEN", "")
CHAT = "-1004428424045"
GENERAL = 1
LEDGER = "/home/mjk79/.openarms/state/hygiene-ledger.jsonl"

if not TOKEN:
    print("NO TOKEN"); sys.exit(1)

def api(method, **params):
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{method}", data=data)
    try:
        return json.load(urllib.request.urlopen(req, timeout=20))
    except urllib.error.HTTPError as e:
        return {"ok": False, "error": f"HTTP {e.code}"}

# fetch General messages via MTProto observe
def fetch_general():
    import subprocess
    out = subprocess.run(
        ["python3", "-m", "core.cli", "observe", "read", "--chat", CHAT, "--thread", str(GENERAL),
         "--session", "/home/mjk79/.openarms/credentials/telegram_mtproto.session"],
        capture_output=True, text=True, env={**os.environ, "PYTHONPATH": "/mnt/d/0_PROJECT/openarms/src"},
    )
    rows = []
    for line in out.stdout.splitlines():
        line = line.strip()
        if line.startswith("{") and '"message_id"' in line:
            try: rows.append(json.loads(line))
            except: pass
    return rows

rows = fetch_general()
print(f"General 메시지 수집: {len(rows)}")
os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
deleted, failed = 0, 0
with open(LEDGER, "a", encoding="utf-8") as led:
    for r in rows:
        mid = r.get("message_id")
        text = (r.get("text") or "")[:60].replace("\n", " ")
        res = api("deleteMessage", chat_id=CHAT, message_id=mid)
        ok = res.get("ok")
        rec = {"ts": "2026-07-08", "action": "hygiene_sweep_general", "chat": CHAT, "thread": GENERAL,
               "message_id": mid, "reason": "dead-repo openarms-private/hexpack debris, non-canonical", "snippet": text, "ok": ok}
        led.write(json.dumps(rec, ensure_ascii=False) + "\n")
        if ok: deleted += 1
        else: failed += 1; print(f"  fail {mid}: {res.get('error') or res.get('description')}")
        time.sleep(0.3)
print(f"삭제 {deleted}, 실패 {failed}. ledger={LEDGER}")
