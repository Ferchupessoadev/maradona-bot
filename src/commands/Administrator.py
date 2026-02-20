from discord.ext import commands
import discord


class Administrator(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="ban", help="Banea a un usuario del servidor")
    @commands.guild_only()
    async def ban(self, ctx, member: discord.Member, *, reason: str = "Sin razón especificada"):
        # 1️⃣ Permisos del autor
        if not ctx.author.guild_permissions.ban_members:
            await ctx.send("❌ No tenés permiso para banear usuarios.")
            return

        # 2️⃣ Permisos del bot
        if not ctx.guild.me.guild_permissions.ban_members:
            await ctx.send("❌ No tengo permisos para banear usuarios.")
            return

        # 3️⃣ No banearse a sí mismo
        if member == ctx.author:
            await ctx.send("🤨 ¿Te querés banear solo? No se puede.")
            return

        # 4️⃣ No banear al owner
        if member == ctx.guild.owner:
            await ctx.send("❌ No puedo banear al dueño del servidor.")
            return

        # 5️⃣ Jerarquía de roles
        if member.top_role >= ctx.author.top_role:
            await ctx.send("❌ No podés banear a alguien con un rol igual o superior al tuyo.")
            return

        if member.top_role >= ctx.guild.me.top_role:
            await ctx.send("❌ No puedo banear a alguien con un rol superior al mío.")
            return

        # 6️⃣ Intentar avisar por DM
        try:
            dm_embed = discord.Embed(
                title="🔨 Fuiste baneado",
                description=(
                    f"Servidor: **{ctx.guild.name}**\n"
                    f"Moderador: **{ctx.author}**\n"
                    f"Razón: **{reason}**"
                ),
                color=discord.Color.red()
            )
            await member.send(embed=dm_embed)
        except discord.Forbidden:
            pass  # No pasa nada si tiene los DM cerrados

        # 7️⃣ Banear
        try:
            await ctx.guild.ban(member, reason=reason)

            embed = discord.Embed(
                title="🔨 Usuario baneado",
                description=(
                    f"👤 Usuario: {member.mention}\n"
                    f"🛡️ Moderador: {ctx.author.mention}\n"
                    f"📄 Razón: **{reason}**"
                ),
                color=discord.Color.red()
            )
            embed.set_thumbnail(url=member.display_avatar.url)

            await ctx.send(embed=embed)

        except discord.Forbidden:
            await ctx.send("❌ No tengo permisos suficientes para realizar el ban.")
        except discord.HTTPException as e:
            await ctx.send(f"❌ Error al banear al usuario: `{e}`")


async def setup(bot):
    await bot.add_cog(Administrator(bot))
