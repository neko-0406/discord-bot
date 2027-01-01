import discord
from discord import app_commands
from discord.ext import commands

from discord_bot.main import MomijiServerBot
from discord_bot.setting import TWITTER_IMAGE_CHANNEL_ID, SettingManager

class DownloadTwitterImageCog(commands.Cog):
    def __init__(self, bot: MomijiServerBot):
        self.bot: MomijiServerBot = bot

    @app_commands.command(name="set-download-channel-id", description="Download image from Twitter")
    async def set_download_channel_id(self, interaction: discord.Interaction):
        # チャンネルIDを取得
        channel_id = interaction.channel_id

        # 設定を保存
        self.bot.setting_manager.set(TWITTER_IMAGE_CHANNEL_ID, channel_id)

        await interaction.response.send_message(f"Twitter画像のダウンロード先チャンネルIDを設定しました: {channel_id}", ephemeral=True)


async def setup(bot: MomijiServerBot):
    await bot.add_cog(DownloadTwitterImageCog(bot))
