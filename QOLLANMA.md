# Ixlos School — Ustozlar boti: ishga tushirish qo'llanmasi

## 1-qadam: Bot yaratish (@BotFather orqali)

1. Telegram'da **@BotFather** ni toping va oching.
2. `/newbot` buyrug'ini yuboring.
3. Bot uchun ism bering (masalan: `Ixlos School Ustozlari`).
4. Bot uchun username bering — oxiri `bot` bilan tugashi shart
   (masalan: `ixlos_ustozlar_bot`).
5. BotFather sizga bir qator token yuboradi, masalan:
   `123456789:AAExampleTokenHereXXXXXXXXXXXXXXXXXXX`
   — shu tokenni saqlab qo'ying, hech kimga bermang.

## 2-qadam: Tokenni botga qo'yish

`bot.py` faylini oching va shu qatorni toping:

```python
BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ_BU_YERGA"
```

O'rniga BotFather bergan tokenni qo'ying:

```python
BOT_TOKEN = "123456789:AAExampleTokenHereXXXXXXXXXXXXXXXXXXX"
```

## 3-qadam: Kompyuteringizga o'rnatish

Terminalda (kompyuteringizda Python 3.9+ o'rnatilgan bo'lishi kerak):

```bash
cd ixlos_bot
pip install -r requirements.txt
```

## 4-qadam: Botni ishga tushirish

```bash
python bot.py
```

Agar hammasi to'g'ri bo'lsa, terminalda `✅ Bot ishga tushdi...` deb chiqadi.
Endi Telegram'da o'z botingizni topib, `/start` bosing.

Botni to'xtatish uchun terminalda `Ctrl + C` bosing.

---

## Hamma uchun doim ishlab turishi uchun (server)

Kompyuteringiz o'chirilganda ham bot ishlashi uchun uni serverga
joylashtirish kerak. Eng oson va bepul variantlar:

- **Railway.app** yoki **Render.com** — GitHub'ga kodni yuklab,
  shu saytlarga ulaysiz, ular avtomatik ishga tushiradi (bepul tarif bor).
- **VPS (masalan Timeweb, Contabo)** — arzon, lekin biroz texnik bilim kerak.

Agar xohlasangiz, shu variantlardan birini tanlab, qadam-baqadam
joylashtirishda yordam beraman — qaysi birini tanlaysiz, ayting.

---

## Ma'lumotlarni yangilash (yangi ustoz/fan qo'shish)

`bot.py` faylida yuqorida ikkita bo'lim bor:

### Yangi fan qo'shish — `FANLAR` lug'atiga:

```python
FANLAR = {
    "ingliz_tili": "🇬🇧 Ingliz tili / IELTS / SAT",
    "kimyo": "🧪 Kimyo",   # <-- yangi qator
}
```

### Yangi ustoz qo'shish — `USTOZLAR` lug'atiga, tegishli fan ostiga:

```python
"matematika": [
    {
        "id": "aziz",                       # unikal, lotincha, bo'sh joysiz
        "ism": "Mr. Aziz",
        "fan_toliq": "Matematika / SAT Math ustozi",
        "ozi_natija": "SAT Math – 800",
        "oquvchilar_natija": "650 dan 780 gacha",
        "muddat": "4–8 oy",
        "izoh": "Qo'shimcha izoh matni.",
    },
],
```

Har safar `bot.py` faylini o'zgartirgandan keyin, botni qayta ishga
tushirish kerak (Ctrl+C, keyin qayta `python bot.py`).

Menga "shu ustozni qo'sh" deb yozsangiz, faylni men o'zgartirib beraman.
