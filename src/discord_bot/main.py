
import os
from pathlib import Path

from discord import Intents
from discord.ext import commands
from dotenv import load_dotenv


class MomijiServerBot(commands.Bot):
    def __init__(self) -> None:
        intents = Intents.all()
        super().__init__(command_prefix=";",intents=intents)

    async def setup_hook(self) -> None:
        # cogsフォルダ探索
        cogs_path = Path(__file__).parent / "cogs"
        
        # フォルダが無い場合
        if not cogs_path.exists():
            print(f"cogsフォルダが見つかりません: {cogs_path}")
            return
        # cogsがフォルダではない場合
        if not cogs_path.is_dir():
            print(f"cogsフォルダがディレクトリではありません: {cogs_path}")
            return
        
        # cogsディレクトリ配下のcogファイルを読み込む
        for filename in os.listdir(cogs_path):
            if filename.endswith(".py") and not filename.startswith("_"):
                await self.load_extension(f"{__package__}.cogs.{filename[:-3]}")

def main() -> None:
    # .env読み込み
    load_dotenv()
    DISCORD_TOKEN: str | None = os.getenv("DISCORD_BOT_TOKEN")

    # discord bot tokenが見つからない場合
    if DISCORD_TOKEN is None:
        raise ValueError("discord bot tokenが見つかりません")

    bot = MomijiServerBot()
    bot.run(DISCORD_TOKEN)
