from roboflow import Roboflow
import cv2

# Roboflow API'si ile modelin yüklenmesi
rf = Roboflow(api_key="S8UhyaRyIOUV0rDMc0FI")  # API anahtarınızı buraya ekleyin
project = rf.workspace("sema-bntez").project("drowning-detection-t3ymy")  # Proje adı ve workspace
model = project.version(2).model  # Modelin versiyonunu yükleyin

# Video dosyasının yolu
video_path = '/Users/semanurcan/Desktop/boğulma videoları/WhatsApp Video 2024-12-25 at 22.55.09 (1).mp4'
cap = cv2.VideoCapture(video_path)

# Video çözünürlüğünü düşürme
resize_width = 640
resize_height = 480

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Çözünürlüğü düşür
    frame = cv2.resize(frame, (resize_width, resize_height))

    # Modelle tahmin yapma
    results = model.predict(frame, confidence=20, overlap=10).json()  # Daha düşük parametreler

    # Sonuçları çizme ve işleme
    for prediction in results['predictions']:
        x1 = int(prediction['x'])
        y1 = int(prediction['y'])
        width = int(prediction.get('width', 0))
        height = int(prediction.get('height', 0))

        x1 = int(x1 - width / 2)
        y1 = int(y1 - height / 2)
        x2 = int(x1 + width / 2)
        y2 = int(y1 + height/ 2)

        # x2 = x1 + width
        # y2 = y1 + height

        label = prediction['class']
        confidence = prediction['confidence']

        # Sonuçları video üzerinde çiz
        if label == 'swimming':
            color = (0, 255, 0)  # Yeşil
        elif label == 'struggling':
            color = (0, 165, 255)  # Turuncu
        elif label == 'drowning':
            color = (0, 0, 255)  # Kırmızı

        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)  # Çerçeve çizme
        cv2.putText(frame, f'{label}: {confidence:.2f}', (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)  # Etiket yazma

    # Sonuçları ekranda gösterme
    cv2.imshow('Swimming Analysis', frame)

    # FPS ayarı
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_delay = int(1000 / fps)  # Her kare arasındaki gecikmeyi milisaniye olarak ayarlar
    if cv2.waitKey(frame_delay) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
