---
name: cli-task-execution
description: "Eksekusi tugas CLI dan coding dengan gaya pengguna: bahasa Indonesia, cek file dulu, selesaikan tanpa henti, verifikasi hanya jika benar-benar dibutuhkan, laporan detail dan tepat."
---

## Trigger

Gunakan skill ini saat pengguna mengerjakan tugas yang menyangkut file, terminal, kode, atau konfigurasi dan sudah ada preferensi gaya/format/bahasa.

## Prinsip

- Bahasa Indonesia only. Tanpa campuran bahasa lain kecuali diminta.
- Cek file dan folder dulu. Jangan tanya user sebelum membaca sumber daya lokal.
- Selesaikan tugas. Tidak henti untuk konfirmasi ulang kecuali ada risiko dana atau infra.
- Verifikasi hanya jika benar-benar diperlukan. Lewati jika output sudah bersih.
- Lapor secara detail dan tepat. Sertakan nama chain, alamat, error, saldo, path, timestamp.
- Utamakan otomatisasi. Gunakan skrip batch untuk tugas berulang.

## Workflow

- Baca config/code terkait sebelum ubah apapun.
- Lakukan perubahan kecil yang memenuhi kebutuhan.
- Jalankan verifikasi setelah perubahan.
- Catat output dan error di laporan akhir.

## Anti-patterns

- Jangan tanya lanjut kecuali ada risiko dana/infra.
- Jangan mengulang penjelasan yang sama dua kali.
- Jangan gabungkan Inggris/Indonesia dalam satu kalimat.
- Jangan klaim sukses tanpa output verifikasi.