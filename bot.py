import discord
from discord.ext import commands
import os
import re
from datetime import timedelta

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# מזהה קישורי דיסקורד
INVITE_REGEX = r"(https?:\/\/)?(www\.)?(discord\.gg|discord\.com\/invite)\/[A-Za-z0-9]+"

# האיידי של הרול "הנהלה"
ALLOWED_ROLE_ID = 1436294553492525079


@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # אם ההודעה מכילה קישור לשרת דיסקורד
    if re.search(INVITE_REGEX, message.content):

        # בדיקה לפי ROLE ID
        if any(role.id == ALLOWED_ROLE_ID for role in message.author.roles):
            print(f"{message.author} has allowed role (הנהלה), ignoring.")
        else:
            try:
                # מוחק את ההודעה
                await message.delete()

                # נותן טיימאוט (10 דקות דוגמה)
                duration = timedelta(minutes=10)
                await message.author.timeout(duration, reason="שליחת קישור לשרת אחר")

                print(f"Gave timeout to {message.author} for sending invite.")

            except Exception as e:
                print(f"Error: {e}")

    await bot.process_commands(message)


bot.run(os.getenv("DISCORD_TOKEN"))