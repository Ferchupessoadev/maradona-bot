
from discord.ext import commands


class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Comando
    @commands.command(name="ping", help="Responde pong")
    async def ping(self, ctx):
        await ctx.send("pong!")

    # Evento
    @commands.command(name="hola", help="Responde hola")
    async def hola(self, ctx):
        if ctx.author.bot:
            return

        await ctx.send(f"Hola {ctx.author.name}")


async def setup(bot):
    await bot.add_cog(Fun(bot))
