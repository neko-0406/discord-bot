from discord.ext import commands

from discord_bot.main import MomijiServerBot

class Ready(commands.Cog):
    def __init__(self, bot: MomijiServerBot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_ready(self):
        if self.bot.user:
            print(f"{self.bot.user.name} が起動しました")
        else:
            print("Botのユーザー情報を取得できませんでした。")

async def setup(bot: MomijiServerBot):
    await bot.add_cog(Ready(bot))