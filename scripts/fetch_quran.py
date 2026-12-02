#!/usr/bin/env python3
"""Fetch verbatim Uthmani Quran text and ayah metadata for the offline app."""
import json, urllib.request
URL = 'https://api.alquran.cloud/v1/quran/quran-uthmani'
req = urllib.request.Request(URL, headers={'User-Agent':'AyahQuest-build/1.0'})
with urllib.request.urlopen(req, timeout=90) as r:
    payload = json.load(r)
if payload.get('code') != 200 or 'data' not in payload:
    raise SystemExit('Quran data endpoint returned an unexpected response')
source = payload['data']
surahs = []
ayahs = []
for s in source['surahs']:
    surahs.append({'number': s['number'], 'name': s['name'], 'englishName': s.get('englishName',''), 'ayahCount': s['numberOfAyahs']})
    for a in s['ayahs']:
        ayahs.append({'surah': s['number'], 'ayah': a['numberInSurah'], 'juz': a['juz'], 'text': a['text'], 'surahName': s['name']})
if len(ayahs) != 6236:
    raise SystemExit(f'Expected 6236 ayahs, got {len(ayahs)}')
with open('app/src/main/assets/quran-data.json','w',encoding='utf-8') as f:
    json.dump({'surahs':surahs,'ayahs':ayahs},f,ensure_ascii=False,separators=(',',':'))
print(f'Wrote {len(ayahs)} ayahs across {len(surahs)} surahs')