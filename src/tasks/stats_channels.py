import discord
from discord.ext import commands, tasks


class StatsChannels(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.update_stats.start()

    def cog_unload(self):
        self.update_stats.cancel()

    @tasks.loop(seconds=30)
    async def update_stats(self):
        guild = self.bot.get_guild(1424233519118553090)
        if not guild:
            return

        channel = guild.get_channel(1450813786154991669)
        if not channel:
            return

        online_channel = guild.get_channel(1450816150303805550)
        if not online_channel:
            return

        total = guild.member_count
        online = sum(
            1 for m in guild.members
            if not m.bot and m.status != discord.Status.offline
        )

        if online_channel:
            await online_channel.edit(name=f"🟢 Online: {online}")

        if channel:
            await channel.edit(name=f"👥 Total: {total}")

    @update_stats.before_loop
    async def before_update(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(StatsChannels(bot))
