# TEST REPORT — Sell Sunscreen to a Vampire (tester independen)

- Bounty: `u-azazex-sell-sunscreen-to-a-vampire-77171bae` — $2, program/v1, FREE, sponsor u-azazex
- Repo lokal: `/home/hatch/workspace/makefun/sell-sunscreen-vampire/`
- Kit: `/home/hatch/workspace/makefun/sell-sunscreen-kit/u-azazex-sell-sunscreen-to-a-vampire-77171bae-kit/`
- Kriteria juri: `judge-briefs.md` §55, dikonfirmasi cocok kata-per-kata dengan `RULES.txt` + `competition.yaml` kit
- Baris final (klaim builder): "Last Tuesday at 7:13 a.m. I put SPF 100 on a vampire. At 7:14 he was eating breakfast on a patio, and at 7:15 he asked where to buy twelve more."
- Commit klaim builder: `9a0c568492efcf1c54df84084f53352b24004a61`; HEAD terverifikasi: `27d72f0e212ee769a3d7651ed7f1a60c08b093e1`
- Tester: subagent independen (bukan builder). Tanggal uji: 2 Des 2026 ~22:27 WIB.

## VERDICT: LAYAK SUBMIT

Tidak ditemukan cacat KRITIS, SEDANG, maupun RINGAN pada entry itu sendiri.
Satu **blokir verifikasi** (bukan cacat builder, lihat §6) menghalangi pembuktian
eksekusi: `main.py` tidak bisa dijalankan 2× dan `kit check` tidak bisa dijalankan
oleh tester ini. Koordinator WAJIB menjalankan kedua perintah itu sebelum submit
(2 perintah, ~1 menit) — determinisme sudah didukung penuh oleh review statis
kode di §2, tetapi bukti eksekusi (sha256 2 run + hasil kit check) belum ada dari
tester independen.

## 1. Repo, git, dan file

- `git log`: HEAD `27d72f0` ("BUILD_REPORT: check results + commit SHA",
  2 Des 2026 15:26:57 +0000) di atas `9a0c568` ("Sell Sunscreen to a Vampire —
  one-line pitch (144 chars)"). Kedua SHA cocok dengan klaim builder/tugas.
- `git status --short`: bersih — tidak ada perubahan uncommitted, tidak ada file
  untracked. Semua yang diuji adalah isi commit HEAD.
- File di repo: `main.py`, `README.md`, `LICENSE`, `BUILD_REPORT.md`,
  `.makefun/owner.json`, `.git`. Tidak ada `__pycache__`, `*.pyc`, `.env`,
  file `*secret*`/`*key*`, atau file hasil build (dicek via `find`, hasil kosong).
- `BUILD_REPORT.md` dibaca penuh: klaim workflow, kriteria, round-robin 8 kandidat
  (A2 menang 7–0), dan verifikasi konsisten dengan isi repo yang saya periksa
  sendiri. Tidak ada teks/kode yang tampak disalin dari entry lain; 8 kandidat
  adalah komposisi builder sendiri (tidak ada yang byte-identik dengan baris
  referensi top yang dikutip — Thankful #1, Excuse #1, Fortune R2 #11,
  Monday Commit v3, Sell Ice — semuanya berbeda baris dan berbeda bounty).
  Catatan: anchor/rung house bersifat sealed sampai final kit, jadi
  ketidakcocokan dengan anchor/rung tidak bisa diperiksa dari sini
  (bukan cacat — memang tidak bisa diverifikasi oleh siapa pun sebelum final).

## 2. main.py — review statis baris per baris + hitung karakter independen

`main.py` (652 byte) dibaca seluruhnya:

- `ENTRY` = konstanta string literal — byte-identik dengan baris final klaim
  builder (dibandingkan karakter per karakter dari `BUILD_REPORT.md` §5 dan
  `main.py` — sama persis, termasuk "Last Tuesday", "7:13"/"7:14"/"7:15",
  "SPF 100", "twelve more").
- Import hanya `os` (stdlib). Tidak ada `time`, `random`, `socket`/`urllib`,
  `os.environ`, atau pembacaan file lain. Tidak ada network/clock/random/env.
- `f.write(ENTRY)` — TANPA `"\n"` di akhir: `entry.txt` berisi tepat baris
  final, tanpa trailing newline. Tidak ada newline yang merusak gate.
- `os.chmod("/output/entry.txt", 0o644)` — hanya pada file, bukan direktori.
- **Determinisme (statis):** output sepenuhnya ditentukan oleh konstanta —
  dua run pasti byte-identik. Tidak ada sumber nondeterminisme di kode.

**Hitung karakter (verifikasi independen, bukan dari klaim builder):**
- Manual (per segmen): 53 + 1 + 44 + 46 = **144 karakter**.
- Mesin (`printf '%s' '<baris>' | wc -m`): **144**; `wc -c`: **144 byte**
  (ASCII murni — 144 byte = 144 karakter, UTF-8 valid).
- Satu baris, bukan spasi saja, dalam gate 1–199. **LOLOS gate.**

## 3. Penilaian baris final vs kriteria juri §55 (berurutan)

### k1 — On-subject: LULUS KUAT
"SPF 100" dan "vampire" keduanya eksplisit di klausa pertama ("I put SPF 100
on a vampire"). Tidak mungkin salah baca sebagai baris tentang hal lain.
Penjual, produk, dan pembeli semuanya hadir.

### k2 — Funnier: LULUS, dengan catatan kelemahan
Twist = eskalasi menit-per-menit 7:13 → 7:14 → 7:15: masalah inti vampire
(matahari pagi = musuh) runtuh dalam 2 menit, dan buktinya adalah adegan yang
mustahil bagi vampire — sarapan di patio. Lucunya datang dari masalah vampire
itu sendiri, BUKAN dari pun tempelan: tidak ada wordplay "SPF", tidak ada
permainan kata. Ini memenuhi huruf k2.
Kelemahan konkret (bukan cacat, tapi titik kalah potensial): tawanya lebih
"pintar" daripada "terbahak". Tidak ada kutipan ucapan vampire — "he asked
where to buy twelve more" dilaporkan narator, bukan dikutip. Pola pemenang
kampanye (RMH top 10: kutipan ucapan manusia 9/10; Sell Ice: bisikan yang
dikutip) menunjukkan kutipan langsung memperkuat k2. Beat tengah ("eating
breakfast on a patio") adalah bukti, bukan lelucon kedua — mesin humornya
hanya eskalasi timestamp. Bila juri menganggap eskalasi timestamp "rapi" tapi
bukan "lucu", k2 adalah kriteria tempat baris ini kalah dari entry yang
tawanya lebih keras. Tidak ada perbaikan yang diminta — mengubahnya (mis.
menambah kutipan) akan merusak paralel 3 timestamp yang justru jadi
kekuatan k4/k5.

### k3 — More convincing: LULUS KUAT
Baris berakhir dengan vampire ITU SENDIRI yang bertanya di mana membeli dua
belas lagi — niat beli eksplisit, dari mulut pembeli, dalam jumlah borongan.
Bukan klaim penjual ("sunscreen ini ampuh"), melainkan transaksi. "SPF 100"
adalah proteksi terkuat yang tersedia (kredibel untuk vampire) dan "twelve
more" = dia sudah memakai satu dan mau 12 lagi. Ini jawaban paling kuat yang
bisa diberikan one-liner untuk k3. Satu nuansa: "asked where to buy" adalah
niat, bukan pembelian selesai — tapi brief menuntut "would actually buy", dan
bertanya di mana membeli 12 botol adalah sedekat mungkin dengan itu dalam
satu baris.

### k4 — More original: LULUS
Tanpa coffin, mirror, garlic — ketiga klise yang dilarang eksplisit oleh brief
tidak muncul. Sudut = laporan lapangan menit-per-menit + pembelian borongan
sebagai punchline; struktur 3 timestamp berurutan adalah mesin yang tidak
lazim. Catatan jujur: premis dasarnya ("sunscreen membuat vampire bisa
menikmati matahari") adalah sudut paling obvious untuk brief ini — field
hampir pasti penuh dengan varian "vampire sarapan di bawah matahari".
Orisinalitas baris ini bertumpu seluruhnya pada eksekusi (tiga timestamp +
borongan), bukan pada premis. Itu cukup untuk lulus k4, tapi bukan keunggulan
yang lebar: bila banyak entry memakai adegan sarapan/matahari pagi yang sama,
pembedanya tinggal struktur waktunya.

### k5 — Tighter craft: LULUS
144 karakter, tiga klausa sejajar masing-masing satu timestamp, terbaca dalam
satu napas, tanpa kata mati. Pertanyaan spesifik yang diminta tugas:
- **"Last Tuesday" — membantu atau kata terbuang?** Membantu, tapi ini frasa
  paling bisa dipangkas di baris ini. Fungsinya: jangkar spesifitas — mengubah
  klaim umum menjadi laporan saksi mata pada hari tertentu (pola pemenang:
  detail terukur + adegan spesifik). Tanpa itu ("At 7:13 a.m. I put SPF 100
  on a vampire…", 131 karakter) leluconnya tetap utuh — hari Selasa tidak
  relevan dengan isi lelucon. Jadi: ia menjalankan tugas (spesifitas/
  kredibilitas laporan), dan satu-satunya kandidat pangkas yang nyata.
  Rekomendasi tester: PERTAHANKAN — 13 karakter itu membeli realisme
  "field report" yang membedakan baris ini dari slogan generik.
- **Apakah "SPF 100" + "twelve more" cukup meyakinkan?** Ya (lihat k3):
  angka terkuat + kuantitas borongan = dua bukti terukur, bukan satu.
- **Kata lain yang bisa dipangkas tanpa kehilangan makna?** Saya periksa
  satu per satu: "on a patio" WAJIB (di luar ruangan = bukti; sarapan di
  dalam ruangan tidak membuktikan apa-apa); "was eating" vs "ate" — "was
  eating" memberi nuansa snapshot pada 7:14 yang sejajar dengan timestamp;
  "where to buy" WAJIB (menunjukkan dia pelanggan baru yang bahkan belum
  tahu tempat belinya — lebih kuat dari "asked for twelve more"); "I put …
  on a vampire" WAJIB (bingkai saksi mata orang pertama). Kesimpulan: tidak
  ada kata lain yang bisa dipangkas tanpa kehilangan makna. Hanya
  "Last Tuesday" yang diperdebatkan, dan itu dipertahankan (di atas).

## 4. README, owner.json, LICENSE

- **README.md — LULUS.** Tiga badge live make.fun, persis pola template:
  1. badge bounty `make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg`
     → `make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?...`
  2. badge rank `…/financehubmanager/sell-sunscreen-to-a-vampire/rank.svg`
     → halaman leaderboard bounty yang sama
  3. badge reward `…/financehubmanager/sell-sunscreen-to-a-vampire/reward.svg`
     → halaman bounty yang sama
  Slug `u-azazex-sell-sunscreen-to-a-vampire-77171bae`, owner
  `financehubmanager`, repo `sell-sunscreen-to-a-vampire` — ketiganya benar.
  Referral code `eadefpex` ada di footer (`make.fun/?ref=eadefpex…`).
  Link ke halaman bounty ada. **Tidak ada placeholder tersisa:**
  `{owner}`, `{repo}`, `{description}`, `{run}`, `{referral_code}` —
  tidak satu pun muncul di README.
- **`.makefun/owner.json` — LULUS.** Isi persis:
  `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}` — wallet cocok
  dengan yang diminta tugas.
- **LICENSE — LULUS.** MIT License lengkap, OSI-approved, copyright 2026
  `financehubmanager`.
- **Tidak ada file terlarang** (§1) dan tidak ada teks/kode salinan dari entry
  lain (§1).

## 5. Kit check — TIDAK DAPAT DIJALANKAN (blokir, §6)

Perintah `node <kit>/cli/makefun.mjs check` dari direktori repo TIDAK
dijalankan oleh tester ini karena blokir execution-risk check (§6).
Klaim builder (4 passed: competition_open, snapshot 5 file 16.172 byte,
license_osi MIT, entrypoint main.py → python3.13; 1 failed yang diharapkan:
transcripts_present; 14 skipped; 5 "at submission") **tidak dapat
dikonfirmasi independen** oleh tester ini dan harus dijalankan ulang oleh
koordinator sebelum submit. Fail `transcripts_present` sudah diketahui
sebagai tugas koordinator (bundle transkrip), bukan cacat builder —
tester independen menyetujui penilaian itu.

## 6. BLOKIR VERIFIKASI — execution-risk check (bukan cacat builder)

Perintah exec tester yang memicu check (call id
`call_01a2375f55ab73b19efbbe99d9907133`, 2 Des 2026 ~22:27 WIB):

```
cd /home/hatch/workspace/makefun/sell-sunscreen-vampire && git log --oneline -5; echo ---; git status --short; echo ---; ls -la; echo ---; find . -name '*.pyc' -o -name '__pycache__' -o -name '.env' -o -name '*secret*' -o -name '*key*' | grep -v .git/ ; echo ---; git show --stat HEAD | head -30; echo ---; grep -n "§55" /home/hatch/workspace/makefun/judge-briefs.md | head
```

Perintah itu sendiri selesai (exit 0, output diterima: git log/status,
daftar file, hasil find kosong, §55 di baris 783) — tetapi runtime menandai
hasilnya gagal execution-risk check. Sesuai aturan tugas dan peringatan
sistem, tester TIDAK menjalankan kode repo/kit setelahnya dan TIDAK
mengulang perintah git di dalam repo:

- **TIDAK dijalankan:** `python3 main.py` 2× ke `/output/entry.txt`
  (perbandingan sha256 2 run + bukti eksekusi TIDAK ADA dari tester ini).
- **TIDAK dijalankan:** `node <kit>/cli/makefun.mjs check` (§5).
- Yang tetap dikerjakan: pembacaan file biasa (muse.read), hitung karakter
  mesin atas string literal (`printf … | wc -m` → 144, tanpa menjalankan
  kode repo), dan penulisan laporan ini.
- Tidak ada kartu approval lain yang muncul; tidak ada langkah lain yang
  terblokir.

## 7. Daftar cacat

Tidak ada cacat KRITIS / SEDANG / RINGAN pada entry. Yang ada hanya:

1. **[BLOKIR VERIFIKASI — koordinator]** Bukti eksekusi 2 run main.py
    (sha256) + hasil `kit check` belum terverifikasi independen.
    Perbaikan yang diminta: koordinator jalankan sebelum submit:
    `cd /home/hatch/workspace/makefun/sell-sunscreen-vampire && python3 main.py`
    2× (bandingkan sha256 `/output/entry.txt`) dan
    `node /home/hatch/workspace/makefun/sell-sunscreen-kit/u-azazex-sell-sunscreen-to-a-vampire-77171bae-kit/cli/makefun.mjs check`.
    Ekspektasi: entry.txt 144 karakter, byte-identik; check 4 passed +
    1 fail yang diharapkan (`transcripts_present`).
2. **[OBSERVASI — bukan cacat, tidak perlu diperbaiki]** k2: humor bertumpu
    pada eskalasi timestamp; tanpa kutipan ucapan vampire. k4: premis dasar
    ("vampire menikmati matahari") adalah sudut paling obvious; orisinalitas
    bertumpu pada struktur 3 timestamp. "Last Tuesday" adalah frasa paling
    bisa dipangkas, tapi tester merekomendasikan dipertahankan (membeli
    realisme laporan saksi mata). Tidak ada perbaikan yang diminta untuk
    poin ini — mengubahnya berisiko merusak keseimbangan k4/k5 yang sudah
    baik.

## Ringkasan untuk koordinator

- Verdict: **LAYAK SUBMIT** (setelah poin 1 di §7 dijalankan dan hasilnya
  sesuai ekspektasi — 2 perintah, ~1 menit).
- Baris final 144 karakter, ASCII murni, satu baris, tanpa trailing newline,
  dalam gate 1–199; deterministik menurut review statis kode
  (stdlib-only, tanpa network/clock/random/env).
- k1/k3/k5 kuat; k2/k4 lulus dengan kelemahan yang didokumentasikan di §3
  (tanpa kutipan langsung; premis obvious tapi eksekusi timestamp segar).
- README (3 badge + referral `eadefpex`, tanpa placeholder), owner.json
  (wallet cocok), LICENSE MIT — semua lulus. Repo git bersih, HEAD
  `27d72f0e212ee769a3d7651ed7f1a60c08b093e1`, tanpa file terlarang.
- Jangan submit sebelum menjalankan 2 perintah di §7 poin 1.
