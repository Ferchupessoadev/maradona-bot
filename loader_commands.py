import os
import importlib


async def load_commands(bot):
    """Carga todos los cogs de la carpeta cogs"""
    for filename in os.listdir("src/commands/"):
        if filename.endswith(".py") and filename != "__init__.py":
            cog_name = filename[:-3]  # quita .py
            try:
                await bot.load_extension(f"src.commands.{cog_name}")
                print(f"[✅] Cog cargado: {cog_name}")
            except Exception as e:
                print(f"[❌] Error cargando {cog_name}: {e}")
