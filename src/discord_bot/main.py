
import os
from pathlib import Path

from discord import Intents
import discord
from discord.ext import commands
from dotenv import load_dotenv

from discord_bot.setting import SettingManager


class MomijiServerBot(commands.Bot):
    def __init__(self) -> None:
        # Intentsを全て有効化
        intents = Intents.all()
        super().__init__(command_prefix=";",intents=intents)

        # setting.jsonのパスを取得
        setting_file_path = Path.cwd() / "setting.json"
        # SettingManagerを初期化
        self.setting_manager = SettingManager(str(setting_file_path))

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
        print(f"cogsの読み込みが完了しました: {cogs_path}")
                
        # test_server_idが設定されている場合は、指定されたサーバーにのみコマンドを登録する
        test_server_id = self.setting_manager.get("test_server_id")
        if test_server_id is not None:
            self.tree.copy_global_to(guild=discord.Object(id=test_server_id))
            await self.tree.sync(guild=discord.Object(id=test_server_id))
            print(f"コマンドの同期が完了しました: {test_server_id if test_server_id is not None else '全サーバー'}")

def main() -> None:
    # .env読み込み
    load_dotenv()
    DISCORD_TOKEN: str | None = os.getenv("DISCORD_BOT_TOKEN")

    # discord bot tokenが見つからない場合
    if DISCORD_TOKEN is None:
        raise ValueError("discord bot tokenが見つかりません")

    bot = MomijiServerBot()
    bot.run(DISCORD_TOKEN)
