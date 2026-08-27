# -*- coding: utf-8 -*-
"""
Ixlos International School — O'qituvchilar bot
Fan tanlansa -> shu fandagi ustozlar ro'yxati -> ustozni bossa -> to'liq profil
"""

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ============================================================
# SOZLAMALAR — token Railway'dagi "Variables" bo'limidan olinadi
# (BOT_TOKEN nomli o'zgaruvchi). Agar shu joyda ishlatmoqchi
# bo'lsangiz, pastdagi "SIZNING_TOKEN" o'rniga tokenni yozing.
# ============================================================
BOT_TOKEN = os.environ.get("BOT_TOKEN", "SIZNING_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ============================================================
# MA'LUMOTLAR BAZASI (hozircha kod ichida)
# Yangi fan qo'shish uchun FANLAR ga, yangi ustoz qo'shish
# uchun USTOZLAR ga qator qo'shing.
# ============================================================

FANLAR = {
    "ingliz_tili": "🇬🇧 Ingliz tili / IELTS / SAT",
    "matematika": "📐 Matematika",
    "fizika": "⚛️ Fizika",
    # yangi fan qo'shish: "kalit": "Ko'rinadigan nomi"
}

USTOZLAR = {
    "ingliz_tili": [
        {
            "id": "salomat",
            "ism": "Mr. Salomat",
            "fan_toliq": "Ingliz tili / IELTS / SAT ustozi",
            "ozi_natija": "IELTS – 8.5, SAT – 1510",
            "oquvchilar_natija": "6.0 dan 8.0 gacha",
            "muddat": "6–12 oy (boshlang'ich darajaga qarab)",
            "izoh": (
                "Agar siz ushbu ustozda o'qisangiz, sizning boshlang'ich "
                "darajangizga qarab, yuqoridagi natijalarga ko'rsatilgan "
                "muddat ichida erishishingiz mumkin."
            ),
        },
        # yana ustoz qo'shish uchun shu formatda pastiga qo'shing
    ],
    "matematika": [
        # {
        #     "id": "aziz",
        #     "ism": "Mr. Aziz",
        #     "fan_toliq": "Matematika / SAT Math ustozi",
        #     "ozi_natija": "SAT Math – 800",
        #     "oquvchilar_natija": "650 dan 780 gacha",
        #     "muddat": "4–8 oy",
        #     "izoh": "...",
        # },
    ],
    "fizika": [],
}


def ustozni_topish(ustoz_id: str):
    """id bo'yicha ustozni va uning fanini topadi."""
    for fan_key, royxat in USTOZLAR.items():
        for u in royxat:
            if u["id"] == ustoz_id:
                return fan_key, u
    return None, None


# ============================================================
# HANDLERLAR
# ============================================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    matn = (
        "Assalomu alaykum! 👋\n\n"
        "Ixlos International School ustozlari haqida ma'lumot olish uchun "
        "quyidan fanni tanlang:"
    )
    tugmalar = [
        [InlineKeyboardButton(nom, callback_data=f"fan:{kalit}")]
        for kalit, nom in FANLAR.items()
    ]
    await update.message.reply_text(matn, reply_markup=InlineKeyboardMarkup(tugmalar))


async def fan_tanlandi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    fan_key = query.data.split(":", 1)[1]
    royxat = USTOZLAR.get(fan_key, [])
    fan_nomi = FANLAR.get(fan_key, fan_key)

    if not royxat:
        await query.edit_message_text(
            f"{fan_nomi} bo'yicha hozircha ustozlar ro'yxati kiritilmagan.\n\n"
            "⬅️ Orqaga qaytish uchun /start bosing."
        )
        return

    tugmalar = [
        [InlineKeyboardButton(u["ism"], callback_data=f"ustoz:{u['id']}")]
        for u in royxat
    ]
    tugmalar.append([InlineKeyboardButton("⬅️ Fanlarga qaytish", callback_data="orqaga:fanlar")])

    await query.edit_message_text(
        f"{fan_nomi}\n\nUstozni tanlang:",
        reply_markup=InlineKeyboardMarkup(tugmalar),
    )


async def ustoz_tanlandi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    ustoz_id = query.data.split(":", 1)[1]
    fan_key, u = ustozni_topish(ustoz_id)

    if not u:
        await query.edit_message_text("Ma'lumot topilmadi. /start bosing.")
        return

    matn = (
        f"👨‍🏫 <b>{u['ism']}</b>\n"
        f"📚 {u['fan_toliq']}\n\n"
        f"🏆 Ustozning shaxsiy natijasi: <b>{u['ozi_natija']}</b>\n"
        f"📊 O'quvchilarining natijasi: <b>{u['oquvchilar_natija']}</b>\n"
        f"⏳ Taxminiy muddat: <b>{u['muddat']}</b>\n\n"
        f"ℹ️ {u['izoh']}"
    )

    tugmalar = [
        [InlineKeyboardButton("⬅️ Ustozlar ro'yxatiga qaytish", callback_data=f"fan:{fan_key}")],
        [InlineKeyboardButton("🏠 Bosh menyu", callback_data="orqaga:fanlar")],
    ]

    await query.edit_message_text(
        matn, reply_markup=InlineKeyboardMarkup(tugmalar), parse_mode="HTML"
    )


async def orqaga_fanlar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    tugmalar = [
        [InlineKeyboardButton(nom, callback_data=f"fan:{kalit}")]
        for kalit, nom in FANLAR.items()
    ]
    await query.edit_message_text(
        "Fanni tanlang:", reply_markup=InlineKeyboardMarkup(tugmalar)
    )


def main():
    if BOT_TOKEN == "SIZNING_TOKEN":
        print("❌ BOT_TOKEN topilmadi. Railway'da 'Variables' bo'limiga BOT_TOKEN qo'shing.")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(fan_tanlandi, pattern="^fan:"))
    app.add_handler(CallbackQueryHandler(ustoz_tanlandi, pattern="^ustoz:"))
    app.add_handler(CallbackQueryHandler(orqaga_fanlar, pattern="^orqaga:fanlar$"))

    print("✅ Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
