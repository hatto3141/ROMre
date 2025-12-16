import discord
from discord.ext import commands
from datetime import datetime, timezone, timedelta


class Restriction(commands.Cog, name="restriction"):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        if not message.guild:
            return
        if message.author.guild_permissions.administrator:
            return
        # "admin"ロールを持つユーザーは制限しない
        if any(role.name == "admin" for role in message.author.roles):
            return
        join_date = message.author.joined_at
        if join_date is None:
            return
        now = datetime.now(timezone.utc)
        duration = now - join_date
        if duration < timedelta(days=180):
            try:
                await message.delete()
                print(f"[制限] {message.author} (参加{duration.days}日目) の発言を削除しました。")
                try:
                    # サーバー名を取得
                    guild_name = message.guild.name if message.guild else "このサーバー"
                    await message.author.send(
                        f"申し訳ありません。{guild_name} では参加後180日が経過するまで書き込みができません。\n"
                        f"あなたはまだ参加してから {duration.days} 日目です。"
                        f"半年ROMって下さい。"
                    )
                except discord.Forbidden:
                    pass 
            except discord.Forbidden:
                print("メッセージ削除の権限がありません。Botに管理者権限があるか確認してください。")

async def setup(bot):
    await bot.add_cog(Restriction(bot))