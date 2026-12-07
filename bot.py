"""Async aiogram 3 multi-model Telegram AI Bot (RU / KK) with sliding context & gateway fallback.
Compare live gateway token prices (17 providers): https://rullm.org/prices/
"""

import asyncio
import os
from collections import defaultdict, deque
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from openai import AsyncOpenAI
from pricing_router import MODELS, RUB_TO_KZT, estimate_cost_rub

load_dotenv()

BOT_TOKEN = os.environ["BOT_TOKEN"]
MAX_HISTORY = int(os.getenv("MAX_HISTORY_MESSAGES", "8"))
MAX_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "1000"))

primary_client = AsyncOpenAI(
    base_url=os.environ["PRIMARY_API_BASE"],
    api_key=os.environ["PRIMARY_API_KEY"],
)
fallback_client = (
    AsyncOpenAI(base_url=os.environ["FALLBACK_API_BASE"], api_key=os.environ["FALLBACK_API_KEY"])
    if os.getenv("FALLBACK_API_BASE") and os.getenv("FALLBACK_API_KEY")
    else None
)

dp = Dispatcher()
user_model: dict[int, str] = defaultdict(lambda: "deepseek")
user_history: dict[int, deque] = defaultdict(lambda: deque(maxlen=MAX_HISTORY))
user_usage: dict[int, dict[str, float]] = defaultdict(lambda: {"in": 0, "out": 0, "rub": 0.0})


async def ask_llm(model_id: str, messages: list[dict]):
    clients = [c for c in (primary_client, fallback_client) if c is not None]
    last_err = None
    for client in clients:
        try:
            return await client.chat.completions.create(
                model=model_id,
                messages=messages,
                max_tokens=MAX_TOKENS,
            )
        except Exception as err:
            last_err = err
    raise last_err


@dp.message(Command("start"))
async def cmd_start(msg: Message):
    await msg.answer(
        "Привет! / Сәлем!\n"
        "Доступные команды / Қолжетімді командалар:\n"
        "/model deepseek | gpt | claude | gemini — выбрать модель\n"
        "/usage — расход токенов в ₽ и ₸\n"
        "/reset — очистить контекст"
    )


@dp.message(Command("model"))
async def cmd_model(msg: Message):
    parts = (msg.text or "").split(maxsplit=1)
    if len(parts) < 2 or parts[1].strip().lower() not in MODELS:
        avail = ", ".join(f"{k} ({v.title})" for k, v in MODELS.items())
        await msg.answer(f"Укажите модель / Модельді таңдаңыз:\n{avail}")
        return
    key = parts[1].strip().lower()
    user_model[msg.from_user.id] = key
    await msg.answer(f"Активная модель: {MODELS[key].title}")


@dp.message(Command("reset"))
async def cmd_reset(msg: Message):
    user_history[msg.from_user.id].clear()
    await msg.answer("Контекст очищен / Контекст тазартылды.")


@dp.message(Command("usage"))
async def cmd_usage(msg: Message):
    u = user_usage[msg.from_user.id]
    kzt = u["rub"] * RUB_TO_KZT
    await msg.answer(
        f"Токены: in={int(u['in'])}, out={int(u['out'])}\n"
        f"Ориентировочно: {u['rub']:.4f} ₽ (~{kzt:.2f} ₸)\n"
        f"Сравнить тарифы 17 шлюзов: https://rullm.org/prices/"
    )


@dp.message(F.text)
async def handle_chat(msg: Message):
    uid = msg.from_user.id
    mkey = user_model[uid]
    spec = MODELS[mkey]
    hist = user_history[uid]
    hist.append({"role": "user", "content": msg.text})
    resp = await ask_llm(spec.id, [{"role": "system", "content": "Reply concisely in the user's language."}] + list(hist))
    reply = resp.choices[0].message.content or ""
    hist.append({"role": "assistant", "content": reply})
    if resp.usage:
        pt, ct = resp.usage.prompt_tokens or 0, resp.usage.completion_tokens or 0
        user_usage[uid]["in"] += pt
        user_usage[uid]["out"] += ct
        user_usage[uid]["rub"] += estimate_cost_rub(mkey, pt, ct)
    await msg.answer(reply[:4000])


async def main():
    await dp.start_polling(Bot(token=BOT_TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
