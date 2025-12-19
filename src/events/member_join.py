from discord.ext import commands
import discord
import aiohttp
import io
from PIL import Image, ImageDraw, ImageFont
from src.config.init import WELCOME_CHANNEL_ID
from dotenv import dotenv_values

config = dotenv_values(".env")


class MemberJoinEvent(commands.Cog):
    def __init__(self, bot):
        self.bot = bot  # <- Instancia de bot disponible en self.bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"Logged in as {self.bot.user.name}")  # <- self.bot

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        channel = self.bot.get_channel(int(config["ID_CHANNEL_REMOVE"]))
        avatar_url = member.avatar.url if member.avatar else member.default_avatar.url
        if channel:
            embed = discord.Embed(
                title="Miembro abandonado",
                description=f"{member.name} ha abandonado el servidor.",
                color=discord.Color.red()
            )
            embed.set_thumbnail(url=avatar_url)
            await channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_member_join(self, member):
        role_name = "Usuarios"
        role = discord.utils.get(member.guild.roles, name=role_name)

        if role is None:
            print(f'No encontré el rol "{role_name}"')
            return

        try:
            await member.add_roles(role)
        except Exception as e:
            print("Error asignando el rol:", e)

        channel = self.bot.get_channel(WELCOME_CHANNEL_ID)
        if channel is None:
            return

        # --- Cargar recursos ---
        background = Image.open("fondo-welcome.png").convert("RGBA")
        W, H = background.size

        font_title = ImageFont.truetype("./FiraCodeNerdFont-Regular.ttf", 50)
        font_sub = ImageFont.truetype("./FiraCodeNerdFont-Regular.ttf", 35)
        draw = ImageDraw.Draw(background)

        # --- Descargar avatar de forma segura ---
        avatar_url = member.avatar.url if member.avatar else member.default_avatar.url

        async with aiohttp.ClientSession() as session:
            async with session.get(avatar_url) as resp:
                avatar_bytes = await resp.read()

        avatar = Image.open(io.BytesIO(avatar_bytes)).convert("RGBA")
        avatar = avatar.resize((300, 300))

        # --- Crear máscara circular ---
        mask = Image.new("L", avatar.size, 0)
        ImageDraw.Draw(mask).ellipse((0, 0, *avatar.size), fill=255)
        avatar.putalpha(mask)
        border_size = 6
        border = Image.new(
            "RGBA",
            (avatar.width + 2*border_size, avatar.height + 2*border_size),
            (255, 255, 255, 255)
        )
        mask_border = Image.new("L", border.size, 0)
        ImageDraw.Draw(mask_border).ellipse((0, 0, *border.size), fill=255)
        border.putalpha(mask_border)
        border.paste(avatar, (border_size, border_size), avatar)
        avatar = border

        # --- Posicionar avatar ---
        avatar_x = (W - avatar.width) // 2
        avatar_y = (H - avatar.height) // 2
        background.paste(avatar, (avatar_x, avatar_y), avatar)

        # --- Escribir textos ---
        text = "¡Bienvenid@!"
        text_member = f"{member.name}!"

        # -------- Título --------
        bbox = draw.textbbox((0, 0), text, font=font_title)
        text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((W - text_w) / 2, H - text_h - 140),
                  text, font=font_title, fill="#00bfff")

        # -------- Subtítulo --------
        bbox2 = draw.textbbox((0, 0), text_member, font=font_sub)
        sub_w, sub_h = bbox2[2] - bbox2[0], bbox2[3] - bbox2[1]
        draw.text(((W - sub_w) / 2, H - sub_h - 80),
                  text_member, font=font_sub, fill="#ffffff")

        # --- Enviar imagen ---
        with io.BytesIO() as image_binary:
            background.save(image_binary, "PNG")
            image_binary.seek(0)
            await channel.send(
                content=f"¡Bienvenido/a {member.mention}! 🎉",
                file=discord.File(image_binary, "bienvenida.png")
            )


async def setup(bot):
    await bot.add_cog(MemberJoinEvent(bot))
