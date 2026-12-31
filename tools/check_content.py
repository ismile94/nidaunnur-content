#!/usr/bin/env python3
"""content/ klasörünü Nida uygulamasının kabul ettiği kurallarla denetler.

Kullanım: python tools/check_content.py
Hata varsa hepsini yazar ve 1 ile çıkar. Ek paket gerekmez.
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content"
LANGS = {"ar", "ckb", "de", "en", "es", "fr", "ha", "hi", "id", "ku", "nl", "pt", "ru", "tr"}
OCCASIONS = {"regaip", "mirac", "berat", "ramadan", "kadir", "eidFitr", "arafahEve", "arafah",
             "eidAdha", "hijriNewYear", "ashura", "mevlid"}
FLAGS = {"remoteCards", "occasionGreeting", "occasionNotifications", "ayahOfDay", "dua", "hadith", "esma",
         "prayerTracking", "khatmPlan", "announcements"}
CARD_KEYS = {"id", "test", "from", "until", "occasion", "countries", "platforms", "minBuild", "position",
             "dismissible", "image", "link", "countdownTo", "text"}
errors: list[str] = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def is_str(v):
    return isinstance(v, str) and bool(v.strip())


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def date(where, v):
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
            raise ValueError
        return dt.date.fromisoformat(v)
    except (TypeError, ValueError):
        err(where, f"tarih YYYY-AA-GG olmalı, gelen: {v!r}")


def no_duplicate_keys(pairs):
    keys = [k for k, _ in pairs]
    twice = {k for k in keys if keys.count(k) > 1}
    if twice:
        raise ValueError(f"aynı alan iki kez yazılmış: {', '.join(sorted(twice))}")
    return dict(pairs)


def load(path):
    where = path.relative_to(ROOT).as_posix()
    try:
        doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    except json.JSONDecodeError as e:
        return err(where, f"JSON bozuk, satır {e.lineno}: {e.msg}")
    except (ValueError, UnicodeDecodeError) as e:
        return err(where, str(e))
    if not isinstance(doc, dict):
        return err(where, "dosya { ile başlamalı")
    return doc


def items(where, node):
    if isinstance(node, list):
        for i, e in enumerate(node):
            if not isinstance(e, dict) or not is_str(e.get("id")) or not is_str(e.get("text")):
                err(f"{where}[{i}]", "id ve text dolu olmalı")
            elif not isinstance(e.get("source", ""), (str, type(None))):
                err(f"{where}[{i}]", "source metin olmalı")
    elif isinstance(node, dict):
        for k, v in node.items():
            items(f"{where}.{k}", v)
    else:
        err(where, "liste ya da grup olmalı")


def duas(where, doc):
    for lang, d in doc.items():
        items(f"{where} {lang}", d)
    if not (doc.get("tr") or {}).get("general"):
        err(where, "tr.general boş olamaz")


def esma(where, doc):
    if "tr" not in doc:
        err(where, "tr yok")
    for lang, d in doc.items():
        names = d.get("general") if isinstance(d, dict) else None
        if not isinstance(names, list) or len(names) != 99:
            err(f"{where} {lang}", "99 isim olmalı")
            continue
        for i, e in enumerate(names):
            for k in ("id", "arabic", "latin", "meaning"):
                if not is_str(e.get(k)):
                    err(f"{where} {lang}[{i}]", f"{k} boş")
            if not isinstance(e.get("usage", ""), (str, type(None))):
                err(f"{where} {lang}[{i}]", "usage metin olmalı")


def ayah(where, doc):
    meal = (doc.get("meta") or {}).get("ayet_field")
    if not is_str(meal) or not meal.startswith("metin_"):
        return err(where, "meta.ayet_field metin_<dil> olmalı")
    for m in range(1, 13):
        month = (doc.get("takvim") or {}).get(str(m))
        if not isinstance(month, dict) or not month:
            err(where, f"{m}. ay eksik")
            continue
        for g, day in month.items():
            w = f"{where} {m}/{g}"
            a = day.get("ayet") if isinstance(day, dict) else None
            if not isinstance(a, dict):
                err(w, "ayet yok")
                continue
            if not is_int(day.get("ay")) or not is_int(day.get("gun")) or not isinstance(day.get("ay_ismi"), str):
                err(w, "ay, gun ya da ay_ismi hatalı")
            if not is_int(a.get("sure_no")) or not is_int(a.get("ayet_no")):
                err(w, "sure_no ve ayet_no sayı olmalı")
            for k in ("sure_ismi", "metin_ar", "secim_gerekce"):
                if not isinstance(a.get(k), str):
                    err(w, f"ayet.{k} metin olmalı")
            if meal != "metin_ar" and not is_str(a.get(meal)):
                err(w, f"ayet.{meal} boş")
            for k in ("onem_seviyesi", "ibadet_hatirlatma", "haram_ay_notu"):
                if not isinstance(day.get(k), (str, type(None))):
                    err(w, f"{k} metin olmalı")
            if not isinstance(day.get("eyyam_i_biyz"), (bool, type(None))):
                err(w, "eyyam_i_biyz true ya da false olmalı")
            for name, keys in (("ozel_gun", ("isim", "isim_ar", "kategori", "mesaj")), ("tema", ("id", "isim"))):
                o = day.get(name)
                if o is not None and (not isinstance(o, dict) or any(not isinstance(o.get(k), str) for k in keys)):
                    err(w, f"{name} alanları metin olmalı")


def occasions(where, doc):
    langs = set(doc) - {"version"}
    if langs != LANGS:
        err(where, f"14 dil tam olmalı; eksik {sorted(LANGS - langs)}, fazla {sorted(langs - LANGS)}")
    for lang in langs & LANGS:
        if set(doc[lang]) != OCCASIONS:
            err(f"{where} {lang}", f"günler farklı: {sorted(set(doc[lang]) ^ OCCASIONS)}")
        for k, t in doc[lang].items():
            if not isinstance(t, dict) or not is_str(t.get("title")) or not is_str(t.get("body")):
                err(f"{where} {lang}.{k}", "title ve body dolu olmalı")


def calendar(where, doc):
    months = doc.get("monthStarts")
    if not isinstance(months, dict):
        return err(where, "monthStarts yok")
    for k, regions in months.items():
        if not re.fullmatch(r"1[34]\d\d-(0[1-9]|1[0-2])", k):
            err(f"{where} {k}", "Hicri ay 1449-09 biçiminde olmalı")
        if not isinstance(regions, dict) or not regions:
            err(f"{where} {k}", "en az bir ülke ya da default olmalı")
            continue
        for r, v in regions.items():
            if r != "default" and not re.fullmatch(r"[A-Z]{2}", r):
                err(f"{where} {k}", f"ülke kodu iki büyük harf olmalı: {r}")
            d = date(f"{where} {k}.{r}", v)
            m = re.match(r"(\d{4})-(\d{2})", k)
            if d and m:
                # Ortalama ay uzunluğuyla kaba denetim (±3 gün); kesin sınır uygulamada.
                n = (int(m[1]) - 1) * 12 + int(m[2]) - 1
                guess = dt.date(622, 7, 19) + dt.timedelta(days=round(n * 29.530589))
                if abs((d - guess).days) > 3:
                    err(f"{where} {k}.{r}", f"{v} bu ay için çok uzak (beklenen {guess} civarı)")


def flags(where, doc):
    h = doc.get("checkHours")
    if h is not None and (not is_int(h) or not 1 <= h <= 24):
        err(where, "checkHours 1-24 arası sayı olmalı")
    f = doc.get("flags")
    if not isinstance(f, dict):
        return err(where, "flags yok")
    for k, v in f.items():
        if k not in FLAGS:
            err(f"{where} {k}", f"bilinmeyen anahtar; geçerli olanlar: {', '.join(sorted(FLAGS))}")
        if not isinstance(v, bool) and not (
                isinstance(v, dict) and v and all(p in ("android", "ios") and is_int(n) for p, n in v.items())):
            err(f"{where} {k}", 'true, false ya da {"android": 99, "ios": 72} olmalı')


def cards(where, doc):
    cs = doc.get("cards")
    if not isinstance(cs, list):
        return err(where, "cards listesi yok")
    seen = set()
    for i, c in enumerate(cs):
        if not isinstance(c, dict):
            err(f"{where}[{i}]", "kart { } olmalı")
            continue
        w = f"{where} {c.get('id', i)}"
        for k in set(c) - CARD_KEYS:
            err(w, f"bilinmeyen alan: {k}")
        if not is_str(c.get("id")) or c["id"] in seen:
            err(w, "id dolu ve benzersiz olmalı")
        seen.add(c.get("id") if isinstance(c.get("id"), str) else None)
        has_dates = "from" in c or "until" in c
        if has_dates:
            a, b = date(f"{w}.from", c.get("from")), date(f"{w}.until", c.get("until"))
            if a and b and a > b:
                err(w, "from, until'den sonra")
        elif "occasion" not in c:
            err(w, "from ve until ya da occasion gerekli")
        if "occasion" in c and c["occasion"] not in OCCASIONS:
            err(w, f"occasion şunlardan biri olmalı: {', '.join(sorted(OCCASIONS))}")
        if "countdownTo" in c:
            date(f"{w}.countdownTo", c["countdownTo"])
        for k, rx in (("countries", r"[A-Z]{2}"), ("platforms", r"android|ios")):
            v = c.get(k)
            if k in c and (not isinstance(v, list) or not v or
                           any(not isinstance(x, str) or not re.fullmatch(rx, x) for x in v)):
                err(w, f"{k} hatalı")
        if "minBuild" in c and not is_int(c["minBuild"]):
            err(w, "minBuild sayı olmalı")
        for k in ("test", "dismissible"):
            if k in c and not isinstance(c[k], bool):
                err(w, f"{k} true ya da false olmalı")
        if c.get("position", "top") not in ("top", "bottom"):
            err(w, "position top ya da bottom olmalı")
        if "link" in c and not (isinstance(c["link"], str) and c["link"].startswith("https://")):
            err(w, "link https:// ile başlamalı")
        if "image" in c:
            img = c["image"]
            if not isinstance(img, str) or not re.fullmatch(r"images/[A-Za-z0-9_\-/]+\.(png|jpg|jpeg|webp)", img):
                err(w, "image images/ad.webp biçiminde olmalı")
            elif not (ROOT / img).is_file():
                err(w, f"görsel yok: content/{img}")
            elif (ROOT / img).stat().st_size > 600_000:
                err(w, f"görsel 600 KB'tan büyük: {img}")
        text = c.get("text")
        if not isinstance(text, dict) or not text:
            err(w, "text boş")
            continue
        for lang, t in text.items():
            if lang not in LANGS:
                err(w, f"bilinmeyen dil: {lang}")
            if not isinstance(t, dict) or not is_str(t.get("title")) or not is_str(t.get("body")):
                err(f"{w}.{lang}", "title ve body dolu olmalı")
            elif "button" in t and not is_str(t["button"]):
                err(f"{w}.{lang}", "button boş olamaz")
            elif "button" in t and "link" not in c:
                err(f"{w}.{lang}", "button var ama link yok")


def prayer_year(path):
    where = path.relative_to(ROOT).as_posix()
    doc = load(path)
    if doc is None:
        return
    if not re.fullmatch(r"\d{4}", path.parent.name) or doc.get("year") != int(path.parent.name):
        return err(where, "year klasör adıyla aynı olmalı")
    y = doc["year"]
    n = (dt.date(y + 1, 1, 1) - dt.date(y, 1, 1)).days * 24
    ds = doc.get("districts")
    if not isinstance(ds, dict) or not ds:
        return err(where, "districts boş")
    for k, row in ds.items():
        if not isinstance(row, str) or not re.fullmatch(rf"((?:[01]\d|2[0-3])[0-5]\d){{{n // 4}}}", row):
            err(f"{where} {k}", f"{n} rakam ve geçerli saatler olmalı")


def main():
    checks = {"duas.json": duas, "hadiths.json": duas, "esmaulhusna.json": esma, "occasions.json": occasions,
              "calendar.json": calendar, "flags.json": flags, "cards.json": cards}
    checks |= {f"gunun_ayeti/gunun_ayeti_{l}.json": ayah for l in LANGS}
    for name, check in checks.items():
        path = ROOT / name
        if not path.is_file():
            err(name, "dosya silinmiş; boşaltın ama silmeyin")
            continue
        doc = load(path)
        if doc is not None:
            try:
                check(name, doc)
            except (AttributeError, TypeError, KeyError) as e:
                err(name, f"beklenmeyen yapı: {e}")
    for p in sorted((ROOT / "prayer_times").glob("*/*.json")):
        prayer_year(p)
    known = set(checks)
    for p in ROOT.rglob("*.json"):
        n = p.relative_to(ROOT).as_posix()
        if n not in known and not n.startswith("prayer_times/"):
            err(n, "uygulama bu dosyayı okumuyor; adı doğru mu?")
    if errors:
        print(f"{len(errors)} hata:")
        for e in errors[:50]:
            print(" -", e)
        sys.exit(1)
    print("Hepsi doğru.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
