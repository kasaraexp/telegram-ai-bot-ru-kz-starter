# Telegram AI Bot Starter (aiogram 3, RU / KK) — DeepSeek, GPT-6.2, Claude, Gemini

[![Live DeepSeek API](https://img.shields.io/endpoint?url=https://rullm.org/badges/deepseek.json)](https://rullm.org/guides/telegram-bot-ai-api-gateway-cost-guide/)
[![Live Gateways](https://img.shields.io/endpoint?url=https://rullm.org/badges/gateways.json)](https://rullm.org/prices/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776ab)](requirements.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg)](LICENSE)

Готовый асинхронный **Telegram-бот с ИИ на `aiogram 3`** для аудитории **России и Казахстана** (интерфейс на русском и казахском языках):

- **Переключение моделей командой `/model`**: DeepSeek V4.1 Flash, GPT-6.2 Sol, Claude Opus 5.5, Gemini 4.
- **Автоматический Fallback на резервный AI API-шлюз**: если основной провайдер перегружен или вернул ошибку, бот прозрачно переключается на резервный `FALLBACK_API_BASE`.
- **Скользящее окно контекста** (настраиваемый `MAX_HISTORY_MESSAGES`) — защищает от квадратичного роста расхода токенов.
- **Подсчёт стоимости диалога в ₽ и ~₸** прямо в ответе команды `/usage` на основе актуального прайса.

> **Юнит-экономика Telegram-бота на 10 000 пользователей:** [rullm.org/guides/telegram-bot-ai-api-gateway-cost-guide/](https://rullm.org/guides/telegram-bot-ai-api-gateway-cost-guide/)
> **Сравнение 17 AI API-шлюзов (СБП / УПД / USDT для РК):** [rullm.org/prices/](https://rullm.org/prices/) • **Қазақша:** [`README-KK.md`](README-KK.md)

---

## Быстрый запуск за 2 минуты

```bash
git clone https://github.com/kasaraexp/telegram-ai-bot-ru-kz-starter.git
cd telegram-ai-bot-ru-kz-starter
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Укажите BOT_TOKEN и ключ вашего AI API-шлюза в .env
python3 bot.py
```

## Команды бота
- `/start` — приветствие и выбор языка (`RU` / `KK`)
- `/model` — переключение между бюджетной (`deepseek-v4-1-flash`, `gpt-6.2-sol`) и флагманской (`claude-opus-5-5`, `gemini-4`) моделями
- `/usage` — статистика потраченных токенов и ориентировочная стоимость в рублях (₽) и тенге (₸)
- `/reset` — очистить контекст диалога

## Как выбрать самый выгодный API-шлюз для бота
- **Интерактивный калькулятор бюджета токенов (₽ / ₸):** [Посчитать расход бота на 17 шлюзах](https://rullm.org/calculator/?utm_source=github&utm_medium=tg-bot)
- **Минимальная себестоимость на 10 000 юзеров (DeepSeek V4.1 / GPT-6.2 Sol от 5–7 ₽ за 1M токенов):** [Сравнение 17 шлюзов на RULLM.ORG](https://rullm.org/prices/?utm_source=github&utm_medium=tg-bot)
- **Альтернатива без кода (no-code):** [Подключение AI API в n8n с оплатой в рублях и тенге](https://rullm.org/guides/n8n-ai-api-gateway-rub-setup/?utm_source=github&utm_medium=tg-bot)
- **Бесплатный тест и стартовые бонусы без зарубежной карты:** [Гайд по бесплатным AI API (2026)](https://rullm.org/guides/free-ai-api-bonuses-2026/?utm_source=github&utm_medium=tg-bot)
- **Если бот работает от ООО или ИП (нужны УПД / ЭДО):** [Гайд по B2B AI API в РФ](https://rullm.org/guides/ai-api-b2b-ooo-ip-upd-152fz/?utm_source=github&utm_medium=tg-bot)
- **Если вы запускаете бота в Казахстане (Kaspi / USDT / Binance Pay):** [Оплата AI API из Казахстана](https://rullm.org/guides/chatgpt-claude-ai-api-kazakhstan-kaspi-ru/?utm_source=github&utm_medium=tg-bot)
