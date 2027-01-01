import discord
from discord import app_commands
from discord.ext import commands

class Ready(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_ready(self):
        if self.bot.user:
            print(f"{self.bot.user.name} が起動しました")
        else:
            print("Botのユーザー情報を取得できませんでした。")

async def setup(bot: commands.Bot):
    await bot.add_cog(Ready(bot))