# AI Discord Bot 🤖

A feature-rich Discord bot MVP with moderation, server management, channel management, and utility commands.

## Features ✨

### 🛡️ Moderation
- **Kick/Ban/Unban** - Manage server members
- **Mute/Unmute** - Timeout members for specified durations
- **Warning System** - Track warnings with auto-kick after 3 warnings
- **Purge** - Bulk delete messages
- **Slowmode** - Set channel slowmode delays

### 🏢 Server Management
- **Server Info** - Display detailed server statistics
- **Role Management** - Create, delete, assign, and remove roles
- **Role Info** - View role details and permissions
- **List Roles** - Display all server roles

### 📝 Channel Management
- **Create Channels** - Text channels, voice channels, and categories
- **Delete Channels** - Remove unwanted channels
- **Channel Info** - View channel details
- **Clone Channels** - Duplicate channel configurations
- **Lock/Unlock** - Control channel access
- **Move Channels** - Organize channels into categories

### 🔧 Utility
- **Ping** - Check bot latency
- **Bot Info** - Display bot statistics
- **User Info** - View user details
- **Help** - Command reference
- **Say/Embed** - Send formatted messages

## Installation 🚀

### Prerequisites
- Python 3.8+
- Discord Bot Token (from [Discord Developer Portal](https://discord.com/developers/applications))

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/joe-nano/ai-discord.git
   cd ai-discord
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the bot**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Discord bot token:
   ```
   DISCORD_TOKEN=your_bot_token_here
   BOT_OWNER_ID=your_discord_user_id
   ```

4. **Run the bot**
   ```bash
   python src/main.py
   ```

## Creating a Discord Bot 🎮

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section and click "Add Bot"
4. Copy the bot token and add it to your `.env` file
5. Go to "OAuth2" → "URL Generator"
6. Select scopes: `bot`, `applications.commands`
7. Select permissions: `Administrator` (or specific permissions)
8. Use the generated URL to invite the bot to your server

## Command Reference 📚

All commands use the `!` prefix by default.

### Moderation Commands
| Command | Description | Permissions |
|---------|-------------|-------------|
| `!kick @user [reason]` | Kick a member | Kick Members |
| `!ban @user [reason]` | Ban a member | Ban Members |
| `!unban <user_id> [reason]` | Unban a user | Ban Members |
| `!mute @user [minutes] [reason]` | Mute a member | Moderate Members |
| `!unmute @user` | Unmute a member | Moderate Members |
| `!warn @user [reason]` | Warn a member | Moderate Members |
| `!warnings @user` | View warnings | None |
| `!clearwarnings @user` | Clear warnings | Moderate Members |
| `!purge <amount>` | Delete messages | Manage Messages |
| `!slowmode <seconds>` | Set slowmode | Manage Channels |

### Server Management Commands
| Command | Description | Permissions |
|---------|-------------|-------------|
| `!serverinfo` | Server information | None |
| `!roleinfo @role` | Role information | None |
| `!createrole <name> [color]` | Create a role | Manage Roles |
| `!deleterole @role` | Delete a role | Manage Roles |
| `!giverole @user @role` | Give a role | Manage Roles |
| `!removerole @user @role` | Remove a role | Manage Roles |
| `!listroles` | List all roles | None |

### Channel Management Commands
| Command | Description | Permissions |
|---------|-------------|-------------|
| `!createtext <name> [topic]` | Create text channel | Manage Channels |
| `!createvoice <name>` | Create voice channel | Manage Channels |
| `!createcategory <name>` | Create category | Manage Channels |
| `!deletechannel [#channel]` | Delete channel | Manage Channels |
| `!channelinfo [#channel]` | Channel information | None |
| `!settopic <topic>` | Set channel topic | Manage Channels |
| `!clonechannel [name]` | Clone channel | Manage Channels |
| `!lock [#channel]` | Lock channel | Manage Channels |
| `!unlock [#channel]` | Unlock channel | Manage Channels |

### Utility Commands
| Command | Description | Permissions |
|---------|-------------|-------------|
| `!ping` | Check bot latency | None |
| `!botinfo` | Bot information | None |
| `!userinfo [@user]` | User information | None |
| `!helpme` | Help message | None |
| `!say <message>` | Bot says message | Manage Messages |
| `!embed <title> <message>` | Send embed | Manage Messages |

## Project Structure 📁

```
ai-discord/
├── src/
│   └── main.py              # Bot entry point
├── cogs/
│   ├── moderation.py        # Moderation commands
│   ├── server_management.py # Server management
│   ├── channel_management.py # Channel management
│   └── utility.py           # Utility commands
├── config/
│   └── config.py            # Configuration
├── utils/                   # Utility functions
├── .env                     # Environment variables (gitignored)
├── .env.example             # Example environment file
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Configuration ⚙️

Edit `.env` to customize bot behavior:

```env
# Discord API
DISCORD_TOKEN=your_bot_token_here
DISCORD_CLIENT_ID=your_client_id_here
DISCORD_CLIENT_SECRET=your_client_secret_here

# Bot Settings
BOT_PREFIX=!
BOT_OWNER_ID=your_discord_user_id

# Moderation Settings
DEFAULT_MUTE_DURATION=3600
MAX_WARNINGS_BEFORE_ACTION=3

# Logging
LOG_LEVEL=INFO
```

## Development 🛠️

### Adding New Commands

1. Create a new cog in `cogs/` or add to existing cog
2. Use the `@commands.command()` decorator
3. Add the cog in `setup()` function
4. Reload the bot to load new commands

### Example Cog

```python
from discord.ext import commands

class MyCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command()
    async def mycommand(self, ctx):
        await ctx.send("Hello!")

async def setup(bot):
    await bot.add_cog(MyCog(bot))
```

## Troubleshooting 🔍

### Bot won't start
- Check if `DISCORD_TOKEN` is set correctly in `.env`
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check the logs for error messages

### Commands not working
- Ensure the bot has the required permissions
- Check if the command prefix is correct (default: `!`)
- Verify the bot role is higher than roles it needs to manage

### Permission errors
- Make sure the bot has the necessary permissions in server settings
- The bot's role should be higher than roles it manages

## License 📄

MIT License - Feel free to use and modify!

## Support 💬

For issues or feature requests, please open an issue on GitHub.

---

**Built with ❤️ using discord.py**
