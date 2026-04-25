import os
from datetime import datetime, timedelta

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = os.getenv("TOKEN")
ADMIN_ID = 8604928266
SOPORTE_USERNAME = "V00lkkk"

bot_activo = True
ultimo_mensaje = {}

MENSAJE_AUTOMATICO = (
    "👋 Hola, he recibido tu mensaje.\n\n"
    "Ahora mismo estoy ocupado, pero te responderé lo antes posible."
)

PRODUCTOS = {
    "shopify": {
        "nombre": "🛒 +20 Plantillas Shopify",
        "descripcion": (
            "🛒 **+20 Plantillas Shopify**\n\n"
            "Pack listo para usar.\n\n"
            "✅ Diseños preparados para tiendas online\n\n"
            "✅ Base profesional para empezar o mejorar\n\n"
            "✅ Ahorra tiempo y empieza más rápido\n\n"
            "━━━━━━━━━━━━━━━\n\n"
            "📩 Escríbeme y te explico cómo conseguirlas."
        ),
        "imagen": "https://i.ibb.co/xtWS5G12/5cf3b080-2c51-448b-92ea-09bc041b1a69.png",
    },
    "facturas": {
        "nombre": "🧾 +100 Facturas Personalizables",
        "descripcion": (
            "🧾 **+100 Facturas Personalizables**\n\n"
            "Pack profesional editable.\n\n"
            "✅ Formato limpio y profesional\n\n"
            "✅ Totalmente editables\n\n"
            "✅ Perfectas para pedidos y clientes\n\n"
            "━━━━━━━━━━━━━━━\n\n"
            "📩 Escríbeme y te paso toda la info."
        ),
        "imagen": "https://i.ibb.co/0R6FP8CD/e95cf98f-f83e-4f38-9c65-b5a7e095e522.png",
    },
    "proveedores": {
        "nombre": "📦 +35 Proveedores Premium",
        "descripcion": (
            "📦 **+35 Proveedores Premium**\n\n"
            "Listado listo para usar.\n\n"
            "✅ Proveedores organizados\n\n"
            "✅ Ideal para ampliar catálogo\n\n"
            "✅ Ahorra tiempo buscando productos\n\n"
            "━━━━━━━━━━━━━━━\n\n"
            "📩 Escríbeme y te explico cómo acceder."
        ),
        "imagen": "https://i.ibb.co/jPRr84DL/Save-Clip-App-658825764-17940477840175710-8580042811768059511-n.jpg",
    },
}


def menu_principal():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛍 Ver productos", callback_data="productos")],
        [InlineKeyboardButton("📩 Otro producto / consulta", callback_data="otro_producto")],
        [InlineKeyboardButton("❓ Preguntas frecuentes", callback_data="faq")],
        [InlineKeyboardButton("💬 Contactar", url=f"https://t.me/{SOPORTE_USERNAME}")],
    ])


def menu_productos():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Plantillas Shopify", callback_data="producto_shopify")],
        [InlineKeyboardButton("🧾 Facturas", callback_data="producto_facturas")],
        [InlineKeyboardButton("📦 Proveedores", callback_data="producto_proveedores")],
        [InlineKeyboardButton("⬅️ Volver", callback_data="inicio")],
    ])


def menu_producto():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 Contactar ahora", url=f"https://t.me/{SOPORTE_USERNAME}")],
        [InlineKeyboardButton("⬅️ Volver", callback_data="productos")],
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 **NX Store**\n\n"
        "Recursos digitales listos para usar:\n\n"
        "🛒 Plantillas Shopify\n\n"
        "🧾 Facturas personalizables\n\n"
        "📦 Proveedores premium\n\n"
        "━━━━━━━━━━━━━━━\n\n"
        "🚀 **Elige una opción:**",
        reply_markup=menu_principal(),
        parse_mode="Markdown",
    )


async def productos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛍 **Elige el producto:**",
        reply_markup=menu_productos(),
        parse_mode="Markdown",
    )


async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    if query is None:
        return

    await query.answer()
    data = query.data

    if data == "inicio":
        await query.message.reply_text(
            "👋 **Menú principal**",
            reply_markup=menu_principal(),
            parse_mode="Markdown",
        )

    elif data == "productos":
        await query.message.reply_text(
            "🛍 **Elige el producto:**",
            reply_markup=menu_productos(),
            parse_mode="Markdown",
        )

    elif data == "otro_producto":
        await query.message.reply_text(
            "📩 **Consulta personalizada**\n\n"
            "¿Buscas otro producto o tienes dudas?\n\n"
            "━━━━━━━━━━━━━━━\n\n"
            "💬 Escríbeme directamente:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("💬 Escribir ahora", url=f"https://t.me/{SOPORTE_USERNAME}")],
                [InlineKeyboardButton("⬅️ Volver", callback_data="inicio")],
            ]),
            parse_mode="Markdown",
        )

    elif data == "faq":
        await query.message.reply_text(
            "❓ **Preguntas frecuentes**\n\n"
            "📌 ¿Son digitales?\nSí.\n\n"
            "📌 ¿Cómo recibo el producto?\nTras confirmar la compra.\n\n"
            "📌 ¿Se pueden editar?\nSí, las facturas son personalizables y editables.\n\n"
            "━━━━━━━━━━━━━━━\n\n"
            f"💬 @{SOPORTE_USERNAME}",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("💬 Contactar", url=f"https://t.me/{SOPORTE_USERNAME}")],
                [InlineKeyboardButton("⬅️ Volver", callback_data="inicio")],
            ]),
            parse_mode="Markdown",
        )

    elif data.startswith("producto_"):
        producto_id = data.replace("producto_", "")
        producto = PRODUCTOS.get(producto_id)

        if producto:
            await query.message.reply_photo(
                photo=producto["imagen"],
                caption=producto["descripcion"],
                reply_markup=menu_producto(),
                parse_mode="Markdown",
            )


async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message is None or update.effective_user is None:
        return

    if update.message.text and update.message.text.startswith("/"):
        return

    user_id = update.effective_user.id

    if user_id == ADMIN_ID:
        return

    ahora = datetime.now()

    if user_id not in ultimo_mensaje or ahora - ultimo_mensaje[user_id] > timedelta(hours=24):
        await update.message.reply_text(MENSAJE_AUTOMATICO)
        ultimo_mensaje[user_id] = ahora


def main():
    if not TOKEN:
        print("ERROR: falta la variable TOKEN en Render.")
        return

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("productos", productos))

    app.add_handler(CallbackQueryHandler(botones))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

    print("Bot NX Store PRO encendido...")
    app.run_polling()


if __name__ == "__main__":
    main()