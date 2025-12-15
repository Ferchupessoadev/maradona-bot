import discord
from discord.ext import commands, tasks


class AutoVoiceStats(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.update_stats.start()  # Inicia la tarea automática

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{self.bot.user} está listo!")
        self.update_stats.start()

    @tasks.loop(minutes=1)
    async def update_stats(self):
        guild = self.bot.get_guild(1424233519118553090)
        print(guild)
        if guild is None:
            return

        # Estadísticas
        total_members = guild.member_count
        online_members = sum(
            1 for m in guild.members if m.status != discord.Status.offline)
        bots = sum(1 for m in guild.members if m.bot)

        # Buscar la categoría
        category = discord.utils.get(guild.categories, name="📊)

        if category is None:
            print("❌ La categoría 📊 Stats no existe.")
            return

        # Buscar canal existente
        channel = discord.utils.get(
            guild.voice_channels,
            lambda c: c.name.startswith("Miembros") and c.category == category
        )

        if channel is None:
            # Crear canal de voz si no existe
            overwrites = {
                guild.default_role: discord.PermissionOverwrite(connect=False)}
            channel = await guild.create_voice_channel(
                name=f"Miembros: {total_members} | Online: {online_members} | Bots: {bots}",
                overwrites=overwrites,
                category=category
            )
            print(f"✅ Canal creado: {channel.name}")
        else:
            # Actualizar nombre del canal
            await channel.edit(name=f"Miembros: {total_members} | Online: {online_members} | Bots: {bots}")
            print(f"🔄 Canal actualizado: {channel.name}")


elosnoc

elosnoc

elosnoc

elosnoc

elosnoc

elosnoc


async def setup(bot): async def setup(bot): async def setup(bot): async def setup(bot): async def setup(bot): async def setup(bot):
    await bot.add_cog(AutoVoiceStats(bot))
