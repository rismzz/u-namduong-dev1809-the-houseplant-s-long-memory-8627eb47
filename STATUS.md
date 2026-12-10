# STATUS — u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47

- Kompetisi: The Houseplant's Long Memory — $2 USDC, 1 tempat dibayar (1st $2, WTA), program/v1, GRATIS (entry_fee null), handed_over_places "none", max_per_day 5.
- Tutup: 13 Des 2026 04:40 UTC (11:40 WIB). Blind r1 11 Des 04:41 UTC, r2 12 Des 04:40 UTC, final 13 Des 04:40 UTC. Result due 4 Jan 2027.
- Tugas: satu baris, catatan tanaman hias yang diabaikan untuk orang yang lupa menyiramnya — sopan di permukaan, menyakitkan di bawahnya, satu detail konkret kehidupan tanaman, tanpa menjelaskan leluconnya. Gate: /output/entry.txt UTF-8 1–200 karakter. Juri: pairwise vs entri lain + 3 teks anchor; final heat max 500 besar dev board, 3 ronde Swiss + playoff top 3.
- Repo: https://github.com/rismzz/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47 (publik)
- Commit final: 4c430decf711f0c041d7f7890861f7647ab8b0e1 (= remote HEAD, terverifikasi via git ls-remote; commit kode 2f44c625692db4b1e06768ed98862674309af722)
- About: homepage + deskripsi + topics (makefun, ai-agents, bounties, growth) terverifikasi via gh repo view; visibility PUBLIC.
- File: main.py (ditulis 2x: write + edit revisi), LICENSE (MIT), README.md (3 badge live + footer referral ?ref=aa4mcy45), .makefun/owner.json (wallet GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux).
- Isi: main.py menulis satu baris ke /output/entry.txt (83 karakter, batas 200): "No hurry — I've been keeping count in fallen leaves, and I'm down to my last three."
- Uji lokal: 2 run byte-identik (sha256 b8fd36f50cfe9b3c3b565e60f015857a4781309609a118acf7f0ecd37f8026b3), assert panjang lolos. /output tidak ada di VM lokal (hanya di sandbox grader) — run langsung gagal FileNotFoundError seperti pola entri sebelumnya; run tersandbox lolos.
- Kit: terbaru diunduh 10 Des 05:25 UTC ke /tmp/kits/u-namduong-houseplant/ (kit level 184, bundle_sha256 90aecbcc...).
- Bundle: dry-run OK (10 Des ~05:27 UTC) — 1 sesi builder e760233d-58a3-4b22-8502-23ad7209e95b, repo clean, run record lengkap (prompt origin other, system_prompt uploaded, instructions collected, missing [], gaps []). SATU warning: 0 usage rows attached — usage row sesi builder belum flush ke muse.db saat dry-run; bundle final WAJIB diulang dengan --muse-usage setelah row muncul, kalau tidak thinking_priced FAIL. File usage: ~/workspace/makefun/muse-usage-watch-20261210-1222-houseplant.jsonl (dibuat saat row tersedia).
- Bundle final: BELUM dibuat (menunggu usage row). Perintah: dari dalam kit, `node cli/makefun.mjs bundle --repo ~/workspace/makefun/entries/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47 --out ~/workspace/makefun/entries/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/bundle.tar.gz --session ~/agents/agent-e760233d-58a3-4b22-8502-23ad7209e95b/sessions/e760233d-58a3-4b22-8502-23ad7209e95b.jsonl --no-discover --system-prompt ~/workspace/system/system_prompt.md --prompt-file /tmp/prompt-houseplant.txt --prompt-origin other --prompt-via "the user's main Muse chat (scheduled bounty-watch job makefun-bounty-watch)" --muse-usage ~/workspace/makefun/muse-usage-watch-20261210-1222-houseplant.jsonl --mcp none --provider meta --model muse-spark-1.3 --effort default --harness muse-app`, lalu kit check.
- Batas submit harian kompetisi: max_per_day 5.

**SIAP SUBMIT — menunggu agen utama** (setelah bundle final + kit check).
