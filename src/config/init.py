from dotenv import dotenv_values
config = dotenv_values(".env")

TOKEN = config["TOKEN_BOT_DISCORD"]
WELCOME_CHANNEL_ID = int(config["WELCOME_CHANNEL_ID"])
