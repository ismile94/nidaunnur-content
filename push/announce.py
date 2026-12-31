#!/usr/bin/env python3
"""Nida duyurularını (push/announcements.json) telefonlara gönderir.

GitHub'da Actions > "Duyuru gönder" düğmesi çalıştırır; elle çalıştırmayın.
Ek paket gerekmez; imza için `openssl` komutu kullanılır.

  announce.py check                                    dosyayı denetler
  announce.py reserve --id X --to test|all --plan P    kuralları denetler, sent.json'a yazar
  announce.py send --plan P                            gönderir; gitmeyeni sent.json'dan siler

Kayıt göndermeden ÖNCE yazılır: iş yarıda kalırsa duyuru ikinci kez gitmez.
"""
import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANGS = ("ar", "ckb", "de", "en", "es", "fr", "ha", "hi", "id", "ku", "nl", "pt", "ru", "tr")
# Uygulamadaki main_scaffold.dart `_openTarget` adları.
TARGETS = {"home", "quran", "khatm", "qibla", "dhikr", "calendar", "alarms", "qadha", "timetable"}
KEYS = {"id", "target", "link", "hours", "text"}
MAX_TITLE, MAX_BODY = 50, 160


class Stop(Exception):
    """Kullanıcıya gösterilecek hata."""


class Unsure(Exception):
    """İstek gitti ama yanıt gelmedi: duyuru gitmiş olabilir."""


# ── Dosya ──────────────────────────────────────────────────────────────────

def problems(doc):
    out = []
    items = doc.get("announcements") if isinstance(doc, dict) else None
    if not isinstance(items, list):
        return ["announcements listesi yok"]
    seen = set()
    for i, a in enumerate(items):
        if not isinstance(a, dict):
            out.append(f"[{i}]: duyuru {{ }} olmalı")
            continue
        w = str(a.get("id", i))
        for k in sorted(set(a) - KEYS):
            out.append(f"{w}: bilinmeyen alan: {k}")
        if not isinstance(a.get("id"), str) or not re.fullmatch(r"[a-z0-9-]{3,40}", a["id"]):
            out.append(f"{w}: id küçük harf, rakam ve - ile 3-40 karakter olmalı")
        elif a["id"] in seen:
            out.append(f"{w}: aynı id iki kez yazılmış")
        else:
            seen.add(a["id"])
        if "target" in a and a["target"] not in TARGETS:
            out.append(f"{w}: target şunlardan biri olmalı: {', '.join(sorted(TARGETS))}")
        if "link" in a and not (isinstance(a["link"], str) and re.fullmatch(r"https://[^\s/]+\S*", a["link"])):
            out.append(f"{w}: link https:// ile başlamalı")
        if "link" in a and "target" in a:
            out.append(f"{w}: link ve target birlikte olmaz")
        h = a.get("hours", 24)
        if not isinstance(h, int) or isinstance(h, bool) or not 1 <= h <= 72:
            out.append(f"{w}: hours 1-72 arası sayı olmalı")
        text = a.get("text")
        if not isinstance(text, dict) or not text:
            out.append(f"{w}: text boş")
            continue
        for lang, t in text.items():
            if lang not in LANGS:
                out.append(f"{w}: bilinmeyen dil: {lang}")
            for k, most in (("title", MAX_TITLE), ("body", MAX_BODY)):
                v = t.get(k) if isinstance(t, dict) else None
                if not isinstance(v, str) or not v.strip() or "\n" in v:
                    out.append(f"{w}.{lang}: {k} tek satır ve dolu olmalı")
                elif len(v) > most:
                    out.append(f"{w}.{lang}: {k} en çok {most} karakter olmalı, şimdi {len(v)}")
    return out


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Stop(f"{path.name} yok")
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise Stop(f"{path.name} bozuk: {e}")


def write(path, doc):
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_announcements(root):
    doc = read(root / "announcements.json")
    found = problems(doc)
    if found:
        raise Stop("announcements.json hatalı:\n - " + "\n - ".join(found))
    return {a["id"]: a for a in doc["announcements"]}


def fingerprint(a, lang):
    """Denenen metin ile herkese giden metin aynı mı?"""
    t = a["text"][lang]
    raw = json.dumps([t["title"], t["body"], a.get("target"), a.get("link")], ensure_ascii=False)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


# ── Kurallar ───────────────────────────────────────────────────────────────

def reserve(a, to, sent, allow_missing, now):
    """Gidecek dilleri döner ve [sent]'e yazar; olmazsa Stop."""
    entry = sent.get(a["id"], {})
    prints = {lang: fingerprint(a, lang) for lang in a["text"]}
    if to == "test":
        langs = sorted(prints)
        entry["test"] = {"at": now, "langs": prints}
    else:
        done = entry.get("all", {}).get("langs", {})
        langs = sorted(set(prints) - set(done))
        if not langs:
            raise Stop("Bu duyuru zaten herkese gönderildi. Yenisi için yeni bir id ile yazın.")
        tested = entry.get("test", {}).get("langs", {})
        if any(tested.get(x) != prints[x] for x in langs):
            raise Stop("Önce bu metni \"yalnızca bana\" gönderin; denemeden sonra değişen metin de yeniden denenmeli.")
        missing = [x for x in LANGS if x not in prints]
        if missing and not allow_missing:
            raise Stop(f"Eksik diller: {', '.join(missing)}. O dillerdeki kullanıcılara hiçbir şey gitmez. "
                       "Bilerek istiyorsanız \"eksik dillerle de gönder\" kutusunu işaretleyin.")
        entry["all"] = {"at": now, "langs": {**done, **{x: prints[x] for x in langs}}}
    sent[a["id"]] = entry
    return langs


def message(a, lang, to, now):
    t = a["text"][lang]
    ttl = a.get("hours", 24) * 3600
    data = {"announcement": a["id"]}
    data.update({k: a[k] for k in ("target", "link") if k in a})
    return {
        "topic": f"announce_test_{lang}" if to == "test" else f"announce_{lang}",
        "notification": {"title": t["title"], "body": t["body"]},
        "data": data,
        "android": {
            "ttl": f"{ttl}s",
            "notification": {"channel_id": "announcements_v1", "icon": "ic_stat_nida", "tag": a["id"]},
        },
        # sound yok: iPhone'da da sessiz gelir.
        "apns": {
            "headers": {"apns-priority": "10", "apns-push-type": "alert", "apns-expiration": str(int(now) + ttl)},
            "payload": {"aps": {"thread-id": "announcements"}},
        },
    }


# ── Firebase ───────────────────────────────────────────────────────────────

def b64(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def access_token(account):
    now = int(time.time())
    head = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    claims = b64(json.dumps({
        "iss": account["client_email"], "aud": "https://oauth2.googleapis.com/token", "iat": now, "exp": now + 600,
        "scope": "https://www.googleapis.com/auth/firebase.messaging",
    }).encode())
    unsigned = f"{head}.{claims}"
    with tempfile.NamedTemporaryFile("w", suffix=".pem") as f:  # yalnızca bu kullanıcı okuyabilir
        f.write(account["private_key"])
        f.flush()
        signature = subprocess.run(["openssl", "dgst", "-sha256", "-sign", f.name], input=unsigned.encode(),
                                   capture_output=True, check=True).stdout
    body = urllib.parse.urlencode({
        "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": f"{unsigned}.{b64(signature)}",
    }).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=30) as r:
        return json.load(r)["access_token"]


def firebase():
    raw = os.environ.get("FIREBASE_SERVICE_ACCOUNT", "").strip()
    if not raw:
        raise Stop("FIREBASE_SERVICE_ACCOUNT anahtarı yok (Settings > Secrets and variables > Actions).")
    try:
        account = json.loads(raw)
        token = access_token(account)
    except (json.JSONDecodeError, KeyError, subprocess.CalledProcessError, urllib.error.URLError) as e:
        # Hatanın içinde anahtar geçebilir; yalnızca türü yazılır.
        raise Stop(f"Firebase anahtarı kabul edilmedi ({type(e).__name__}).")
    url = f"https://fcm.googleapis.com/v1/projects/{account['project_id']}/messages:send"

    def post(msg, dry):
        req = urllib.request.Request(url, json.dumps({"message": msg, "validate_only": dry}).encode(), {
            "Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                r.read()
        except urllib.error.HTTPError as e:
            raise Stop(f"{e.code} {e.read().decode(errors='replace')[:300]}")
        except OSError as e:
            raise Unsure(str(e))

    return post


def send(a, to, langs, sent, post, now):
    """Önce hepsini Firebase'e denetletir, sonra gönderir. Gitmeyen diller
    [sent]'ten silinir; hataların listesini döner."""
    msgs = {x: message(a, x, to, now) for x in langs}
    failed, unsure = {}, {}
    for x, m in msgs.items():
        try:
            post(m, True)
        except (Stop, Unsure) as e:
            failed[x] = str(e)
    if failed:
        gone = set(langs)
    else:
        for x, m in msgs.items():
            try:
                post(m, False)
            except Stop as e:
                failed[x] = str(e)
            except Unsure as e:
                unsure[x] = str(e)
        gone = set(failed)
    kept = sent[a["id"]][to]["langs"]
    for x in gone:
        kept.pop(x, None)
    if not kept:
        del sent[a["id"]][to]
    if not sent[a["id"]]:
        del sent[a["id"]]
    return ([f"{x}: gitmedi: {e}" for x, e in failed.items()]
            + [f"{x}: yanıt gelmedi, gitmiş olabilir; yeniden gönderilmez: {e}" for x, e in unsure.items()])


# ── Komutlar ───────────────────────────────────────────────────────────────

def main(argv=None, root=HERE, connect=firebase):
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=("check", "reserve", "send"))
    p.add_argument("--id")
    p.add_argument("--to", choices=("test", "all"))
    p.add_argument("--allow-missing", action="store_true")
    p.add_argument("--plan", type=Path)
    o = p.parse_args(argv)
    items = load_announcements(root)
    sent = read(root / "sent.json")
    if o.command == "check":
        print(f"{len(items)} duyuru, hepsi doğru.")
        return
    if o.command == "reserve":
        if o.id not in items:
            raise Stop(f"'{o.id}' adlı duyuru yok. Olanlar: {', '.join(items) or 'hiç yok'}")
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
        langs = reserve(items[o.id], o.to, sent, o.allow_missing, now)
        write(root / "sent.json", sent)
        write(o.plan, {"id": o.id, "to": o.to, "langs": langs})
        print(f"{o.id}: {', '.join(langs)}")
        return
    plan = read(o.plan)
    a = items[plan["id"]]
    try:
        post = connect()
    except Stop:
        def post(*_):
            raise Stop("bağlantı yok")
        send(a, plan["to"], plan["langs"], sent, post, time.time())
        write(root / "sent.json", sent)
        raise
    wrong = send(a, plan["to"], plan["langs"], sent, post, time.time())
    write(root / "sent.json", sent)
    if wrong:
        raise Stop("\n - ".join(["Sorun çıktı:", *wrong]))
    print(f"Gönderildi ({'yalnızca size' if plan['to'] == 'test' else 'herkese'}): {', '.join(plan['langs'])}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except Stop as e:
        print(f"::error::{e}".replace("\n", "%0A"))
        sys.exit(1)
