---
title: "HTML, CSS, dan JavaScript untuk Kesadaran Keamanan Web"
linkTitle: "03. HTML, CSS & JS"
weight: 30
description: "Pahami bagaimana peramban merender HTML, CSS, dan JavaScript melalui DOM, serta pelajari secara defensif mengapa textContent mencegah risiko XSS dibandingkan innerHTML."
level: "Beginner"
tags:
  - html
  - css
  - javascript
  - dom
  - web-security
  - xss-prevention
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Bagaimana **HTML**, **CSS**, dan **JavaScript** bekerja bersama di dalam peramban web (browser).
- Bagaimana formulir HTML mengumpulkan input pengguna dan bagaimana JavaScript merespons event melalui **Document Object Model (DOM)**.
- Mengapa memasukkan teks pengguna yang tidak tepercaya ke dalam `innerHTML` menimbulkan risiko **Cross-Site Scripting (XSS)**, dan mengapa `textContent` merupakan pilihan bawaan yang aman untuk teks biasa.

### Mengapa Ini Penting

Dasbor TI modern, portal tiket, konsol admin, dan aplikasi internal semuanya berjalan di dalam peramban web. Meskipun Anda tidak membuat situs web sebagai pekerjaan utama, kemampuan membaca HTML, CSS, dan JavaScript dasar membantu Anda memeriksa halaman peramban, memahami cara formulir mengirim input, serta mengenali cara yang aman versus tidak aman dalam menampilkan teks dari pengguna di halaman web.

### Prasyarat

- Pemahaman dasar mengenai cara klien web dan server berkomunikasi (latar belakang yang bermanfaat di [Networking](/id/networking/) dan [Cybersecurity](/id/cybersecurity/)).
- Peramban web modern apa pun (Firefox, Chromium, Chrome, atau Edge) untuk membuka berkas `.html` lokal.

---

## Dasar-Dasar

Setiap halaman web bergantung pada tiga teknologi sisi klien yang berbeda, yang di-parse dan digabungkan oleh peramban:

### 1. HTML — Struktur dan Formulir

**HTML (HyperText Markup Language)** mendefinisikan struktur dan makna konten menggunakan elemen (tag) seperti judul (`<h1>`), paragraf (`<p>`), daftar (`<ul>`), dan formulir (`<form>`).

Formulir sangat penting bagi kesadaran keamanan karena menjadi titik masuk utama bagi **input pengguna yang tidak tepercaya**:

```html
<form id="note-form">
  <label for="note-input">Status Note</label>
  <input id="note-input" name="note" type="text" required />
  <button type="submit">Post Note</button>
</form>
```

### 2. CSS — Tampilan Visual

**CSS (Cascading Style Sheets)** mengontrol tampilan elemen HTML—warna, font, jarak, bingkai, dan tata letak—menggunakan **selector** dan aturan **properti: nilai**:

```css
.card {
  max-width: 520px;
  padding: 1rem;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
}
```

CSS hanya memengaruhi tampilan visual; CSS tidak memvalidasi atau menyaring data pengguna untuk keamanan.

### 3. JavaScript — Perilaku, DOM, dan Event

**JavaScript** berjalan di dalam peramban untuk membuat halaman menjadi interaktif. Saat peramban memuat dokumen HTML, ia membangun pohon objek langsung di memori yang disebut **Document Object Model (DOM)**. JavaScript membaca dan memperbarui pohon tersebut serta mendengarkan aksi pengguna (klik, pengetikan, pengiriman formulir) menggunakan `addEventListener()`:

```javascript
const form = document.getElementById("note-form");
form.addEventListener("submit", (event) => {
  event.preventDefault(); // Keep handling in JavaScript without reloading the page
});
```

---

## Konsep Inti

### Cara Peramban Merender Halaman dan Menangani Event

```mermaid
flowchart LR
    A["Berkas HTML\n(Struktur & Formulir)"] --> D["Pohon DOM Peramban"]
    B["Gaya CSS\n(Tata Letak & Tampilan)"] --> D
    C["JavaScript\n(Event Listener)"] --> D
    D --> E["Halaman Web yang Dirender"]
    E -->|Input Pengguna / Kirim| C
```

### Kesadaran Defensif: `textContent` vs. `innerHTML`

Saat JavaScript menampilkan teks yang diberikan oleh pengguna (misalnya, nama pengguna, kata pencarian, atau komentar tiket), **properti DOM yang Anda pilih memengaruhi keamanan secara langsung**:

```mermaid
flowchart TD
    U["Input Pengguna Tidak Tepercaya\n(dari kolom formulir atau URL)"] --> Choice{"Properti DOM Mana?"}
    Choice -->|"element.innerHTML = input"| Risk["Parser HTML Peramban Berjalan\nTanda kurung sudut ditafsirkan sebagai HTML aktif\n(Menimbulkan Risiko XSS)"]
    Choice -->|"element.textContent = input"| Safe["Diperlakukan Ketat sebagai Teks Biasa\nTanpa parsing HTML atau pembuatan elemen\n(Standar Aman)"]
```

- **`innerHTML`** melewatkan kembali string tersebut melalui parser HTML peramban. Jika aplikasi memasukkan input yang tidak tepercaya ke `innerHTML`, karakter markup apa pun (`<`, `>`) di dalam input tersebut ditafsirkan sebagai struktur HTML aktif alih-alih teks biasa. Penyerang menyalahgunakan sink HTML yang tidak aman seperti `innerHTML` untuk melancarkan **Cross-Site Scripting (XSS)**—menyisipkan markup atau perilaku skrip yang tidak sah ke dalam sesi peramban pengguna lain.
- **`textContent`** menuliskan karakter persis seperti apa adanya ke dalam simpul teks biasa (plain text node). Peramban tidak pernah mem-parsing tanda kurung sudut sebagai tag, sehingga input pengguna selalu tampil secara literal sebagai teks di layar.

### Membandingkan Tiga Lapisan Web

| Lapisan | Tanggung Jawab | Komponen Utama | Pelajaran Kesadaran Keamanan |
|---|---|---|---|
| **HTML** | Struktur halaman & kontrol input | `<form>`, `<label>`, `<input>`, `<p>`, `<div>` | Formulir menerima input tidak tepercaya; `required`/`maxlength` sisi klien membantu UX, bukan penegakan keamanan |
| **CSS** | Pengaturan gaya & tata letak visual | Selector (`.class`, `#id`), warna, jarak | Gaya menyembunyikan atau memformat elemen secara visual, tetapi elemen tersembunyi tetap dapat dibaca di kode sumber halaman |
| **JavaScript** | Interaktivitas & pembaruan DOM | `getElementById`, `addEventListener`, `textContent` | Selalu perlakukan input pengguna sebagai data, bukan HTML yang dapat dieksekusi; utamakan `textContent` daripada `innerHTML` |

### Pola Output DOM yang Aman vs. Berisiko

| Tujuan | Pola Berisiko (Hindari untuk Input Tidak Tepercaya) | Pola Defensif yang Aman |
|---|---|---|
| Menampilkan nama atau komentar pengguna | `el.innerHTML = userText;` | `el.textContent = userText;` |
| Menambahkan item daftar baru dari input pengguna | `list.innerHTML += "<li>" + userText + "</li>";` | `const li = document.createElement("li"); li.textContent = userText; list.appendChild(li);` |
| Menetapkan atribut secara aman | Menyusun string HTML mentah dengan penggabungan string | `el.setAttribute(...)` dengan validasi allowlist yang ketat |

---

## Contoh Praktis

### Contoh 1: Papan Catatan Status yang Aman (HTML + CSS + JavaScript)

Berkas HTML tunggal yang berdiri sendiri ini mendemonstrasikan struktur formulir HTML semantik, gaya CSS yang rapi, dan manipulasi DOM yang aman menggunakan `createElement()` serta `textContent`.

Simpan kode berikut sebagai `safe_notes.html` dan buka langsung di peramban Anda (klik dua kali atau jalankan `xdg-open safe_notes.html` di Linux):

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OrchidLabs Safe Status Board</title>
  <style>
    body {
      font-family: system-ui, sans-serif;
      background: #f8fafc;
      color: #0f172a;
      margin: 2rem;
    }
    .panel {
      max-width: 540px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 1.25rem;
    }
    label {
      display: block;
      font-weight: 600;
      margin-bottom: 0.4rem;
    }
    input {
      width: 100%;
      box-sizing: border-box;
      padding: 0.5rem;
      margin-bottom: 0.75rem;
      border: 1px solid #94a3b8;
      border-radius: 4px;
    }
    button {
      padding: 0.5rem 1rem;
      background: #0284c7;
      color: #ffffff;
      border: none;
      border-radius: 4px;
      cursor: pointer;
    }
    ul {
      margin-top: 1rem;
      padding-left: 1.25rem;
    }
    li {
      margin-bottom: 0.35rem;
    }
  </style>
</head>
<body>
  <main class="panel">
    <h1>Team Status Notes</h1>
    <form id="note-form">
      <label for="note-input">Enter a short status update:</label>
      <input id="note-input" type="text" placeholder="e.g., Backups verified at 08:00" required />
      <button type="submit">Add Note</button>
    </form>
    <p id="feedback" aria-live="polite"></p>
    <ul id="note-list"></ul>
  </main>

  <script>
    const form = document.getElementById("note-form");
    const input = document.getElementById("note-input");
    const noteList = document.getElementById("note-list");
    const feedback = document.getElementById("feedback");

    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const message = input.value.trim();
      if (!message) {
        feedback.textContent = "Please enter a non-empty note.";
        return;
      }

      const item = document.createElement("li");
      item.textContent = message; // Safe: renders literal text, never parses HTML
      noteList.appendChild(item);

      feedback.textContent = `Added note (${noteList.children.length} total).`;
      input.value = "";
      input.focus();
    });
  </script>
</body>
</html>
```

**Perilaku yang Diharapkan:**

1. Mengetik `Backups verified at 08:00` dan mengeklik **Add Note** akan menambahkan item poin yang rapi: `Backups verified at 08:00` dan menampilkan `Added note (1 total).`
2. Mengetik teks tidak berbahaya yang kebetulan mengandung tanda kurung sudut—seperti `<strong>Maintenance Window: 02:00</strong>`—akan merender karakter persis `<strong>Maintenance Window: 02:00</strong>` secara literal, bukan mengubah teks menjadi cetak tebal.

---

### Contoh 2: Mengapa `textContent` Berbeda dari `innerHTML` (Ilustrasi Markup Tidak Berbahaya)

Untuk melihat *mengapa* panduan keamanan memperingatkan terhadap penggunaan `innerHTML` untuk input yang tidak tepercaya, bandingkan cara peramban menangani string teks tidak berbahaya yang sama, yaitu `<strong>Maintenance Notice</strong>`, pada kedua properti tersebut:

```javascript
const sampleInput = "<strong>Maintenance Notice</strong>";

// SAFE: Browser treats every character as literal text
safeBox.textContent = sampleInput;
// Visible on screen: <strong>Maintenance Notice</strong>

// RISKY WITH UNTRUSTED INPUT: Browser parses the string as live HTML
// unsafeBox.innerHTML = sampleInput;
// Visible on screen: Maintenance Notice (rendered as a live bold <strong> element)
```

Perhatikan inti pelajarannya: jika sebuah halaman membiarkan input tidak tepercaya membuat elemen `<strong>` yang tidak berbahaya sekalipun melalui `innerHTML`, jalur parsing yang sama memungkinkan penyerang menyisipkan elemen HTML atau atribut event yang tidak diinginkan—yang menjadi akar penyebab **DOM-based Cross-Site Scripting (XSS)**. Selalu pilih `textContent` kapan pun Anda hanya perlu menampilkan teks.

---

## Uji Pemahaman

1. Apa peran masing-masing dari HTML, CSS, dan JavaScript di dalam peramban web?
<details>
<summary>Lihat Jawaban</summary>
HTML mendefinisikan struktur halaman dan elemen input (seperti formulir dan judul), CSS mengontrol tampilan visual dan tata letak, dan JavaScript menambahkan perilaku interaktif dengan membaca dan memperbarui DOM peramban sebagai respons terhadap event.
</details>

2. Apa itu Document Object Model (DOM)?
<details>
<summary>Lihat Jawaban</summary>
DOM adalah representasi objek berstruktur pohon yang hidup dari sebuah dokumen HTML yang dibangun peramban di memori, memungkinkan JavaScript membaca nilai, merespons event pengguna, dan memperbarui konten halaman secara dinamis.
</details>

3. Mengapa menetapkan input pengguna yang tidak tepercaya ke `element.innerHTML` menimbulkan risiko XSS, sedangkan `element.textContent` tidak?
<details>
<summary>Lihat Jawaban</summary>
<code>innerHTML</code> mengirimkan string melalui parser HTML peramban, mengubah karakter markup menjadi elemen HTML aktif. <code>textContent</code> memasukkan string secara ketat sebagai teks biasa, sehingga tanda kurung sudut dan markup ditampilkan secara literal dan tidak pernah di-parse atau dieksekusi sebagai HTML.
</details>

4. Pada Contoh 1, mengapa event listener `submit` memanggil `event.preventDefault()`?
<details>
<summary>Lihat Jawaban</summary>
Secara bawaan, mengirimkan formulir HTML memicu navigasi/pemuatan ulang halaman di peramban. Memanggil <code>event.preventDefault()</code> menghentikan pemuatan ulang bawaan sehingga JavaScript dapat memvalidasi input dan memperbarui daftar di halaman saat ini dengan rapi.
</details>

---

## Bacaan Lanjutan

- [MDN Web Docs: Dasar-Dasar HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content) — Panduan resmi tingkat pemula untuk struktur HTML dan formulir.
- [MDN Web Docs: Langkah Pertama CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics) — Pengantar resmi selector dan styling CSS.
- [MDN Web Docs: `Node.textContent`](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent) — Referensi yang menjelaskan `textContent` dan mengapa ia mencegah XSS dibandingkan `innerHTML`.
- [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — Panduan defensif resmi untuk mencegah XSS.
- **Modul Berikutnya:** [04. Dasar-Dasar SQL untuk Keamanan Basis Data](/id/programming/04-basic-sql-for-database-security/)
