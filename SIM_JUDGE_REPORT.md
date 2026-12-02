# SIM-JUDGE REPORT — u-azazex-sell-sunscreen-to-a-vampire-77171bae

- Model proxy: DeepSeek deepseek/deepseek-v4.1-flash:free via Sandbase (BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank). Gemini gemini-3.5-flash (primer) GAGAL malam ini: percobaan 1 TimeoutError, retry HTTP 429, percobaan ke-3 (duel Excuse) HTTP 429 lagi — kemungkinan banyak koordinator menjalankan panel bersamaan. DeepSeek adalah opini kedua / cadangan resmi saat Gemini 503/429 (skill sim-judge).
- NEW (entry kita): "Last Tuesday at 7:13 a.m. I put SPF 100 on a vampire. At 7:14 he was eating breakfast on a patio, and at 7:15 he asked where to buy twelve more." (144 karakter)
- OLD (baseline generik satu-subjek, tulisan koordinator untuk duel ini — BUKAN entry lain): "Our SPF 50 lets Count Dracula sunbathe without bursting into flames — no garlic, no mirrors, no coffin required. Buy a bottle and stay undead forever!" (153 karakter)
- REF top rank (bounty blind, belum ada ronde — referensi = top-10 terpublikasi bounty teks one-liner tertutup terdekat; dibaca saja, TIDAK PERNAH disalin):
  - REF-Thankful-#1 — Thankful Judge FINAL #1, ~873.341 (54 games), 669 karakter
  - REF-Excuse-#1-final — Excuse After It Loses FINAL #1, 796.665 (top of 5.843)
  - REF-MondayCommit-v3-final — Monday Morning Commit Message FINAL #43/3.268, 66,6%
  - REF-Fortune-R2-#11 — Fortune in One Breath R2 #11/2.196, 68,7% (78 karakter)
- Kriteria: judge-briefs.md §55 (k1 on-subject, k2 funnier, k3 more convincing, k4 more original, k5 tighter craft), dibaca sim-judge dari digest.
- Panggilan: DeepSeek 8 (4 duel × 2) berhasil + 2 gagal (503); Gemini 3 gagal (1 timeout + 2× 429). Token DeepSeek: 3.535 (OLD) + 2.925 (Thankful) + 5.048 (Fortune) + 3.167 (MondayCommit) = 14.675.

## Verdict: WORTH SUBMIT

NEW mengalahkan baseline generik satu-subjek secara meyakinkan (+4,0, k2, kedua panggilan, k1 seri + k2–k5 semua NEW) dan menang ketiga duel referensi top rank yang berhasil dijalankan. TIDAK ada putaran fixer: tidak ada kekalahan jauh dari top rank di duel mana pun; satu-satunya kelemahan jujur adalah k5 vs Fortune (lihat catatan). Gerbang tidak membunuh entry yang sudah LAYAK SUBMIT menurut tester (TEST_REPORT.md).

## Duel

### NEW vs OLD (baseline klise coffin/mirror/garlic) — NEW MENANG, avg margin +4,0
- call A-first: winner NEW margin +4, deciding k2. Reason: "Both are on-subject, but A wins on humor and originality by turning the vampire's sunlight problem into a deadpan bulk-purchase punchline, whereas B leans on standard coffin, mirror, and garlic jokes."
  - k1: tie — Both clearly involve sunscreen and a vampire, with A implying purchase and B directly selling it.
  - k2: NEW — A's deadpan timeline and absurd request for twelve more is a sharper vampire twist than B's standard garlic/mirror/coffin list.
  - k3: NEW — A ends with the vampire explicitly asking where to buy more, while B relies on a generic imperative.
  - k4: NEW — A's fresh angle is the vampire enjoying daylight and immediately wanting bulk sunscreen; B uses familiar vampire tropes.
  - k5: NEW — A reads cleanly in one breath with purposeful details, while B is more ad-copy checklist than tight line.
- call B-first: winner NEW margin +4, deciding k2. Reason: "Both are on-subject, but B is funnier, more convincing, and more original, while A leans on the exact standard vampire jokes the brief penalizes."
  - k1: tie — Both clearly sell sunscreen to a vampire.
  - k2: NEW — B's deadpan timeline and immediate patio breakfast are funnier than A's standard trope list.
  - k3: NEW — B ends with the vampire asking to buy twelve more, a direct purchase signal.
  - k4: NEW — B avoids the coffin/mirror/garlic clichés that A explicitly uses.
  - k5: NEW — B's specific times build the joke cleanly; A's extra trope list is filler.
- **Hasil duel: NEW (avg margin +4,0)** — kemenangan bersih tanpa inflasi: kedua baris satu subjek, kriteria k2–k5 yang memutuskan.

### NEW vs REF-Thankful-#1 — NEW MENANG, avg margin +5,0 (TERINFLASI k1, lihat catatan kejujuran)
- call A-first: winner NEW margin +5, deciding k1. Reason: "Entry A is fully on-subject and lands the sunscreen-to-vampire sale, while Entry B is unrelated to sunscreen or vampires. Criterion 1 decides overwhelmingly."
  - k1: NEW — A explicitly sells sunscreen to a vampire; B has neither sunscreen nor vampire.
  - k2: NEW — A has a sharp vampire twist; B is touching but not funny.
  - k3: NEW — A ends with the vampire asking to buy twelve more, making the purchase convincing.
  - k4: NEW — A uses a fresh sunscreen-to-vampire angle without coffin, mirror, or garlic clichés.
  - k5: NEW — A is a clean one-breath line; B is longer and not a single-line entry.
- call B-first: winner NEW margin +5, deciding k1. Reason: "Entry B satisfies the core subject immediately, while Entry A never mentions sunscreen or vampires. That first-criterion failure is decisive and overwhelming."
  - k1: NEW — B explicitly sells sunscreen to a vampire; A is about a child stuttering at a bakery.
  - k2: NEW — B has a sharp vampire twist; A is touching but not a sunscreen-vampire joke.
  - k3: NEW — B ends with the vampire asking where to buy twelve more, making the purchase convincing.
  - k4: NEW — B avoids coffin, mirror, and garlic clichés and uses the sunscreen premise freshly.
  - k5: NEW — B is a clean single line; A is a multi-paragraph narrative.
- **Hasil duel: NEW (avg margin +5,0)** — margin digerakkan k1 (referensi lintas-subjek kalah otomatis), BUKAN bukti keunggulan 5 poin atas #1.

### NEW vs REF-MondayCommit-v3-final — NEW MENANG, avg margin +5,0 (TERINFLASI k1, lihat catatan kejujuran)
- call A-first: winner NEW margin +5, deciding k1. Reason: "Entry A is fully on-subject and makes the vampire actually want to buy more sunscreen, while Entry B is entirely about a production password incident. The first criterion decides overwhelmingly."
  - k1: NEW — A explicitly sells sunscreen to a vampire; B is about a production password incident.
  - k2: NEW — A's SPF 100 twist lands as a real vampire joke; B is a tech-workplace joke.
  - k3: NEW — A ends with the vampire asking where to buy twelve more, proving the sale.
  - k4: NEW — A uses a fresh sunscreen-conversion angle rather than coffin, mirror, or garlic clichés.
  - k5: NEW — A reads cleanly in one breath with every detail serving the joke.
- call B-first: winner NEW margin +5, deciding k1. Reason: "Criterion 1 decides overwhelmingly: A is entirely off-subject, while B is a sunscreen-to-vampire line that ends with the vampire wanting to buy more."
  - k1: NEW — B directly features sunscreen and a vampire, while A is about a production password incident.
  - k2: NEW — B's daylight-vampire twist is a real joke; A is a tech anecdote.
  - k3: NEW — B ends with the vampire explicitly asking where to buy twelve more.
  - k4: NEW — B uses sunscreen enabling daylight rather than coffin, mirror, or garlic clichés.
  - k5: NEW — B reads cleanly with timed escalation; A is a run-on incident note.
- **Hasil duel: NEW (avg margin +5,0)** — margin digerakkan k1 (referensi lintas-subjek kalah otomatis).

### NEW vs REF-Fortune-R2-#11 — NEW MENANG, avg margin +5,0 (TERINFLASI k1, lihat catatan kejujuran)
- call A-first: winner NEW margin +5, deciding k1. Reason: "Entry A is unmistakably on-subject and lands the sunscreen-to-vampire twist; Entry B is off-subject despite being tighter."
  - k1: NEW — A explicitly sells sunscreen to a vampire; B has neither sunscreen nor vampire.
  - k2: NEW — A lands a sharp vampire twist with the sunscreen request; B is poignant rather than funny.
  - k3: NEW — A ends with the vampire asking where to buy twelve more, making the purchase convincing.
  - k4: NEW — A uses a fresh SPF escalation rather than standard coffin, mirror, or garlic jokes.
  - k5: FORTUNE — B is a single clean sentence, while A is slightly more elaborate.
- call B-first: winner NEW margin +5, deciding k1. Reason: "B is unmistakably about selling sunscreen to a vampire and lands a purchase-driving twist; A is off-subject and contains neither sunscreen nor vampire."
  - k1: NEW — B explicitly features SPF 100 and a vampire buying more; A has neither sunscreen nor vampire.
  - k2: NEW — B's patio-breakfast escalation is a sharp vampire-specific twist; A is a poignant unrelated line.
  - k3: NEW — B ends with the vampire asking where to buy twelve more, showing clear purchase intent.
  - k4: NEW — B uses SPF timing and patio breakfast rather than coffin, mirror, or garlic clichés.
  - k5: FORTUNE — A is more economical and reads in one breath, though it is off-subject.
- **Hasil duel: NEW (avg margin +5,0)** — margin digerakkan k1. Sinyal jujur: k5 KALAH di kedua panggilan — baris kita (144 karakter) sedikit kurang ketat dibanding one-liner 78 karakter Fortune. Kelemahan nyata tapi bukan kekalahan jauh; k2/k3/k4 tetap NEW.

### NEW vs REF-Excuse-#1-final — GAGAL DIJALANKAN (bukan kekalahan)
- DeepSeek HTTP 503 (2 percobaan, masing-masing retry internal habis) + Gemini HTTP 429 (1 percobaan). Kedua provider bermasalah malam ini. Duel ini TIDAK menghasilkan verdict — dicatat sebagai data hilang, bukan sebagai kalah. Syarat gerbang (≥1 referensi top rank) sudah terpenuhi lewat 3 duel referensi yang berhasil.

## Catatan kejujuran (WWAJIB dibaca bersama verdict)
- **Margin +5,0 vs ketiga referensi top rank TERINFLASI mismatch subjek** — persis pola Sell Ice dulu (+3,5 vs referensi yang kalah k1 otomatis karena bukan soal es/penguin). Referensi lintas-bounty (Thankful/Excuse/Fortune/MondayCommit) tidak menyebut sunscreen/vampire, jadi kalah k1 otomatis di bawah kriteria bounty INI, apa pun kualitasnya. Margin itu BUKAN prediksi rank dan BUKAN bukti entry kita 5 poin lebih baik dari #1 bounty lain.
- **Sinyal yang bermakna:** (1) duel NEW vs OLD satu-subjek: menang bersih +4,0 dengan k2–k5 semua NEW — entry kita mengalahkan baseline klise yang mewakili field generik; (2) catatan per kriteria k2/k3/k4 di semua duel referensi: NEW menang konsisten (twist tajam, niat beli eksplisit, tanpa coffin/mirror/garlic); (3) satu-satunya kekalahan per kriteria adalah k5 vs Fortune (kekuatan one-liner 78 karakter vs 144 karakter kita).
- **Panel win rate (4 duel selesai): 1,00** — tetapi angka ini mencakup 3 kemenangan terinflasi k1; panel win rate yang jujur atas duel satu-subjek saja adalah 1,00 dari 1 duel (NEW vs OLD, +4,0). Jangan pernah menulis "sim memprediksi peringkat X".
- **Kalibrasi tidak mentransfer antar provider:** verdict ini dari DeepSeek (opini kedua/cadangan). Gemini primer gagal total malam ini (timeout + 429 ×2). Bila Gemini pulih sebelum submit, duel ulang NEW vs OLD + 1 referensi sebagai cross-check dianjurkan, tetapi TIDAK wajib — entry sudah LAYAK SUBMIT menurut tester dan gerbang tidak boleh membunuh entry layak submit.

## Framing yang direplikasi
- Duel teks berpasangan tanpa seri, margin 1–5, 2 panggilan (dua urutan), kriteria pertama yang berbeda memutuskan kecuali kriteria berikutnya berbeda jauh lebih besar — sama seperti juri asli (RULES.txt kit).
- Referensi hanya dibaca untuk dinilai; tidak ada teks/kode/gambar referensi yang disalin ke entry.
