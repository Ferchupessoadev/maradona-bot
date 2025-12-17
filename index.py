from loader_events import load_events
from loader_commands import load_commands
import discord
from discord.ext import commands
from dotenv import dotenv_values
import asyncio
from src.help import HelpCommand


config = dotenv_values(".env")
TOKEN = config["TOKEN_BOT_DISCORD"]

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guild_messages = True
intents.guilds = True
intents.members = True
intents.presences = True
intents.voice_states = True

bot = commands.Bot(command_prefix="-", intents=intents,
                   help_command=HelpCommand())


async def main():
    await load_commands(bot)
    await load_events(bot)
    await bot.load_extension("src.tasks.stats_channels")
    await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
