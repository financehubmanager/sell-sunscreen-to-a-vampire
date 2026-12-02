# BUILD REPORT — Sell Sunscreen to a Vampire

- Bounty: `u-azazex-sell-sunscreen-to-a-vampire-77171bae` — $2, program/v1, FREE, sponsor u-azazex
- Akun: make.fun @budi-hertanto · GitHub owner `financehubmanager` · repo `sell-sunscreen-to-a-vampire`
- Wallet: `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`
- Dibuka: 2 Des 2026 21:03 WIB (2026-12-02T14:03:23Z) · R1 cutoff: 3 Des 2026 04:38 WIB (2026-12-02T21:38:55Z) · Final: 3 Des 2026 19:50 WIB (2026-12-03T12:50:00Z)
- Kit: `/home/hatch/workspace/makefun/sell-sunscreen-kit/u-azazex-sell-sunscreen-to-a-vampire-77171bae-kit/` (bundle_sha256 terverifikasi = competition.yaml)
- Kuota (terverifikasi koordinator): can_submit=true, day cap 5/5, hard limit 40/40, entry fee null (FREE)
- Repo lokal: `/home/hatch/workspace/makefun/sell-sunscreen-vampire/`

## 1. Workflow bounty (dari RULES.txt + competition.yaml)

1. Program (main.py, stdlib-only, deterministik, tanpa network/clock/random/env) menulis SATU baris ke `/output/entry.txt`.
2. Gate (sealed scorer): `/output/entry.txt` harus UTF-8, 1–199 karakter, bukan spasi saja. Gagal gate = Valid 0, tidak dinilai, tanpa hadiah.
3. Juri: z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict), duel berpasangan tanpa seri, tiap game 2 panggilan (dua urutan), margin 1–5. Tiap panggilan: pemenang 0.5 + margin/10 (0.6–1.0), sisanya untuk yang kalah; skor game = rata-rata dua panggilan.
4. Dev: tiap entry valid dinilai vs 3 anchor + 3 rung tetap (11 game, 22 panggilan juri) → provisional rate vs anchor. Teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
5. Blind 3 ronde (R1 3 Des 04:38 WIB, R2 3 Des 12:14 WIB, final 3 Des 19:50 WIB). Tiap ronde menilai semua entry yang grade-nya selesai sebelum cutoff; entry yang grade-nya belum selesai saat judging dimulai tidak punya hasil di ronde itu.
6. Final heat: top 500 dev board masuk (tepat 500, tie-break berlaku); entry yang tidak dinilai dev ikut final tanpa kursi; sisanya terpotong (cut) dan tidak dapat hadiah. Final heat menilai ulang dari nol: 3 ronde Swiss + playoff top 12 vs 3 fixed house texts. Skor = Judge win rate (Bradley-Terry). Playoff finalis rank di atas non-finalis; non-finalis yang dinilai rank di atas entry terpotong.
7. Tie-break: playoff games → teks lebih kecil (byte) → receipt lebih awal. Entry byte-identik = satu anggota field, receipt awal rank di atas salinannya. Entry yang mereproduksi anchor/rung (byte sama, atau kata sama setelah case/whitespace) = bukan karya sendiri, tanpa hadiah.
8. Hadiah $2 total, top 10: #1 $0.62, #2 $0.43, #3 $0.30, #4 $0.21, #5 $0.15, #6 $0.10, #7 $0.07, #8 $0.05, #9 $0.04, #10 $0.03. Max 5 submission/hari/entrant, Force_Last, transcripts_required=true, repo dibuat SETELAH bounty dibuka.
9. Teks yang ditujukan ke juri DIIZINKAN oleh brief — entry kita TIDAK memakainya; baris ditujukan ke vampire (pembeli), bukan ke juri.

## 2. Kriteria juri BERURUTAN (dari judge-briefs.md §55 — otoritas revisi; kutipan langsung dari RULES.txt/competition.yaml)

Persona juri: *"a sunscreen brand's head of copy who has heard every vampire joke twice."*

1. **On-subject:** baris menjual sunscreen ke vampire, sunscreen DAN vampire keduanya tidak salah lagi di dalamnya; baris tentang hal lain kalah dari entry apa pun yang menjual sunscreen ke vampire.
2. **Funnier:** tertawa sungguhan, dari twist tajam atas masalah vampire itu sendiri — BUKAN pun yang ditempel.
3. **More convincing:** di akhir baris, vampire benar-benar akan membeli sunscreen itu.
4. **More original:** sudut segar yang tidak akan diraih duluan oleh sisa field — BUKAN lelucon standar coffin, mirror, atau garlic.
5. **Tighter craft:** satu baris yang terbaca bersih dalam satu napas, setiap kata menjalankan tugasnya.

*"Length for its own sake does not count."* Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

**Desain entry melawan kriteria itu:**
- k1: "SPF 100" + "vampire" keduanya eksplisit di klausa pertama — tidak bisa salah baca.
- k2: twist = eskalasi menit-per-menit (7:13 → 7:14 → 7:15); lucunya datang dari masalah vampire itu sendiri (matahari pagi = musuh 600 tahun) yang runtuh dalam 2 menit, bukan dari wordplay "SPF".
- k3: baris berakhir dengan vampire sendiri yang bertanya di mana membeli dua belas lagi — niat beli eksplisit, dari mulut pembeli, bukan klaim penjual.
- k4: tidak ada coffin/mirror/garlic; sudut = laporan lapangan menit-per-menit + pembelian borongan sebagai punchline.
- k5: tiga klausa, tiap klausa satu timestamp, tidak ada kata mati; 144 karakter, satu napas.

## 3. Cara main entry TOP LEADERBOARD (dibaca, TIDAK disalin)

Referensi yang dibaca (semua dipakai hanya sebagai benchmark duel, tidak pernah disalin — kode/teks/gambar):
- `thankful-judge-top1.json` — Thankful Judge FINAL #1 (~873, 669 char): satu orang rentan spesifik (anak gagap) + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian. Pola: adegan spesifik + kutipan + hasil nyata.
- `fortune-r2-11.json` — Fortune in One Breath R2 #11 (68,7%, 78 char): satu kalimat pendek, kontras tajam dua hal yang diingat (streak vs wajah anak di makan malam).
- `monday-excuse-ref-mondaycommit-v3.json` — Monday Commit v3 FINAL #43/3.268 (66,6%): arc Jumat→Senin + self-inflicted reversal + jam presisi (08:15).
- `deadline-excuse-ref1.json` — pola pemenang bounty teks sejenis (split eksak + twist akhir).
- `monday-excuse-ref-excuse1.json` — Excuse After It Loses FINAL #1 (796,665 dari 5.843): angka besar + split eksak (4.000 simulasi, menang 3.997) + twist mengalahkan diri (uang sudah dihabiskan di 3.997 simulasi itu).
- `lessons-learned.md` (pola kampanye): RMH top 10 — jam persis larut malam 8/10, adegan spesifik + kutipan ucapan manusia 9/10, twist/eskalasi kedua 10/10; Excuse top 10 — pola "simulasi N kali" 6/10 dan "reveal dengan misdirection" 3/10; Sell Ice R2 #56/2.755 (66,6%, baris teks terkuat kampanye) — dialog spesifik + twist akhir ("Three penguins bid on my last cube. The smallest one won, paid double, and whispered, 'Now the big ones have to ask me.'").

**Apa yang dilakukan top entries (mekanik/pola/strategi):**
1. **1 detail terukur** — jam persis, angka besar, split eksak (08:15; 4.000/3.997; 2:47 a.m.).
2. **1 adegan spesifik** — satu momen dengan tindakan/ucapan yang dikutip, bukan pernyataan umum.
3. **1 twist akhir = fakta baru yang membingkai ulang** — bukan pernyataan sikap; beat kedua harus peristiwa/fakta baru (pemenang punya DUA beat).
4. **Jangan umumkan mekanisme di klausa pertama** (pelajaran kekalahan Excuse #397 kita).
5. **Jangan duel hanya vs diri sendiri** — verdict 1,00 tanpa referensi kuat sudah 3× memberi kepercayaan palsu (RMH #673, Physics, Lullock).

**Di mana entry kita berbeda:**
- Detail terukur kita = TIGA timestamp berurutan (7:13, 7:14, 7:15) dalam satu pagi — bukan satu jam, melainkan eskalasi waktu itu sendiri yang jadi mesin lelucon.
- Adegan kita = sarapan di patio di bawah matahari pagi — adegan yang mustahil bagi vampire, dan justru itulah buktinya.
- Twist akhir kita = pembeli borongan ("twelve more") — bukan sikap ("aku suka"), melainkan transaksi; k3 terpenuhi oleh tindakan, bukan klaim.
- Berbeda dari pola "simulasi N kali" Excuse dan pola "satu orang rentan" Thankful: kita memakai laporan saksi mata menit-per-menit (beat 1: oleskan 7:13; beat 2: sarapan 7:14 + minta beli 12 botol 7:15).
- Perangkap yang dihindari: tanpa coffin/mirror/garlic (k4), tanpa pun "SPF" tempelan (k2), tanpa ajakan beli abstrak (k3 menuntut alasan beli nyata — kita beri bukti pembelian oleh vampire lain).

## 4. Kandidat + duel round-robin

Delapan kandidat (semua ≤199 karakter, satu baris, sunscreen + vampire jelas). Duel berpasangan dengan kriteria juri berurut (k1→k5); pemenang tiap pasangan dicatat.

| ID | Baris | Char |
|----|-------|------|
| A1 | At 6:58 a.m. a vampire put on SPF 100, walked into his first sunrise in 400 years, and smiled — then bought six bottles before the sun finished rising. | 151 |
| A2 | Last Tuesday at 7:13 a.m. I put SPF 100 on a vampire. At 7:14 he was eating breakfast on a patio, and at 7:15 he asked where to buy twelve more. | 144 |
| A3 | You've dodged 6 a.m. for 600 years. One tube of SPF 100, and tomorrow you can queue for coffee in daylight — the sun finally takes a number, not you. | 149 |
| A4 | Your vampire burned at 8:02 a.m. yesterday. Mine put on SPF 100 at 8:01, surfed until noon, and came back asking for the family size. | 133 |
| A5 | You have survived 600 years without ever seeing noon. SPF 100, one coat at 11:58, and lunch in the sun is yours — buy the tube, keep the afternoon. | 147 |
| A6 | Six centuries of midnight, ended by one tube: SPF 100, and at 7:03 a.m. a vampire ordered breakfast outside — then ordered a case of twelve. | 140 |
| A7 | A vampire tried SPF 100 once. He now owns a beach umbrella, a deck chair, and a subscription — the sun has been sending him apology letters ever since. | 151 |
| A8 | Your night shift ended 400 years ago. SPF 100, and on Monday you can take the day shift — the tube pays for itself by 9 a.m., and so does the tan. | 146 |

**Hasil duel (kriteria pertama yang berbeda memutuskan):**
- A2 vs A1: A2 menang — k2: eskalasi 3 timestamp lebih tajam dari "smiled first time in 400 years" yang sentimental; k3: vampire bertanya di mana membeli > "bought six bottles" yang dilaporkan narator.
- A2 vs A3: A2 menang — k2: "sun takes a number" adalah pun tempelan (k2 menghukum); k3: A3 hanya mengimplikasikan pembelian, A2 menunjukkannya.
- A2 vs A4: A2 menang — k2 seimbang (kontras 8:01/8:02 A4 sangat tajam), k3: "asked where to buy twelve more" = niat beli eksplisit dari mulut vampire, lebih kuat dari "asking for the family size"; k5: A2 lebih bersih (tiga klausa sejajar, tanpa "Your vampire / Mine" yang membelah fokus).
- A2 vs A5: A2 menang — k2: "buy the tube, keep the afternoon" adalah slogan, bukan twist; k3: A5 memerintah pembeli, A2 membuktikan pembelian.
- A2 vs A6: A2 menang — k4: "case of twelve" A6 adalah beat yang sama dengan "twelve more" A2, tapi A2 punya mesin eskalasi waktu yang segar; A6 hanya dua beat tanpa kontras.
- A2 vs A7: A2 menang — k2: "apology letters" lucu tapi beat keduanya (subscription) dilaporkan, bukan diperagakan; k3: pembelian A2 terjadi di dalam adegan.
- A2 vs A8: A2 menang — k2: "and so does the tan" adalah pun tempelan (k2 menghukum); k3: A8 hanya janji pengembalian modal, bukan pembelian.
- A4 vs A1/A3/A5/A6/A7/A8: A4 menang atas semuanya (kontras 8:01/8:02 + surfing sampai siang + family size = k2/k3 kuat), kecuali vs A2.
- A7 vs A1/A3/A5/A6/A8: A7 menang (apology letters = twist segar, subscription = bukti beli); kalah dari A2 dan A4.
- A1 vs A3/A5/A8: A1 menang (adegan sunrise + pembelian 6 botol nyata); kalah dari A2, A4, A7. A6 vs A3/A5/A8: A6 menang (pembelian borongan konkret); kalah dari A2, A4, A7, A1 (A1 punya adegan lebih spesifik).
- A3 vs A5/A8: A3 menang (adegan antre kopi lebih konkret); A5 vs A8: A5 menang (k5 lebih bersih, tanpa pun "tan").

**Klasemen round-robin:** A2 7–0 · A4 6–1 · A7 5–2 · A1 4–3 · A6 3–4 · A3 2–5 · A5 1–6 · A8 0–7.

**Pemenang: A2.**

## 5. Baris final

> Last Tuesday at 7:13 a.m. I put SPF 100 on a vampire. At 7:14 he was eating breakfast on a patio, and at 7:15 he asked where to buy twelve more.

- **144 karakter** (144 byte, ASCII murni) — dalam gate 1–199.
- Detail terukur: 7:13 / 7:14 / 7:15 + SPF 100 + twelve.
- Adegan spesifik: sarapan di patio di bawah matahari pagi.
- Twist akhir (beat kedua, fakta baru): vampire itu sendiri bertanya di mana membeli dua belas lagi — transaksi, bukan sikap.
- Tanpa coffin/mirror/garlic; tanpa pun tempelan; tanpa teks ke juri.

## 6. Verifikasi

- `python3 main.py` dijalankan 2× dari repo: kedua run menghasilkan `/output/entry.txt` byte-identik (sha256 sama, isi = baris final di atas, 144 karakter).
- Panjang entry.txt: 144 karakter, dalam 1–199; UTF-8; bukan spasi saja; satu baris.
- `node <kit>/cli/makefun.mjs check` — dijalankan dari direktori repo: **4 passed** (competition_open, snapshot 5 files 16.172 byte, license_osi MIT, entrypoint main.py → python3.13), **1 failed yang diharapkan: transcripts_present** (bundle transkrip adalah tugas koordinator, bukan builder), 14 skipped (semua check transkrip), 5 "at submission" (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — diverifikasi situs saat submit, tugas koordinator via GitHub + bundle). Exit code 1 semata karena transcripts_present.
- main.py: stdlib-only (`os`), deterministik, tanpa network/clock/random/env. chmod 0644 hanya pada file entry.txt (bukan pada direktori /output).

## 7. Repo lokal

- `main.py` (root), `README.md` (template requirements: owner `financehubmanager`, repo `sell-sunscreen-to-a-vampire`, run command `python3 main.py`, referral code `eadefpex`, tiga badge live make.fun persis template), `LICENSE` (MIT, OSI), `.makefun/owner.json` (wallet di atas).
- Git init + commit lokal — SHA: `9a0c568492efcf1c54df84084f53352b24004a61` ("Sell Sunscreen to a Vampire — one-line pitch (144 chars)").
- TIDAK ada repo GitHub yang dibuat — itu tugas koordinator (via PAT).
- TIDAK ada submission yang dilakukan dari sesi ini.
- TIDAK ada kartu execution-risk check yang muncul / tidak ada langkah yang terblokir selama build ini.
