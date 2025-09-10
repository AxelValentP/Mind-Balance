# cek_input.py
import pandas as pd
import numpy as np
import pickle
import json 

# Fungsi Preprocessing (harus sama persis dengan saat training)
def preprocess_data_simple(dataframe):
    df_processed = dataframe.copy()
    if 'BloodPressure' in df_processed.columns:
        df_processed = df_processed.drop('BloodPressure', axis=1)
    
    categorical_cols = df_processed.select_dtypes(include=['object', 'category']).columns
    df_processed = pd.get_dummies(df_processed, columns=categorical_cols, drop_first=True)
    return df_processed

# 1. Muat Semua Model dan Kolom
print("--- Memuat model dan data input ---")
try:
    classifier_model = pickle.load(open('classifier_model.pkl', 'rb'))
    regressor_model = pickle.load(open('regressor_model.pkl', 'rb'))
    model_columns = pickle.load(open('model_columns.pkl', 'rb'))
    
    with open('input.json', 'r') as f:
        input_data = json.load(f)
        
    print("Model dan file input.json berhasil dimuat.")
except FileNotFoundError as e:
    print(f"Error: File tidak ditemukan. Pastikan semua file (.pkl dan .json) ada di folder yang sama.")
    print(e)
    exit()

# Lakukan Preprocessing pada Data Input
input_df = pd.DataFrame([input_data]) # Ubah JSON menjadi DataFrame
input_preprocessed = preprocess_data_simple(input_df)
input_final = input_preprocessed.reindex(columns=model_columns, fill_value=0)

# Dapatkan Prediksi dari Kedua Model
# Prediksi dari Classifier
class_prediction = classifier_model.predict(input_final)[0]
class_probabilities = classifier_model.predict_proba(input_final)[0]
class_labels = classifier_model.classes_
prob_string = ", ".join([f"{label}: {prob:.1%}" for label, prob in zip(class_labels, class_probabilities)])

# Prediksi dari Regressor
reg_prediction_raw = regressor_model.predict(input_final)[0]
reg_prediction_rounded = round(float(reg_prediction_raw))

# 4. Tampilkan Hasil Akhir
print("\n\n--- HASIL PREDIKSI UNTUK input.json ---")
print(f"\nData Input: Skenario Stres Maksimal")
print("-" * 40)
print(f"Prediksi Skor Mentah (dari Regressor): {reg_prediction_raw:.2f} (dibulatkan menjadi {reg_prediction_rounded})")
print(f"Prediksi Kategori (dari Classifier): {class_prediction}")
print(f"Keyakinan Klasifikasi: [{prob_string}]")