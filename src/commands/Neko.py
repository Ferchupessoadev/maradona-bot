import discord
from discord.ext import commands

KISS_GIF = "https://cdn.discordapp.com/attachments/1424548658367565925/1450707591075205211/kiss-cristiano-ronaldo.gif?ex=6943843a&is=694232ba&hm=8a7e67c8afa3d45da7702a3b41f3a731452df20980e679c73b88a604e96fd25b"
REJECT_GIF = "https://cdn.discordapp.com/attachments/1424548658367565925/1450708370221961238/ronaldo.gif?ex=694384f4&is=69423374&hm=b2c52ebd42a416bde4786dd0b903c384f03aba134635a7d0e38578b973fe6c2a"


class KissView(discord.ui.View):
    def __init__(self, author, target):
        super().__init__(timeout=60)
        self.author = author
        self.target = target

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.target.id:
            await interaction.response.send_message(
                "❌ Solo el usuario mencionado puede usar estos botones.",
                ephemeral=True
            )
            return False
        return True

    @discord.ui.button(label="💖 Corresponder", style=discord.ButtonStyle.success)
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            description=f"💞 **{self.target.mention} correspondió el beso de {self.author.mention}!**",
            color=discord.Color.pink()
        )
        embed.set_image(url=KISS_GIF)
        await interaction.response.edit_message(embed=embed, view=None)

    @discord.ui.button(label="💔 Rechazar", style=discord.ButtonStyle.danger)
    async def reject(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            description=f"💔 **{self.target.mention} rechazó el beso de {self.author.mention}...**",
            color=discord.Color.red()
        )
        embed.set_image(url=REJECT_GIF)
        await interaction.response.edit_message(embed=embed, view=None)


class Kiss(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="besar", help="Besas a alguien")
    async def kiss(self, ctx, member: discord.Member):
        if member.bot:
            return await ctx.send("🤖 No podés besar a un bot.")

        if member == ctx.author:
            return await ctx.send("😅 No podés besarte a vos mismo.")

        embed = discord.Embed(
            description=f"💋 **{ctx.author.mention} quiere besar a {member.mention}**\n\n¿Aceptás?",
            color=discord.Color.blurple()
        )

        view = KissView(ctx.author, member)
        await ctx.send(embed=embed, view=view)


async def setup(bot):
    await bot.add_cog(Kiss(bot))
