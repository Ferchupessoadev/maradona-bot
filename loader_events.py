import os
import importlib
import asyncio


async def load_events(bot):
    """Carga todos los eventos de la carpeta events"""
    for filename in os.listdir("src/events"):
        if filename.endswith(".py") and filename != "__init__.py":
            event_name = filename[:-3]
            module = importlib.import_module(f"src.events.{event_name}")
            if hasattr(module, "setup"):
                setup_func = getattr(module, "setup")
                if asyncio.iscoroutinefunction(setup_func):
                    await setup_func(bot)
                else:
                    setup_func(bot)
