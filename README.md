# Classification of Math Numbers and Symbols (ESP / MPU6050)

Recognizing handwritten-style math characters from **MPU6050 motion-sensor data** collected while writing digits and symbols with a marker.

## Data
- 14 classes: digits 0–9 and symbols `+ − ÷ ×`
- Two sensor placements: **Front** and **End** of the marker
- 300 CSV files per class per placement (4,200 per placement); each CSV is one writing instance with timestamp, accelerometer (AX/AY/AZ), and gyroscope (GX/GY/GZ) values
- Live capture via MQTT (`PythonMQTT_Subscribe.py`)

## Models compared (notebook outputs)
| Model | Front test acc. | End test acc. |
|---|---|---|
| CNN-ANN | val acc. up to ~1.000 | val acc. up to ~0.995 |
| LSTM | val acc. up to ~0.994 | val acc. up to ~0.994 |
| SVM | 0.983 | 0.956 |
| KNN | 0.980 | 0.957 |
| Naive Bayes | 0.550 | 0.480 |

Deep models (CNN/LSTM) clearly outperform classical baselines; Naive Bayes is a weak baseline, as expected for raw time-series. Front placement generally beats End.

## Repo hygiene note
The raw `Data/` folder is large (~105 MB, thousands of CSVs). Before promoting this repo, reduce it: keep a small sample per class + a data dictionary, or host the full dataset separately and link it.

## Tech
Python, TensorFlow/Keras, scikit-learn, MQTT, ESP8266/ESP32 + MPU6050.
