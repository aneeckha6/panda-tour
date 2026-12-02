import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

TEXTS = {
    "start": (
        "🐼 Добро пожаловать в *Panda Tour*!\n"
        "Поможем подобрать тур, поймать горящее предложение и оформить поездку.\n\n"
        "Выберите нужный раздел кнопками ниже или через меню:"
    ),
    "tours": (
        "🌍 *Подбор туров — Panda Tour*\n\n"
        "• *Пляжный отдых:* Турция, Египет, Испания, Кипр\n"
        "• *Экзотика и острова:* Бали, Таиланд, Мальдивы\n"
        "• *Экскурсии и поездки:* города Европы и комбинированные маршруты\n\n"
        "Напишите в чат:\n"
        "1. Желаемое направление или формат отдыха\n"
        "2. Примерные даты и длительность\n"
        "3. Сколько человек едет и комфорт-бюджет"
    ),
    "hot": (
        "🔥 *Горящие предложения — Panda Tour*\n\n"
        "Горящие туры появляются под ближайшие вылеты со скидками на перелёт и отель.\n"
        "• *Египет (Шарм-эль-Шейх / Хургада)* — море, all inclusive, быстрый вылет\n"
        "• *Турция (Анталья / Кемер / Белек)* — курортные отели и семейный отдых\n"
        "• *Европа / Средиземноморье* — короткие поездки и выгодные спецтарифы\n\n"
        "Напишите желаемые даты — проверим актуальные горящие места."
    ),
    "destinations": (
        "🏝 *Популярные направления*\n\n"
        "• *Турция* — всё включено, развитая инфраструктура, отели для пар и семей\n"
        "• *Египет* — тёплое Красное море, коралловые рифы и отдых в любое время года\n"
        "• *Бали* — океан, сёрфинг, рисовые террасы и атмосферные резорты\n"
        "• *Таиланд* — острова, пляжи, ночная жизнь и насыщенные экскурсии\n"
        "• *Испания* — побережье, архитектура, гастрономия и солнечный отдых"
    ),
    "booking": (
        "📅 *Оформление бронирования*\n\n"
        "Чтобы забронировать тур или зафиксировать цену, отправьте одним сообщением:\n"
        "1. Страну, курорт или название отеля\n"
        "2. Даты вылета и количество ночей\n"
        "3. Количество взрослых и детей (с возрастом детей)\n"
        "4. Ваше имя и удобный способ связи (телефон или @username)"
    ),
    "consultation": (
        "💬 *Консультация по датам и ценам*\n\n"
        "Подскажем:\n"
        "• Когда лучше ехать в выбранную страну по погоде и сезону\n"
        "• Какие есть варианты по бюджету и типу питания (BB, HB, All Inclusive)\n"
        "• Нужна ли виза и какие документы понадобятся для поездки\n\n"
        "Просто напишите ваш вопрос сюда."
    ),
    "manager": (
        "👩‍💼 *Связь с менеджером Panda Tour*\n\n"
        "Оставьте здесь ваш запрос, желаемые даты и контакт для связи — менеджер "
        "подключит подходящие варианты и ответит на вопросы.\n"
        "*(При необходимости сюда можно вписать прямой @username менеджера или телефон)*"
    ),
}


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🌍 Подбор туров", callback_data="tours"),
                InlineKeyboardButton("🔥 Горящие туры", callback_data="hot"),
            ],
            [
                InlineKeyboardButton("🏝 Направления", callback_data="destinations"),
                InlineKeyboardButton("📅 Бронирование", callback_data="booking"),
            ],
            [
                InlineKeyboardButton("💬 Консультация", callback_data="consultation"),
                InlineKeyboardButton("👩‍💼 Менеджер", callback_data="manager"),
            ],
        ]
    )


async def send_section(update: Update, section: str) -> None:
    text = TEXTS.get(section, TEXTS["start"])
    if update.callback_query:
        query = update.callback_query
        await query.answer()
        await query.message.reply_text(
            text,
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard(),
        )
    elif update.message:
        await update.message.reply_text(
            text,
            parse_mode="Markdown",
            reply_markup=main_menu_keyboard(),
        )


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "start")


async def tours_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "tours")


async def hot_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "hot")


async def destinations_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "destinations")


async def booking_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "booking")


async def consultation_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "consultation")


async def manager_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_section(update, "manager")


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query and query.data:
        await send_section(update, query.data)


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Не задана переменная окружения BOT_TOKEN")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("tours", tours_cmd))
    app.add_handler(CommandHandler("hot", hot_cmd))
    app.add_handler(CommandHandler("destinations", destinations_cmd))
    app.add_handler(CommandHandler("booking", booking_cmd))
    app.add_handler(CommandHandler("consultation", consultation_cmd))
    app.add_handler(CommandHandler("manager", manager_cmd))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.run_polling()


if __name__ == "__main__":
    main()