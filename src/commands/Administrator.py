from discord.ext import commands
import discord


class Administrator(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="admin", help="Responde pong")
    async def admin(self, ctx):
        await ctx.send("admin!")

    @commands.command(name="ban", help="Banea a un usuario")
    async def ban(self, ctx, user: discord.User, *, reason=None):
        # Verificar permisos
        if not ctx.author.guild_permissions.ban_members:
            await ctx.send("❌ No tienes permiso para banear usuarios.")
            return

        # Intentar banear
        try:
            await ctx.guild.ban(user, reason=reason)
            await ctx.send(f"✅ {user} ha sido baneado del servidor.")
        except Exception as e:
            await ctx.send(f"❌ No pude banear a {user}. Error: {e}")


async def setup(bot):
    await bot.add_cog(Administrator(bot))
