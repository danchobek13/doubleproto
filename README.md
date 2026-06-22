# Double · Pre-construction Site Intelligence

MVP. Вводишь координаты участка → получаешь отчёт по грунту, климату, промерзанию и рекомендации по фундаменту. Для ИЖС в Казахстане.

## Что делает

- Принимает координаты (lat, lon).
- Климат за 365 дней (Open-Meteo Archive).
- Рельеф (Open-Meteo Elevation) и адрес (OpenStreetMap Nominatim).
- Состав грунта 0–30 см (SoilGrids v2.0).
- Нормативная глубина промерзания по СНиП 2.02.01-83.
- Снеговая зона и нагрузка (СП РК).
- Markdown / JSON отчёт с рекомендациями и обоснованием.

## Формулы и источники

- Глубина промерзания: d_f = d_0 · √M_t (СНиП 2.02.01-83 п. 2.27).
- Коэффициенты d_0 по типу грунта.
- Снеговые зоны РК I–VI — укрупнённая классификация.

## Запуск (CLI)

    pip install -r requirements.txt
    python3 double_site_report.py 51.1605 71.4704          # markdown
    python3 double_site_report.py 51.1605 71.4704 --json   # JSON

Ядро работает на stdlib — для CLI зависимости не обязательны (нужны только для веб-интерфейса).

## Веб (Streamlit)

    pip install -r requirements.txt
    streamlit run app.py

Деплой: share.streamlit.io → Sign in with GitHub → repo danchobek13/doubleproto, branch main, main file app.py.

## Файлы

- `double_site_report.py` — ядро: сбор данных и расчёты (stdlib only).
- `app.py` — веб-интерфейс Streamlit.
- `requirements.txt` — зависимости для веб (streamlit, pandas).

## Дисклеймер

MVP. Расчёты предварительные. Финальные параметры фундамента — после инженерно-геологических изысканий на участке.
