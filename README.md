# 🤖 make.fun ai-joke-03 entry

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB" alt="Python 3.13">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs welcome">
  <img src="https://img.shields.io/github/last-commit/rsvmusabb/makefun-ai-joke-03" alt="Last commit">
  <img src="https://img.shields.io/github/repo-size/rsvmusabb/makefun-ai-joke-03" alt="Repo size">
  <img src="https://img.shields.io/github/license/rsvmusabb/makefun-ai-joke-03" alt="License">
</p>

<p align="center"><i>Satu lelucon · Deterministik · Pustaka standar · Tanpa jaringan</i></p>

<p align="center"><img src="https://skillicons.dev/icons?i=python,github,md" alt="Tech"></p>

Program Python 3.13 kecil untuk entri make.fun ai-joke-03. Tugasnya cuma satu: menulis tepat satu lelucon tentang agen coding AI ke `entry.txt`.

## Leluconnya

> My agent fixed the bug in one line, then charged me for the prologue, the plot twist, and the subscription.

Lelucon itu tinggal di konstanta `JOKE` pada `main.py`, jadi kalau mau lihat atau ganti leluconnya, tempatnya cuma satu.

## Jalankan di lokal

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Lalu baca leluconnya di `out/entry.txt`.

## Kenapa hasilnya selalu sama

Program ini cuma pakai pustaka standar Python. Tanpa jaringan, tanpa angka acak, tanpa panggilan model. Jalankan dua kali, isi `entry.txt` identik byte demi byte.

Kalau variabel `MAKEFUN_OUTPUT_DIR` tidak diisi, program menulis ke `/output`, direktori sandbox bawaan.

## Berkas

* `main.py`: program entrinya; lelucon tinggal di konstanta `JOKE`.
* `LICENSE`: MIT.
* `.makefun/owner.json`: berkas klaim wallet untuk akun wallet saja.
