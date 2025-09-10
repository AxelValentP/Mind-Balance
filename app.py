
# app.py: SERVER BACKEND FINAL (LOGGING + PENYAJIAN HALAMAN WEB)
from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
import pickle
import os
import csv

# Inisialisasi Aplikasi Flask
app = Flask(__name__, template_folder='templates')

# Muat Semua Model dan Kolom
try:
    classifier_model = pickle.load(open('classifier_model.pkl', 'rb'))
    regressor_model = pickle.load(open('regressor_model.pkl', 'rb'))
    model_columns = pickle.load(open('model_columns.pkl', 'rb'))
    print(">>> Model berhasil dimuat! Aplikasi siap menerima permintaan. <<<")
except FileNotFoundError as e:
    print(f"FATAL ERROR: File model tidak ditemukan. {e}")
    exit()

# Fungsi Preprocessing
def preprocess_data_simple(dataframe):
    df_processed = dataframe.copy()
    if 'BloodPressure' in df_processed.columns:
        df_processed = df_processed.drop('BloodPressure', axis=1)
    categorical_cols = df_processed.select_dtypes(include=['object', 'category']).columns
    df_processed = pd.get_dummies(df_processed, columns=categorical_cols, drop_first=True)
    return df_processed

# Menyimpan Data
LOG_FILE = 'log_data.csv'

def log_prediction(input_data, prediction_data):
    """Fungsi untuk menyimpan input dan prediksi ke dalam file CSV."""
    log_entry = {**input_data, **prediction_data}
    file_exists = os.path.isfile(LOG_FILE)
    try:
        with open(LOG_FILE, 'a', newline='') as csvfile:
            fieldnames = log_entry.keys()
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(log_entry)
    except Exception as e:
        print(f"Error saat menulis ke log file: {e}")

# Endpoint API Utama yang Mengembalikan Semua Prediksi
@app.route('/predict', methods=['POST'])
def predict_all():
    try:
        data_input = request.get_json()
        input_df = pd.DataFrame([data_input])
        input_preprocessed = preprocess_data_simple(input_df)
        input_final = input_preprocessed.reindex(columns=model_columns, fill_value=0)
        
        # Prediksi Klasifikasi
        class_prediction = classifier_model.predict(input_final)[0]
        class_probabilities = classifier_model.predict_proba(input_final)[0]
        class_labels = classifier_model.classes_
        prob_dict = {label: f"{prob:.1%}" for label, prob in zip(class_labels, class_probabilities)}

        # Prediksi Regresi
        reg_prediction_raw = regressor_model.predict(input_final)[0]
        reg_prediction_rounded = round(float(reg_prediction_raw))

        # Gabungkan hasil prediksi
        prediction_output = {
            'kategori_prediksi': class_prediction,
            'keyakinan_probabilitas': prob_dict,
            'skor_prediksi': reg_prediction_rounded,
            'skor_mentah': f"{reg_prediction_raw:.2f}"
        }

        # Panggil fungsi logging
        log_prediction(data_input, prediction_output)

        return jsonify(prediction_output)
    except Exception as e:
        print(f"Error pada saat prediksi: {e}")
        return jsonify({"error": "Terjadi kesalahan pada server saat memproses permintaan Anda."}), 500

# Route untuk Menyajikan Halaman HTML

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/survey')
def survey():
    return render_template('survey.html')

@app.route('/result')
def result():
    return render_template('result.html')

# Jalankan Server
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)