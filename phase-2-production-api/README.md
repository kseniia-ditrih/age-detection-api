# Фаза 2: Production API

## Live Demo
Сервис развернут на Railway: [https://age-detection-api-production-3e80.up.railway.app](https://age-detection-api-production-3e80.up.railway.app)

## Цель
Упаковать учебную модель в production-ready веб-сервис.

## Реализация
- **Backend**: FastAPI (Python)
- **Интерфейс**: HTML/CSS/JavaScript с drag-and-drop
- **Деплой**: Railway.app (бесплатный облачный хостинг)
- **Архитектура**: Монолитное приложение

## Особенности
- ✅ Полноценный REST API
- ✅ Современный веб-интерфейс
- ✅ Готовность к масштабированию
- ✅ Автоматический деплой из GitHub
- ✅ Health checks и мониторинг

## API Endpoints
- `GET /` - Веб-интерфейс
- `POST /predict` - Определение возраста по фото
- `GET /health` - Проверка работоспособности
- `GET /info` - Информация о проекте

## Запуск локально
```bash
cd phase-2-production-api
pip install -r requirements.txt
python app.py
```

## Технологии
- FastAPI, Uvicorn
- Pillow (обработка изображений)
- HTML5, CSS3, JavaScript
- Railway для деплоя