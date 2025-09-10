# Mind-Balanced

Mind-Balanced adalah aplikasi berbasis Python untuk mendeteksi tingkat keseimbangan mental menggunakan machine learning.  
Repo ini berisi source code aplikasi, model machine learning, dan resource pendukung.

---

## Fitur
- Prediksi berbasis Machine Learning  
- Visualisasi hasil prediksi  
- UI/UX sederhana dengan Flask  
- Mudah dijalankan secara lokal  

---

## Setup Project

### 1. Clone Repository
```bash
git clone https://github.com/AxelValentP/Mind-Balance.git
cd Mind-Balance
2. Buat Virtual Environment
bash
Copy code
python -m venv venv
3. Aktifkan Virtual Environment
Windows (PowerShell):

bash
Copy code
venv\Scripts\Activate.ps1
Windows (CMD):

bash
Copy code
venv\Scripts\activate.bat
Linux / MacOS:

bash
Copy code
source venv/bin/activate
4. Install Dependencies
Pastikan pip sudah terbaru:

bash
Copy code
pip install --upgrade pip
Lalu install semua dependency dari requirements.txt:

bash
Copy code
pip install -r requirements.txt
5. Jalankan Aplikasi
bash
Copy code
python app.py
Aplikasi akan berjalan di http://127.0.0.1:5000/

Struktur Folder (ringkas)
csharp
Copy code
Mind-Balanced/
│── app.py              # Entry point aplikasi
│── requirements.txt    # Dependency Python
│── static/             # File CSS/JS/Images
│── templates/          # File HTML (Jinja2/Flask)
│── models/             # Model ML
│── data/               # Dataset (opsional)
│── venv/               # Virtual Environment (ignored in git)
Catatan
Jangan commit folder venv/ ke repository (sudah di-ignore lewat .gitignore).

Jika ada file besar (misalnya model .pkl di atas 50MB), gunakan Git LFS.

Jalankan ulang pip install -r requirements.txt jika ada dependency baru.