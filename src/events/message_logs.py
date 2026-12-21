import discord
from dotenv import dotenv_values
from datetime import datetime, timezone

config = dotenv_values(".env")


class MessageLogsEvent:
    def __init__(self, bot):
        self.bot = bot
        bot.add_listener(self.on_message_delete)

    async def on_message_delete(self, message: discord.Message):
        # Ignorar mensajes de bots o mensajes privados (DMs)
        if message.author.bot or not message.guild:
            return

        log_channel_id = config.get("ID_CHANNEL_LOGS")
        if not log_channel_id:
            print("Falta ID_CHANNEL_LOGS en el archivo .env")
            return

        log_channel = self.bot.get_channel(int(log_channel_id))
        if not log_channel:
            return

        embed = discord.Embed(
            title="🗑️ Mensaje eliminado",
            color=discord.Color.red(),
            timestamp=datetime.now(timezone.utc)
        )

        # Autor del mensaje
        avatar_url = message.author.avatar.url if message.author.avatar else message.author.default_avatar.url
        embed.set_author(
            name=f"{message.author.display_name} ({message.author.name})",
            icon_url=avatar_url
        )

        # Canal y contenido
        embed.add_field(
            name="Canal",
            value=message.channel.mention,
            inline=True
        )
        embed.add_field(
            name="ID del mensaje",
            value=f"`{message.id}`",
            inline=True
        )

        # Contenido de texto (Discord limita el valor de un field a 1024 caracteres)
        if message.content:
            contenido = message.content if len(message.content) <= 1024 else message.content[:1021] + "..."
            embed.add_field(
                name="Contenido",
                value=contenido,
                inline=False
            )
        else:
            embed.add_field(
                name="Contenido",
                value="*[Sin texto / solo archivo adjunto o embed]*",
                inline=False
            )

       # Si el mensaje tenía archivos adjuntos (imágenes, videos, etc.)
        files = []
        if message.attachments:
            adjuntos_texto = []
            for a in message.attachments:
                try:
                    # Descarga y prepara el archivo para re-subirlo
                    files.append(await a.to_file(use_cached=True))
                    adjuntos_texto.append(f"📎 `{a.filename}` (re-subido abajo)")
                except discord.HTTPException:
                    # Por si el archivo ya fue purgado o pesa más del límite del server
                    adjuntos_texto.append(f"[{a.filename}]({a.url}) *(no se pudo re-subir)*")

            embed.add_field(
                name="Archivos adjuntos",
                value="\n".join(adjuntos_texto),
                inline=False
            )

        embed.set_footer(text=f"ID del usuario: {message.author.id}")
        
        # Primero mandamos el embed solo
        await log_channel.send(embed=embed)

        # Y si hay archivos, los mandamos en un segundo mensaje justo abajo
        if files:
            await log_channel.send(files=files)


def setup(bot):
    MessageLogsEvent(bot)