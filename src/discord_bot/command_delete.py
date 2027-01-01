import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

if TOKEN is None:
    raise ValueError("discord bot tokenが見つかりません")

@bot.event
async def on_ready():
    # 1. 参加している全サーバーのギルドコマンドを削除
    for guild in bot.guilds:
        bot.tree.clear_commands(guild=guild)
        await bot.tree.sync(guild=guild)
        print(f"ギルドコマンドを削除しました: {guild.name} ({guild.id})")

    # 2. グローバルコマンドを削除
    bot.tree.clear_commands(guild=None)
    await bot.tree.sync(guild=None)
    print("グローバルコマンドを削除しました")

    await bot.close()

bot.run(TOKEN)