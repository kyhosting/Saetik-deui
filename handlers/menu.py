from pyrogram import Client, filters
from pyrogram.types import Message

from config import is_owner
from core.error_handler import handle_errors
from utils.keyboards import get_menu_keyboard
from utils.messages import Messages


@handle_errors
async def show_menu(client: Client, message: Message):
    user_id = message.from_user.id
    keyboard = get_menu_keyboard(user_id)
    text = Messages.get_menu_message()

    await message.reply_text(
        text,
        reply_markup=keyboard
    )


@handle_errors
async def show_status(client: Client, message: Message):
    from core.database import db
    from handlers.start import format_remaining_time, get_user_display_name

    user = message.from_user
    user_id = user.id

    db_user = await db.get_user(user_id)

    if is_owner(user_id):
        role = "OWNER"
        limit_remaining = "∞"
        expired_at = "—"
    elif db_user:
        role = db_user.get("role", "reguler").upper()
        daily_limit = db_user.get("daily_limit", 10)
        daily_used = db_user.get("daily_used", 0)
        limit_remaining = max(0, daily_limit - daily_used)
        expired_at = format_remaining_time(db_user.get("expired_at"))
    else:
        role = "REGULER"
        limit_remaining = 10
        expired_at = "—"

    total_ops = db_user.get("operation_count", 0) if db_user else 0

    status_text = f"""```
📊 STATUS AKUN
───────────────────────────────────────
• NAMA          : {get_user_display_name(user)}
• ID            : {user_id}
• ROLE          : {role}
• MASA AKTIF    : {expired_at}
• LIMIT HARIAN  : {limit_remaining}
• TOTAL OPERASI : {total_ops}
───────────────────────────────────────
```"""

    await message.reply_text(status_text)


def register_menu_handlers(app: Client):
    app.on_message(filters.regex("^🜲 Menu Utama 🜲$") & filters.private)(show_menu)
    app.on_message(filters.regex("^🜲 STATUS 🜲$") & filters.private)(show_status)
