from pyrogram import Client, filters

API_ID = 34647999
API_HASH = "ad8545048555dc5b210b4489742a22d6"

app = Client(
    "my_userbot",
    api_id=API_ID,
    api_hash=API_HASH
)

@app.on_message(filters.command("ping", prefixes="."))
async def ping(client, message):
    await message.reply_text("Pong! UserBot работает.")

@app.on_message(filters.command("me", prefixes="."))
async def me(client, message):
    user = await client.get_me()
    await message.reply_text(
        f"Имя: {user.first_name}\n"
        f"ID: {user.id}\n"
        f"Username: @{user.username}"
    )

print("UserBot запускается...")
app.run()
