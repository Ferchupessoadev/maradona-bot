import discord
from discord.ext import commands
from PIL import Image, ImageDraw, ImageFont
import io
from dotenv import dotenv_values
import aiohttp


config = dotenv_values(".env")
TOKEN = config["TOKEN_BOT_DISCORD"]
WELCOME_CHANNEL_ID = int(config["WELCOME_CHANNEL_ID"])

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guild_messages = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="-", intents=intents)

@bot.command(help="Muestra la latencia del bot")
async def ping(ctx):
    await ctx.send(f":ping_pong: **pong**: Latencia `{round(bot.latency * 1000)}ms`")

@bot.event
async def on_ready():
    print(f"✅ Maradona Bot conectado como {bot.user}")

@bot.event
async def on_member_remove(member):
    channel = bot.get_channel(int(config["ID_CHANNEL_REMOVE"]))
    avatar_url = member.avatar.url if member.avatar else member.default_avatar.url
    if channel:
        embed = discord.Embed(
            title="Miembro abandonado",
            description=f"{member.mention} ha abandonado el servidor.",
            color=discord.Color.red()
        )
        embed.set_thumbnail(url=avatar_url)
        await channel.send(embed=embed)

@bot.event
async def on_member_join(member):
    role_name = "Usuario"  # Cambiar por el nombre del rol que quieras asignar
    role = discord.utils.get(member.guild.roles, name=role_name)

    if role is None:
        print(f'No encontré el rol "{role_name}"')
        return

    try:
        await member.add_roles(role)
        print(f'Asignado el rol "{role.name}" a {member.name}')
    except Exception as e:
        print("Error asignando el rol:", e)
     
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel is None:
        return

    members_count = member.guild.member_count

    # --- Cargar recursos ---
    background = Image.open("fondo-welcome.png").convert("RGBA")
    W, H = background.size

    font_title = ImageFont.truetype("./GraffitiXenoa-Regular.otf", 75)
    font_sub = ImageFont.truetype("./GraffitiXenoa-Regular.otf", 60)
    draw = ImageDraw.Draw(background)

    # --- Descargar avatar de forma segura ---
    avatar_url = member.avatar.url if member.avatar else member.default_avatar.url

    async with aiohttp.ClientSession() as session:
        async with session.get(avatar_url) as resp:
            avatar_bytes = await resp.read()

    avatar = Image.open(io.BytesIO(avatar_bytes)).convert("RGBA")
    avatar = avatar.resize((500, 500))

    # --- Crear máscara circular ---
    mask = Image.new("L", avatar.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, *avatar.size), fill=255)
    avatar.putalpha(mask)

    # --- Posicionar avatar ---
    avatar_x = (W - avatar.width) // 2
    avatar_y = (H - avatar.height) // 2
    background.paste(avatar, (avatar_x, avatar_y), avatar)

    # --- Escribir textos ---
    text = f"¡Bienvenid@ al potrero {member.name}!"
    text_member = f"Ahora somos {members_count} miembros!"

    # -------- Título --------
    bbox = draw.textbbox((0, 0), text, font=font_title)
    text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((W - text_w) / 2, H - text_h - 140),
              text, font=font_title, fill="black")

    # -------- Subtítulo --------
    bbox2 = draw.textbbox((0, 0), text_member, font=font_sub)
    sub_w, sub_h = bbox2[2] - bbox2[0], bbox2[3] - bbox2[1]
    draw.text(((W - sub_w) / 2, H - sub_h - 40),
              text_member, font=font_sub, fill=(60, 60, 60))

    # --- Enviar imagen ---
    with io.BytesIO() as image_binary:
        background.save(image_binary, "PNG")
        image_binary.seek(0)
        await channel.send(
            content=f"¡Bienvenido/a {member.mention}! 🎉",
            file=discord.File(image_binary, "bienvenida.png")
        )

bot.run(TOKEN)
