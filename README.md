# Smash & Grill — Дипломний проєкт QA Automation (UI + REST API + SQLite DB)

Повний цикл ручного та автоматизованого тестування вебзастосунку крафтової бургерної з доставкою їжі **«Smash & Grill»** (виконано в межах дипломної роботи на курсі **QA Automation, IT STEP**).

🔗 **Онлайн-звіт Allure (GitHub Pages):** [https://nazariy0910.github.io/Diplom_QA_ITStep/](https://nazariy0910.github.io/Diplom_QA_ITStep/)

---

## 1. Що тестується (5 єдиних модулів продукту)
1. **М1. Шапка, навігація, тема та адаптивність:** якірне меню, лічильник кошика, тема `Light / Dark` (`localStorage`), мобільне бургер-меню та адаптивність (`1440×900`, `768×1024`, `375×812`).
2. **М2. Каталог меню, пошук та фільтрація:** 8 страв, категорії, фільтр «🌶️ Тільки гострі», живий пошук, сортування за ціною та модальне вікно страви.
3. **М3. Конструктор крафт-бургера:** вибір булки, котлети, топінгів і соусу з динамічним розрахунком ваги (г), калорійності (ккал) і ціни (₴).
4. **М4. Кошик, промокоди, доставка та форма:** кнопки `+ / −`, поріг безкоштовної доставки (`595 ₴` → `80 ₴`, `600 ₴` → `0 ₴`), промокоди (`BURGER20` на `-20%`, `FREEDEL`), самовивіз і модалка `#checkoutModal`.
5. **М5. Трекінг замовлення, REST API та БД SQLite:** трекінг за номером в UI, ендпоінти FastAPI (`GET /api/health`, `GET /api/menu`, `POST/GET/PATCH/DELETE /api/orders`) та таблиці `menu_items` і `orders` у `smashgrill.db`. *(Примітка: `PATCH`/`DELETE` у навчальній версії працюють без авторизації — це зафіксовано в Тест-плані та Звіті).*

---

## 2. Технологічний стек
* **Мова та фреймворк:** Python 3.11 / 3.14, PyTest
* **UI-автоматизація:** Selenium WebDriver 4 + патерн **Page Object Model (POM)**
* **API-тестування:** `requests` + **Postman** (`postman/SmashGrill_API.postman_collection.json`)
* **Тестування БД:** `sqlite3` (прямі SQL-перевірки `SELECT`, `INSERT`, `UPDATE`, `DELETE`)
* **Звітність та CI/CD:** Allure Report (`allure-pytest`) + GitHub Actions + GitHub Pages

---

## 3. Структура проєкту

```text
Diplom_QA_ITStep/
├── .github/workflows/ci.yml                     # CI/CD пайплайн (PyTest + Allure на GitHub Pages)
├── docs/
│   ├── 01_TEST_PLAN.md                          # 1. Тест-план (5 модулів, техніки, ризики R-01..R-05)
│   ├── 02_CHECKLIST.md                          # 2. Чек-лист (39 пунктів: 35 Passed, 4 Failed)
│   ├── 03_TEST_CASES.md                         # 3. Тест-кейси (26 детальних кейсів у Markdown)
│   ├── SmashGrill_Test_Cases.xlsx               # 3. Тест-кейси в Excel (26 кейсів + Summary)
│   ├── test_cases_qase.csv                      # 3. CSV для імпорту в Qase.io
│   ├── 04_BUG_REPORTS.md                        # 4. Баг-репорти (6 дефектів зі скріншотами)
│   ├── 05_FINAL_REPORT.md                       # 8. Підсумковий звіт для захисту
│   └── screenshots/                             # Реальні скріншоти для всіх 6 багів (BUG-01..06)
├── postman/
│   └── SmashGrill_API.postman_collection.json   # 6. Postman-колекція (10 запитів)
├── pages/
│   ├── base_page.py                             # Базовий клас Page Object (WebDriverWait)
│   └── main_page.py                             # Локатори та методи сторінки «Smash & Grill»
├── tests/
│   ├── db/test_db.py                            # 6 тестів Бази даних SQLite
│   ├── api/
│   │   ├── test_api.py                          # 6 тестів REST API + БД
│   │   └── test_known_defects.py                # 4 xfail(strict=True) тести на відомий BUG-04
│   └── ui/test_ui.py                            # 6 UI-функцій (10 прогонів із parametrize)
├── backend/
│   ├── database.py                              # Робота з SQLite (smashgrill.db)
│   └── app.py                                   # FastAPI сервер + роздача фронтенду
├── site/                                        # Вебсайт «Smash & Grill» (HTML/CSS/JS)
├── conftest.py                                  # Фікстури (автозапуск FastAPI, Chrome, скріншоти Allure)
├── pytest.ini                                   # Конфігурація PyTest + Allure
└── requirements.txt                             # Залежності Python
```

---

## 4. Як запустити локально

1. **Встановити залежності:**
   ```powershell
   pip install -r requirements.txt
   ```
2. **Запустити всі тести (22 зелені прогони + 4 `xfail` на відомий дефект `BUG-04`):**
   ```powershell
   python -m pytest
   ```
   *(У headless-режимі без вікна браузера: `$env:HEADLESS="1"; python -m pytest`)*
3. **Запустити сайт і Swagger API вручну:**
   ```powershell
   python -m uvicorn backend.app:app --reload
   ```
   * Сайт: `http://127.0.0.1:8000`
   * Swagger API: `http://127.0.0.1:8000/docs`

---

## 5. Знайдені баги (6 дефектів зі скріншотами)
Повний опис із кроками відтворення та скріншотами — у [docs/04_BUG_REPORTS.md](docs/04_BUG_REPORTS.md):
* **BUG-04** *(Critical / High)* — REST API `POST /api/orders` приймає від’ємну ціну (`total_price: -500`) і порожні поля
* **BUG-02** *(Major / High)* — Поле телефону приймає номери довжиною `24` цифри
* **BUG-01** *(Minor / Medium)* — Перенос тексту кнопки кошика `.cart-pill` у мобільній шапці (`375×812`)
* **BUG-03** *(Minor / Medium)* — Поле імені приймає цифри та спецсимволи (`12345@@@`)
* **BUG-05** *(Minor / Low)* — Стиснення поля вводу у блоці трекінгу на ширині `375×812`
* **BUG-06** *(Minor / Low)* — У назві кастомного бургера в кошику не перелічені додані топінги
