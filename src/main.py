"""
AI Discord Bot - Main Entry Point
MVP with bots, servers, channels, and moderation
"""
import logging
import asyncio
from pathlib import Path

import discord
from discord.ext import commands

from config.config import Config

# Setup logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('ai-discord')

class AIDiscordBot(commands.Bot):
    """Main bot class with enhanced functionality"""
    
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        intents.moderation = True
        
        super().__init__(
            command_prefix=Config.BOT_PREFIX,
            intents=intents,
            help_command=commands.DefaultHelpCommand()
        )
        
        self.owner_id = int(Config.BOT_OWNER_ID) if Config.BOT_OWNER_ID else None
    
    async def setup_hook(self):
        """Load cogs on startup"""
        logger.info("Loading cogs...")
        
        # Load all cogs from the cogs directory
        cogs_path = Path(__file__).parent.parent / 'cogs'
        
        for cog_file in cogs_path.glob('*.py'):
            if cog_file.name.startswith('_'):
                continue
            
            cog_name = f'cogs.{cog_file.stem}'
            try:
                await self.load_extension(cog_name)
                logger.info(f"Loaded cog: {cog_name}")
            except Exception as e:
                logger.error(f"Failed to load cog {cog_name}: {e}")
        
        logger.info("All cogs loaded successfully!")
    
    async def on_ready(self):
        """Bot is ready"""
        logger.info(f'Logged in as {self.user.name} (ID: {self.user.id})')
        logger.info(f'Connected to {len(self.guilds)} servers')
        logger.info('Bot is ready!')
    
    async def on_command_error(self, ctx, error):
        """Handle command errors"""
        if isinstance(error, commands.CommandNotFound):
            await ctx.send("❌ Command not found. Use `!help` to see available commands.")
        elif isinstance(error, commands.MissingPermissions):
            await ctx.send(f"❌ You don't have permission to use this command.")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(f"❌ Missing required argument. Use `!help {ctx.command.name}` for usage.")
        else:
            logger.error(f"Command error: {error}")
            await ctx.send(f"❌ An error occurred: {str(error)}")

def main():
    """Main entry point"""
    # Validate configuration
    Config.validate()
    
    # Create and run bot
    bot = AIDiscordBot()
    
    logger.info("Starting AI Discord Bot...")
    bot.run(Config.DISCORD_TOKEN)

if __name__ == '__main__':
    main()
