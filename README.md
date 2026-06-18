# Gerçek Zamanlı Boğulma Tespit Sistemi

Bu proje, yüzme alanlarında meydana gelebilecek boğulma durumlarını görüntü işleme ve yapay zekâ kullanarak tespit etmek amacıyla geliştirilmiştir.

Proje kapsamında hazır bir veri seti kullanmak yerine, **yüzme ve boğulma senaryolarına ait videolar tarafımızdan çekilerek özgün bir veri seti oluşturulmuştur**. Hazırlanan görüntüler etiketlenmiş ve YOLO tabanlı nesne tespit modeli bu veri setiyle eğitilmiştir.

## Projenin Amacı

Sistem, havuz veya benzeri yüzme alanlarından alınan görüntüleri analiz ederek kişilerin durumlarını sınıflandırmayı amaçlar.

Model aşağıdaki üç sınıfı tespit edebilir:

- `swimming` — Normal yüzme
- `struggling` — Suda zorlanma
- `drowning` — Boğulma durumu

## Veri Setinin Oluşturulması

Bu projede kullanılan veri seti tarafımızdan hazırlanmıştır.

Veri setinin oluşturulma süreci:

1. Normal yüzme videoları çekildi.
2. Kontrollü ortamda boğulma ve suda zorlanma senaryoları canlandırıldı.
3. Videolar görüntü karelerine ayrıldı.
4. Görüntülerdeki kişiler sınıflarına göre etiketlendi.
5. Veriler eğitim, doğrulama ve test bölümlerine ayrıldı.
6. Hazırlanan veri seti kullanılarak model eğitildi.

Bu yöntem sayesinde modelin gerçek kullanım senaryolarına benzeyen görüntüler üzerinde eğitilmesi amaçlandı.

## Nasıl Çalışır?

1. Kamera veya video kaynağından görüntü alınır.
2. Video, kareler halinde işlenir.
3. Eğitilmiş model her karede bulunan kişileri analiz eder.
4. Kişinin durumu yüzme, zorlanma veya boğulma olarak sınıflandırılır.
5. Tespit sonucu görüntü üzerinde renkli kutularla gösterilir.

### Gösterim Renkleri

- **Yeşil:** Normal yüzme
- **Turuncu:** Suda zorlanma
- **Kırmızı:** Boğulma

## Kullanılan Teknolojiler

- **Python**
- **YOLOv8**
- **Ultralytics**
- **OpenCV**
- **Roboflow**
- **PyTorch**

## Proje Akışı

```text
Kamera veya Video
        ↓
Görüntü Karelerinin Alınması
        ↓
YOLO Modeli ile Analiz
        ↓
Yüzme / Zorlanma / Boğulma Tespiti
        ↓
Sonucun Ekranda Gösterilmesi
```

## Dosya Yapısı

```text
real-time-drowning-detection-main/
├── Drowning-Detection/       # Eğitim, doğrulama ve test veri seti
├── runs/detect/              # Model eğitim sonuçları
├── model_train.py            # Model eğitim kodu
├── swimming_analysis.py      # Video analiz ve tespit kodu
├── dowload_dataset.py        # Veri setini indirme kodu
├── yolov8n.pt                # Başlangıç YOLO modeli
└── Drowning.mp4              # Örnek test videosu
```

Eğitilen en başarılı model aşağıdaki dizinde bulunmaktadır:

```text
runs/detect/train3/weights/best.pt
```

## Kurulum

Projeyi bilgisayarınıza klonlayın:

```bash
git clone https://github.com/tuanasimseek/real-time-drowning-detection-main.git
cd real-time-drowning-detection-main
```

Gerekli Python kütüphanelerini yükleyin:

```bash
pip install ultralytics opencv-python roboflow torch
```

## Modelin Eğitilmesi

Veri setinin `data.yaml` yolunu `model_train.py` dosyasında kendi bilgisayarınıza göre düzenleyin.

Ardından modeli eğitin:

```bash
python model_train.py
```

Eğitim sonuçları ve model ağırlıkları `runs/detect/` dizinine kaydedilir.

## Video Analizi

Analiz edilecek videonun yolunu `swimming_analysis.py` dosyasında düzenleyin.

Programı çalıştırın:

```bash
python swimming_analysis.py
```

Analiz ekranını kapatmak için `Q` tuşuna basabilirsiniz.
