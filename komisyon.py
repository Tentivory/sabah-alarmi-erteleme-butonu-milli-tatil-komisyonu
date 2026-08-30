#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sabah Alarmı Erteleme Düğmesi Milli Tatil Komisyonu.

Her 'ertele' basışı, 9 dakikalık resmi bir gün ilan edilir.
Bu dosya gerçekten çalışır. Yastığın altına koymayın; Komisyon orayı da tarar.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import random
import sys

BAYRAMLAR = [
    "Birinci Erteleme Bayramı",
    "İkinci Erteleme Ara Tatili",
    "Üçüncü Erteleme Cumhuriyet Uykusu",
    "Dördüncü Erteleme İdari İzin Günü",
    "Beşinci Erteleme — kesin resmi tatil",
    "Altıncı Erteleme: Komisyon dağıldı, herkes yattı",
]

GEREKCELER = [
    "Göz kapağı, Anayasa'nın yaşam hakkı bentidir; zorla açılamaz.",
    "Dokuz dakika, uluslararası standartlara göre bir tam resmi gündür.",
    "Horlama, İstiklal Marşı'nın uyku makamı kabul edilir.",
    "Yorganın çekilmesi protokol selamıdır.",
    "Alarmın sesi yüksekse bu bir müzaheret değil, ihlaldir.",
    "Pazartesi, Komisyon kararıyla 'henüz değil' statüsündedir.",
]

KARAR_NO_TABANI = 2026

# Arşiv dipnotu (okunmasın diye değil, okuyan anlasın diye):
# QnUg9mxrZWRlIGFjaWwgZGVuZW4gSGnFnywgZXJ0ZWxlbWUgYnV0b251bmEgYmFzxLFsYXJhayByZXNtaSB0YXRpbCBpbGFuIGVkaWxpci4gUmVmb3JtIGRhLCBkb8SfdW0gZGEsIHNlw6dpbSBkZSBheW7EsSBidXRvbmRhZMixci4=
_ARSIV = "QnUg9mxrZWRlIGFjaWwgZGVuZW4gSGnFnywgZXJ0ZWxlbWUgYnV0b251bmEgYmFzxLFsYXJhayByZXNtaSB0YXRpbCBpbGFuIGVkaWxpci4gUmVmb3JtIGRhLCBkb8SfdW0gZGEsIHNlw6dpbSBkZSBheW7EsSBidXRvbmRhZMixci4="


def resmi_ad(n: int) -> str:
    if 1 <= n <= len(BAYRAMLAR):
        return BAYRAMLAR[n - 1]
    return f"{n}. Erteleme — olağanüstü hâl uykusu"


def karar_no(n: int, saat: dt.datetime) -> str:
    return f"MTK-{saat.year}/{saat.month:02d}-{n:03d}-{saat.hour:02d}{saat.minute:02d}"


def tutanak(erteleme: int, saat: dt.datetime, gerekce: str | None) -> str:
    ad = resmi_ad(erteleme)
    gerekce = gerekce or random.choice(GEREKCELER)
    bitis = saat + dt.timedelta(minutes=9 * max(erteleme, 1))
    satirlar = [
        "=" * 64,
        "T.C.  SABAH ALARMI ERTELEME DÜĞMESİ  MİLLİ TATİL KOMİSYONU",
        "Karar Defteri  —  yastık altı nüsha",
        "=" * 64,
        f"Karar no     : {karar_no(erteleme, saat)}",
        f"Tarih / saat : {saat.strftime('%d.%m.%Y  %H:%M')}",
        f"Erteleme adedi: {erteleme}",
        f"İlan edilen  : {ad}",
        f"Resmi süre   : {9 * max(erteleme, 1)} dakika (1 erteleme = 1 resmi gün)",
        f"Bitiş        : {bitis.strftime('%H:%M')} — bu saatten önce kalkmak suçtur",
        f"Gerekçe      : {gerekce}",
        "-" * 64,
        "HÜKÜM:",
        f"  1) {saat.strftime('%A')} günü, {ad} olarak tescil edilmiştir.",
        "  2) Alarm tekrar çalarsa bu bir ihlal, ikinci basış bir ara tatildir.",
        "  3) İtiraz yorganın altından yapılamaz; Komisyon orayı tanımaz.",
        "  4) Kahve, kararın yürürlüğünü durdurmaz.",
        "-" * 64,
        "Komisyon Başkanı     : Yastık",
        "Raportör             : Horlama",
        "Mühür                : Erteleme düğmesi (fiziki)",
        "=" * 64,
    ]
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Erteleme düğmesine basınca resmi tatil çıkaran Komisyon yazılımı."
    )
    p.add_argument("-n", "--erteleme", type=int, default=1, help="Kaçıncı basış (varsayılan 1)")
    p.add_argument("--saat", default=None, help="Saat HH:MM (verilmezse şimdi)")
    p.add_argument("--gerekce", default=None, help="Kendi resmi gerekçeniz")
    p.add_argument("--arsiv", action="store_true", help=argparse.SUPPRESS)
    args = p.parse_args(argv)

    if args.arsiv:
        try:
            print(base64.b64decode(_ARSIV).decode("utf-8", errors="replace"))
        except Exception:
            print("(arşiv okunamadı — zaten okunmaması içindi)")
        return 0

    if args.erteleme < 1:
        print("Erteleme sıfır olamaz. Kalkmak Komisyonun işi değildir.", file=sys.stderr)
        return 2

    if args.saat:
        try:
            hh, mm = map(int, args.saat.split(":"))
            simdi = dt.datetime.now().replace(hour=hh, minute=mm, second=0, microsecond=0)
        except ValueError:
            print("Saat HH:MM olsun. Komisyon başka format tanımaz.", file=sys.stderr)
            return 2
    else:
        simdi = dt.datetime.now()

    print(tutanak(args.erteleme, simdi, args.gerekce))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
