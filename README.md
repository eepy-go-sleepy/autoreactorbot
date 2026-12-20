# Discord ordered-reaction bot

The bot adds a configured sequence of reactions to each new server message from one Discord user. It processes reactions one at a time, in order.

## Terms of Service

By inviting or using this bot, you agree to these terms. If you do not agree, do not use the bot and remove it from your server.

This bot is provided as a joke and for entertainment. Its automated reactions are not endorsements of a message or its author and should not be taken seriously.

You are responsible for how you configure, operate, and use the bot. Do not use it to harass, intimidate, spam, disrupt, or harm anyone, or to violate Discord's rules or applicable law. Malicious use is not authorized or encouraged. You are responsible for consequences arising from your use or misuse of the bot, including misuse by people you allow to control it.

The bot is provided "as is" and may be changed, interrupted, or discontinued at any time. To the maximum extent permitted by law, the bot's maintainer disclaims responsibility for claims, losses, or damages arising from use or misuse of the bot. Nothing in these terms excludes or limits liability that cannot legally be excluded or limited.

These terms may be updated by changing this page. Continued use after an update means you accept the revised terms.

This is a plain-language template, not legal advice or a guarantee that the terms will be enforceable in every jurisdiction. Consider getting legal advice before relying on it.

## Setup

1. Install Python 3.10 or newer.
2. Create an application and bot in the [Discord Developer Portal](https://discord.com/developers/applications), then copy the bot token. Keep the token private.
3. Invite the bot to the server with **View Channels** and **Add Reactions** permissions. It can only react where it can view messages.
4. Install the dependency:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Edit `config.json` to set the target user's ID and the emoji sequence. The reactions are applied in the order listed:

   ```json
   {
     "target_user_id": "123456789012345678",
     "reactions": ["👀", "✅", "🎉"]
   }
   ```

   Enable Developer Mode in Discord to copy a user's ID. To change the reactions, add, remove, or reorder emoji in the `reactions` list, then restart the bot. Custom server emoji can be entered in Discord's `<:name:id>` or `<a:name:id>` format; the bot must be able to use that emoji.

6. Set the bot token in PowerShell and run the bot:

   ```powershell
   $env:DISCORD_BOT_TOKEN = "your-bot-token"
   py bot.py
   ```

   For temporary overrides, `TARGET_USER_ID` and comma-separated `REACTIONS` environment variables take precedence over the values in `config.json`.

The bot handles new messages only, and only in servers where it has been added. It does not need the Message Content privileged intent. Discord may still reject reactions if the bot lacks permission, cannot use an emoji, or hits a rate limit; these failures are logged.
