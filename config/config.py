"""
Configuration module for AI Discord Bot
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Bot configuration"""
    
    # Discord API
    DISCORD_TOKEN = os.getenv('DISCORD_TOKEN', '')
    DISCORD_CLIENT_ID = os.getenv('DISCORD_CLIENT_ID', '')
    DISCORD_CLIENT_SECRET = os.getenv('DISCORD_CLIENT_SECRET', '')
    
    # Bot Settings
    BOT_PREFIX = os.getenv('BOT_PREFIX', '!')
    BOT_OWNER_ID = os.getenv('BOT_OWNER_ID', '')
    
    # Intents
    INTENTS = {
        'messages': True,
        'message_content': True,
        'members': True,
        'moderation': True,
        'guilds': True,
        'voice_states': True,
    }
    
    # Moderation Settings
    DEFAULT_MUTE_DURATION = 3600  # 1 hour in seconds
    MAX_WARNINGS_BEFORE_ACTION = 3
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.DISCORD_TOKEN:
            raise ValueError("DISCORD_TOKEN is required. Set it in .env file.")
        return True
