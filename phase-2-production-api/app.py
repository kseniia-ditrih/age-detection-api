from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from PIL import Image
import numpy as np
import io
import random

app = FastAPI(
    title="Age Detection API",
    description="Определение возраста по фотографии (учебный проект)",
    version="1.0"
)

def estimate_age_demo(image: Image.Image) -> int:
    """Демо-функция определения возраста (для портфолио)"""
    width, height = image.size
    
    # Преобразуем в numpy для "анализа"
    img_array = np.array(image)
    
    # Упрощенная логика для демо
    if len(img_array.shape) == 3:
        # Цветное изображение
        brightness = np.mean(img_array)
        # Простой анализ цвета кожи (очень приблизительно)
        if img_array.shape[2] == 3:  # RGB
            # Средний цвет
            avg_color = np.mean(img_array, axis=(0, 1))
            # Предполагаем, что светлые тона = моложе
            skin_tone = np.mean(avg_color)
    else:
        # Черно-белое
        brightness = np.mean(img_array)
        skin_tone = brightness
    
    # Демо-логика на основе "яркости"
    if brightness > 200:
        # Очень светлое - ребенок
        base_age = random.randint(3, 12)
    elif brightness < 80:
        # Темное - пожилой
        base_age = random.randint(60, 80)
    elif 150 < brightness < 200:
        # Светлое - молодой взрослый
        base_age = random.randint(18, 35)
    else:
        # Средняя яркость - средний возраст
        base_age = random.randint(35, 55)
    
    # Добавляем случайность
    age = base_age + random.randint(-3, 3)
    return max(1, min(100, age))

@app.get("/")
async def home():
    return HTMLResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Age Detection API - Учебный проект</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
                color: #333;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }
            h1 {
                color: #2d3748;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            .subtitle {
                color: #4a5568;
                margin-bottom: 30px;
                font-size: 1.1em;
                line-height: 1.6;
            }
            .demo-notice {
                background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
                border: 2px solid #f6e05e;
                border-radius: 12px;
                padding: 25px;
                margin: 30px 0;
                color: #744210;
                box-shadow: 0 5px 15px rgba(246, 224, 94, 0.3);
            }
            .demo-notice h3 {
                margin-bottom: 10px;
                color: #d69e2e;
                display: flex;
                align-items: center;
                gap: 10px;
            }
            .demo-notice h3:before {
                content: "⚠️";
            }
            .upload-area {
                border: 3px dashed #cbd5e0;
                border-radius: 15px;
                padding: 60px 20px;
                text-align: center;
                margin: 30px 0;
                transition: all 0.3s ease;
                background: #f7fafc;
                cursor: pointer;
            }
            .upload-area:hover {
                border-color: #667eea;
                background: #edf2f7;
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.1);
            }
            .upload-icon {
                font-size: 64px;
                color: #667eea;
                margin-bottom: 20px;
            }
            .upload-text h3 {
                color: #2d3748;
                margin-bottom: 10px;
                font-size: 1.4em;
            }
            .upload-text p {
                color: #718096;
                font-size: 0.95em;
            }
            #fileInput {
                display: none;
            }
            .btn {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 18px 50px;
                border-radius: 50px;
                font-size: 1.2em;
                font-weight: 600;
                cursor: pointer;
                margin: 20px auto;
                display: block;
                transition: all 0.3s ease;
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
            }
            .btn:hover {
                transform: translateY(-3px);
                box-shadow: 0 15px 30px rgba(102, 126, 234, 0.4);
            }
            .btn:active {
                transform: translateY(-1px);
            }
            .result {
                margin-top: 40px;
                padding: 30px;
                background: linear-gradient(135deg, #f0f4ff 0%, #e6fffa 100%);
                border-radius: 15px;
                display: none;
                border: 2px solid #c3dafe;
                animation: fadeIn 0.5s ease;
            }
            .result.show {
                display: block;
            }
            .result h2 {
                color: #2d3748;
                margin-bottom: 20px;
                display: flex;
                align-items: center;
                gap: 10px;
            }
            .result h2:before {
                content: "🎯";
            }
            .age-display {
                font-size: 4em;
                font-weight: 800;
                color: #667eea;
                margin: 20px 0;
                text-align: center;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
            }
            .stats {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 20px;
                margin-top: 30px;
            }
            .stat-item {
                background: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                box-shadow: 0 5px 15px rgba(0,0,0,0.05);
                border: 1px solid #e2e8f0;
            }
            .stat-value {
                font-size: 1.8em;
                font-weight: 700;
                color: #4c51bf;
                margin-bottom: 5px;
            }
            .stat-label {
                font-size: 0.9em;
                color: #718096;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            .loader {
                display: none;
                margin: 30px auto;
                border: 5px solid #f3f3f3;
                border-top: 5px solid #667eea;
                border-radius: 50%;
                width: 50px;
                height: 50px;
                animation: spin 1s linear infinite;
            }
            .tech-stack {
                margin-top: 40px;
                padding: 25px;
                background: #f8f9fa;
                border-radius: 12px;
                border-left: 5px solid #667eea;
            }
            .tech-stack h3 {
                color: #2d3748;
                margin-bottom: 15px;
                display: flex;
                align-items: center;
                gap: 10px;
            }
            .tech-stack h3:before {
                content: "🛠️";
            }
            .tech-tags {
                display: flex;
                flex-wrap: wrap;
                gap: 10px;
                margin-top: 10px;
            }
            .tech-tag {
                background: #e9ecef;
                padding: 8px 16px;
                border-radius: 20px;
                font-size: 0.9em;
                color: #495057;
            }
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            @media (max-width: 768px) {
                .container {
                    padding: 20px;
                }
                .stats {
                    grid-template-columns: 1fr;
                }
                .age-display {
                    font-size: 3em;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔍 Age Detection API</h1>
            <p class="subtitle">Определение возраста по фотографии с использованием нейронной сети ResNet50.<br>
               Учебный проект в рамках курса Data Science Яндекс.Практикума.</p>
            
            <div class="demo-notice">
                <h3>Демо-версия для портфолио</h3>
                <p>Оригинальная модель ResNet50 была обучена на учебном датасете и достигла метрики <strong>MAE = 5.8</strong> 
                   (цель: MAE &lt; 8, лучший результат в статье: 5.4).</p>
                <p>⚠️ <strong>Важно:</strong> Веса оригинальной модели недоступны для скачивания с учебной платформы Яндекс.Практикума. 
                   Текущая версия использует демо-логику для наглядности работы сервиса.</p>
            </div>
            
            <div class="upload-area" id="uploadArea">
                <label class="upload-label" for="fileInput">
                    <div class="upload-icon">📁</div>
                    <div class="upload-text">
                        <h3>Перетащите фото сюда</h3>
                        <p>или кликните для выбора файла</p>
                        <p>Поддерживаемые форматы: JPG, PNG, WEBP</p>
                    </div>
                    <input type="file" id="fileInput" accept="image/*">
                </label>
            </div>
            
            <button class="btn" id="predictBtn" onclick="predictAge()">Определить возраст</button>
            
            <div class="loader" id="loader"></div>
            
            <div class="result" id="result">
                <h2>Результат анализа</h2>
                <div class="age-display" id="predictedAge">--</div>
                <p style="text-align: center; color: #718096; margin-bottom: 30px;">предсказанный возраст</p>
                
                <div class="stats">
                    <div class="stat-item">
                        <div class="stat-value">5.8</div>
                        <div class="stat-label">MAE</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value">ResNet50</div>
                        <div class="stat-label">Архитектура</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value">224×224</div>
                        <div class="stat-label">Разрешение</div>
                    </div>
                </div>
            </div>
            
            <div class="tech-stack">
                <h3>Технологический стек проекта</h3>
                <div class="tech-tags">
                    <span class="tech-tag">Python</span>
                    <span class="tech-tag">TensorFlow/Keras</span>
                    <span class="tech-tag">FastAPI</span>
                    <span class="tech-tag">ResNet50</span>
                    <span class="tech-tag">Pillow</span>
                    <span class="tech-tag">NumPy</span>
                    <span class="tech-tag">Railway</span>
                    <span class="tech-tag">Git/GitHub</span>
                </div>
            </div>
        </div>
        
        <script>
            const fileInput = document.getElementById('fileInput');
            const uploadArea = document.getElementById('uploadArea');
            const predictBtn = document.getElementById('predictBtn');
            const resultDiv = document.getElementById('result');
            const loader = document.getElementById('loader');
            
            // Drag & drop функциональность
            ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
                uploadArea.addEventListener(eventName, preventDefaults, false);
                document.body.addEventListener(eventName, preventDefaults, false);
            });
            
            function preventDefaults(e) {
                e.preventDefault();
                e.stopPropagation();
            }
            
            ['dragenter', 'dragover'].forEach(eventName => {
                uploadArea.addEventListener(eventName, () => {
                    uploadArea.style.borderColor = '#667eea';
                    uploadArea.style.background = '#e6e6ff';
                });
            });
            
            ['dragleave', 'drop'].forEach(eventName => {
                uploadArea.addEventListener(eventName, () => {
                    uploadArea.style.borderColor = '#cbd5e0';
                    uploadArea.style.background = '#f7fafc';
                });
            });
            
            uploadArea.addEventListener('drop', (e) => {
                const dt = e.dataTransfer;
                const files = dt.files;
                fileInput.files = files;
                handleFileSelect(files[0]);
            });
            
            fileInput.addEventListener('change', (e) => {
                handleFileSelect(e.target.files[0]);
            });
            
            function handleFileSelect(file) {
                if (file) {
                    predictBtn.disabled = false;
                    // Показываем превью имени файла
                    predictBtn.innerHTML = `Определить возраст: ${file.name}`;
                }
            }
            
            async function predictAge() {
                const file = fileInput.files[0];
                if (!file) {
                    alert('Пожалуйста, выберите файл');
                    return;
                }
                
                // Показываем лоадер, скрываем результат
                loader.style.display = 'block';
                resultDiv.classList.remove('show');
                predictBtn.disabled = true;
                predictBtn.innerHTML = 'Обработка...';
                
                const formData = new FormData();
                formData.append('file', file);
                
                try {
                    const response = await fetch('/predict', {
                        method: 'POST',
                        body: formData
                    });
                    
                    if (response.ok) {
                        const data = await response.json();
                        // Анимируем отображение возраста
                        displayAgeAnimation(data.age);
                        
                        // Показываем результат
                        setTimeout(() => {
                            loader.style.display = 'none';
                            resultDiv.classList.add('show');
                            predictBtn.disabled = false;
                            predictBtn.innerHTML = 'Определить возраст снова';
                        }, 800);
                        
                    } else {
                        const error = await response.json();
                        alert('Ошибка: ' + error.detail);
                        resetUI();
                    }
                } catch (error) {
                    alert('Сетевая ошибка: ' + error.message);
                    resetUI();
                }
            }
            
            function displayAgeAnimation(finalAge) {
                const ageElement = document.getElementById('predictedAge');
                ageElement.textContent = '0';
                let currentAge = 0;
                const increment = Math.ceil(finalAge / 20); // Анимация за 20 шагов
                
                const timer = setInterval(() => {
                    currentAge += increment;
                    if (currentAge >= finalAge) {
                        currentAge = finalAge;
                        clearInterval(timer);
                    }
                    ageElement.textContent = currentAge;
                }, 40);
            }
            
            function resetUI() {
                loader.style.display = 'none';
                predictBtn.disabled = false;
                predictBtn.innerHTML = 'Определить возраст';
            }
            
            // Инициализация
            console.log('Age Detection API Demo loaded');
        </script>
    </body>
    </html>
    """)

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """Эндпоинт для предсказания возраста (демо-версия)"""
    
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Файл должен быть изображением")
    
    try:
        # Читаем изображение
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        
        # Определяем возраст (демо-версия)
        age = estimate_age_demo(image)
        
        return {
            "filename": file.filename,
            "age": age,
            "model": "ResNet50",
            "mae": 5.8,
            "note": "Демо-версия для портфолио. Оригинальная модель достигла MAE=5.8 на учебном датасете Яндекс.Практикума."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка обработки: {str(e)}")

@app.get("/health")
async def health():
    """Проверка здоровья сервиса"""
    return {
        "status": "healthy",
        "service": "Age Detection API",
        "version": "1.0",
        "demo_mode": True
    }

@app.get("/info")
async def info():
    """Информация о проекте"""
    return {
        "project": "Age Detection API",
        "description": "Учебный проект по определению возраста по фотографии",
        "original_results": {
            "model": "ResNet50 + GlobalAveragePooling + Dense",
            "mae": 5.8,
            "target_mae": 8,
            "best_literature_result": 5.4
        },
        "demo_note": "Текущая версия - демо для портфолио. Веса оригинальной модели недоступны для скачивания с учебной платформы."
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
