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
async def on_member_join(member):
    members_count = member.guild.member_count
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel is None:
        return

    background = Image.open("fondo-welcome.png").convert("RGBA")
    draw = ImageDraw.Draw(background)
    font = ImageFont.truetype("./GraffitiXenoa-Regular.otf", 75)
    font_subtitle = ImageFont.truetype("./GraffitiXenoa-Regular.otf", 60)

    # esto descarga el avatar del usuario
    async with aiohttp.ClientSession() as session:
        async with session.get(member.avatar.url) as resp:
            avatar_bytes = await resp.read()

    avatar = Image.open(io.BytesIO(avatar_bytes)).convert("RGBA")
    avatar = avatar.resize((500, 500))

    # Crea una máscara circular
    mask = Image.new("L", avatar.size, 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.ellipse((0, 0, avatar.size[0], avatar.size[1]), fill=255)
    
    # Aplica la máscara al avatar
    avatar.putalpha(mask)

    W, H = background.size

    avatar_w, avatar_h = avatar.size
    
    avatar_x = (W - avatar_w) // 2
    avatar_y = (H - avatar_h) // 2
    avatar_pos = (avatar_x, avatar_y)
    
    background.paste(avatar, avatar_pos, avatar)

    # le cambie en mns de bienvenida
    text = f"¡Bienvenid@ al potrero {member.name}!"
    text_member = f"Ahora somos {members_count} miembros!"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]

    draw.text(((W - text_w) / 2, H - text_h - 140), text, font=font, fill="black")
    draw.text(((W - text_w) / 1, H - text_h - 40), text_member, font=font_subtitle, fill=(60, 60, 60))

    with io.BytesIO() as image_binary:
        background.save(image_binary, 'PNG')
        image_binary.seek(0)
        await channel.send(
            content=f"¡Bienvenido/a {member.mention}!",
            file=discord.File(fp=image_binary, filename='bienvenida.png')
        )

bot.run(TOKEN)
