import json
import logging
import os
from pathlib import Path

import discord


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("reaction-bot")


def load_config() -> tuple[str, int, list[str]]:
    token = os.environ.get("DISCORD_BOT_TOKEN", "").strip()

    if not token:
        raise ValueError("DISCORD_BOT_TOKEN is required.")

    config_path = Path(__file__).with_name("config.json")
    try:
        with config_path.open(encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError as error:
        raise ValueError(f"Configuration file not found: {config_path}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {config_path}: {error}") from error

    if not isinstance(config, dict):
        raise ValueError("config.json must contain a JSON object.")

    user_id_text = os.environ.get("TARGET_USER_ID", str(config.get("target_user_id", ""))).strip()
    if not user_id_text.isdecimal():
        raise ValueError("Set target_user_id in config.json to a numeric Discord user ID.")

    if "REACTIONS" in os.environ:
        reactions = [reaction.strip() for reaction in os.environ["REACTIONS"].split(",") if reaction.strip()]
    else:
        reactions = config.get("reactions")
        if not isinstance(reactions, list) or not all(
            isinstance(reaction, str) and reaction.strip() for reaction in reactions
        ):
            raise ValueError("reactions in config.json must be a non-empty list of emoji strings.")
        reactions = [reaction.strip() for reaction in reactions]

    if not reactions:
        raise ValueError("Configure at least one emoji in config.json or REACTIONS.")

    return token, int(user_id_text), reactions


class ReactionBot(discord.Client):
    def __init__(self, target_user_id: int, reactions: list[str]) -> None:
        super().__init__(intents=discord.Intents.default())
        self.target_user_id = target_user_id
        self.reactions = reactions

    async def on_ready(self) -> None:
        logger.info("Signed in as %s; watching for user ID %s.", self.user, self.target_user_id)

    async def on_message(self, message: discord.Message) -> None:
        if message.guild is None or message.author.bot or message.author.id != self.target_user_id:
            return

        try:
            for reaction in self.reactions:
                await message.add_reaction(reaction)
        except discord.Forbidden:
            logger.exception(
                "Could not react to message %s: missing access or Add Reactions permission.",
                message.id,
            )
        except discord.HTTPException:
            logger.exception("Discord rejected a reaction on message %s.", message.id)


def main() -> None:
    try:
        token, target_user_id, reactions = load_config()
    except ValueError as error:
        raise SystemExit(str(error)) from error

    ReactionBot(target_user_id, reactions).run(token)


if __name__ == "__main__":
    main()
