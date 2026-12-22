# DED Vila Modern Tropis Minimalis 1 Lantai

Desain rumah tinggal satu lantai di kavling 10 x 14 m: gambar kerja (DED) dari AutoCAD, laporan perancangan, dan 12 ilustrasi suasana. Semua data proyek adalah data dummy, jadi rumah ini contoh rumah impian, bukan proyek nyata.

Disusun oleh **Bagaskara Amukti Palapa** (NIM 261420008), [mooncrust.my.id](https://mooncrust.my.id).

Website proyek: [dedvila.mooncrust.my.id](https://dedvila.mooncrust.my.id) (alamat cadangan: [ded-vila-modern-tropis.vercel.app](https://ded-vila-modern-tropis.vercel.app)). Artikel perancangannya ada di [halaman artikel](https://dedvila.mooncrust.my.id/artikel.html).

![Tampak depan](ilustrasi/01-tampak-depan-siang.jpeg)

Laporan lengkapnya ada di [laporan/Dokumen-Desain-Vila-Modern-Tropis.pdf](laporan/Dokumen-Desain-Vila-Modern-Tropis.pdf) (29 halaman). Versi Word-nya ada di folder yang sama.

## Isi repo

| Folder | Isi |
|---|---|
| `laporan/` | Laporan perancangan (Word dan PDF) dan gambar sampul |
| `gambar-kerja/` | 14 gambar kerja yang dipotong dari lembar induk A0 |
| `ilustrasi/` | 12 ilustrasi suasana eksterior dan interior |
| `autocad/` | Berkas gambar asli `DED-Vila-Modern-Tropis.dwg`, skrip Python yang menggambar tiap tahap, dan screenshot progres |
| `arsip/` | Laporan pengujian awal koneksi AutoCAD |
| `website/` | Halaman web proyek dan artikel, dipasang di Vercel dari folder ini (`npx vercel deploy --prod`) |
| `publikasi/` | Dokumentasi publikasi online (Word), salinan artikel untuk blog, dan screenshot tiap platform |

## Publikasi

Artikel perancangan rumah ini juga terbit di:

- Medium: [Merancang Rumah Tropis 1 Lantai di Kavling 10 x 14 m](https://medium.com/@karabagas580/merancang-rumah-tropis-1-lantai-di-kavling-10-x-14-m-0ca97d65fed5)
- Blogger: [bagaskaraamuktipalapa.blogspot.com](https://bagaskaraamuktipalapa.blogspot.com/2026/12/merancang-rumah-tropis-1-lantai-di.html)
- WordPress.com: [bagaskaraamuktipalapa.wordpress.com](https://bagaskaraamuktipalapa.wordpress.com/2026/12/21/merancang-rumah-tropis-1-lantai-di-kavling-10-x-14-m/)
- Telegraph: [telegra.ph](https://telegra.ph/Merancang-Rumah-Tropis-1-Lantai-di-Kavling-10-x-14-m-12-21)
- Rentry: [rentry.co/bagaskara-ded-vila](https://rentry.co/bagaskara-ded-vila)

Nama penulis di setiap artikel menaut ke profil [mooncrust.my.id/bagaskara](https://mooncrust.my.id/bagaskara). Website proyek, blog Blogger, dan situs WordPress sudah didaftarkan di Google Search Console, dan sitemap-nya sudah dikirim. Rinciannya, termasuk screenshot tiap platform, ada di [publikasi/Dokumentasi-Publikasi-Online.docx](publikasi/Dokumentasi-Publikasi-Online.docx).

## Data proyek

| Data | Keterangan |
|---|---|
| Luas lahan | 140 m² (10 x 14 m) |
| Luas bangunan | ± 79 m², diukur dari as dinding |
| Koefisien dasar bangunan | ± 56% |
| Kamar tidur / kamar mandi | 2 / 2 |
| Area luar | Carport 1 mobil, teras, kolam koi, kolam renang 2,5 x 5 m dengan deck kayu |
| Ketinggian | Lantai dalam ±0,00, pelat atap +3,90 m, puncak parapet +4,50 m |
| Struktur | Beton bertulang fc' 25 MPa, pondasi footplat dan batu kali |
| Atap | Pelat dak beton 12 cm, screed miring 2% ke 4 roof drain |

Rumah dibagi tiga zona dari depan ke belakang. Di depan ada carport, teras foyer, dan kolam koi. Di tengah ada dry kitchen, ruang makan, dan ruang keluarga dalam satu ruang 10 x 4 m tanpa sekat. Di belakang ada kamar tamu, koridor dengan skylight, KM 2, walk-in closet, master bedroom dengan KM 1, dan kolam renang.

![Denah 3D](ilustrasi/12-denah-3d.jpeg)

## Gambar kerja

Satu lembar induk A0 berisi 12 gambar: denah arsitektur, denah pondasi, denah pembalokan dan atap, denah plumbing dan elektrikal, tampak depan, potongan A-A, potongan B-B, tampak belakang, detail penulangan, detail footplat dan dinding kolam, jadwal kusen, serta tabel struktur. Kop gambar ada di sisi kanan lembar.

![Lembar induk A0](gambar-kerja/01-lembar-induk.png)

## Ilustrasi

| | | |
|---|---|---|
| ![](ilustrasi/02-tampak-depan-senja.jpeg) | ![](ilustrasi/05-ruang-keluarga-dry-kitchen.jpeg) | ![](ilustrasi/07-master-bedroom.jpeg) |
| Tampak depan, senja | Ruang keluarga dan dry kitchen | Master bedroom |
| ![](ilustrasi/08-kt2-kamar-tamu.jpeg) | ![](ilustrasi/09-koridor-skylight.jpeg) | ![](ilustrasi/10-walk-in-closet.jpeg) |
| Kamar tamu (KT 2) | Koridor dengan skylight | Walk-in closet |
| ![](ilustrasi/06-km1-kamar-mandi-master.jpeg) | ![](ilustrasi/11-km2-kamar-mandi-tamu.jpeg) | ![](ilustrasi/03-area-kolam-renang.jpeg) |
| Kamar mandi master (KM 1) | Kamar mandi tamu (KM 2) | Area kolam renang |

Jenis tanaman, mobil, perabot, dan isi ruangan di ilustrasi hanya contoh. Kalau ada perbedaan, ukuran dan tata letak mengikuti gambar kerja.

## Membuka berkas

- `autocad/DED-Vila-Modern-Tropis.dwg` dibuka dengan AutoCAD. Gambarnya memakai 17 layer (A-, S-, M-, E-, dan G-).
- Skrip di `autocad/scripts/` menggambar ulang tiap tahap lewat COM (Python dengan pywin32) saat AutoCAD sedang terbuka. Urutannya `tahap1a.py` sampai `tahap8.py`, dan semuanya memakai fungsi dari `ded_lib.py`. Skrip ini hanya pernah dijalankan di laptop penyusun.

## Catatan

- Sebelum dipakai untuk membangun, ukuran struktur, tulangan, dan instalasi plumbing serta listrik harus dihitung ulang dan disahkan tenaga ahli bersertifikat.
- Ukuran ditulis dalam milimeter, sedangkan elevasi ditulis dalam meter terhadap lantai dalam ±0,00.
- Kit tampilan di `website/assets/` berasal dari [Taste Skill](https://github.com/Leonxlnx/taste-skill) karya Leonxlnx, berlisensi MIT. Teks lisensinya ada di `website/assets/LICENSE-taste-skill.txt`.

© 2026 Bagaskara Amukti Palapa (261420008)
