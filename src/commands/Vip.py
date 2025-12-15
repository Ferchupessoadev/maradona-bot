from discord.ext import commands
import discord
from datetime import datetime


class Vip(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="vipinfo", help="Muestra información de los VIP's")
    async def vipinfo(self, ctx):
        if ctx.author.bot:
            return

        embed = discord.Embed(
            title="💎 ¡Convertite en VIP del host! 💎",
            description="Beneficios exclusivos:\n• Prefix personalizado\n• Prioridad en la sala\n• Moverse a espectadores\n• Poder hacerse más grande o pequeño (valores entre 10 y 20)\n• Acceso anticipado a nuevos modos y features",
            color=discord.Color.green()
        )
        embed.add_field(
            name="Comandos VIP",
            value="📜 Comandos VIP\n```-size <n>```\n```!afk```\n```!prefix```",
            inline=False
        )

        embed.add_field(
            name="Mas informacion en <#1447389280782782465>",
            value="",
            inline=False
        )

        embed.set_footer(
            text=f"Bot V0.0.1 • {datetime.now().year} © Ferchupessoadev",)

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Vip(bot))
