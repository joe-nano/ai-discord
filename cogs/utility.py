"""
Utility Cog - General bot commands and utilities
"""
import discord
from discord.ext import commands
import platform
import psutil
from datetime import datetime

class Utility(commands.Cog):
    """Utility commands"""
    
    def __init__(self, bot):
        self.bot = bot
        self.start_time = datetime.now()
    
    # ========== PING COMMAND ==========
    @commands.command(name='ping')
    async def ping(self, ctx):
        """Check bot latency"""
        latency = round(self.bot.latency * 1000)
        await ctx.send(f"🏓 Pong! Latency: **{latency}ms**")
    
    # ========== BOT INFO ==========
    @commands.command(name='botinfo')
    async def bot_info(self, ctx):
        """Display bot information"""
        embed = discord.Embed(
            title="🤖 AI Discord Bot",
            description="MVP Discord bot with moderation, server, and channel management",
            color=discord.Color.green()
        )
        
        embed.add_field(name="📛 Name", value=self.bot.user.name, inline=True)
        embed.add_field(name="🆔 ID", value=self.bot.user.id, inline=True)
        embed.add_field(name="📅 Created", value=self.bot.user.created_at.strftime('%B %d, %Y'), inline=True)
        
        embed.add_field(name="🖥️ Python", value=platform.python_version(), inline=True)
        embed.add_field(name="📦 discord.py", value=discord.__version__, inline=True)
        embed.add_field(name="🌐 Servers", value=len(self.bot.guilds), inline=True)
        
        uptime = datetime.now() - self.start_time
        uptime_str = f"{uptime.days}d {uptime.seconds // 3600}h {(uptime.seconds % 3600) // 60}m"
        embed.add_field(name="⏱️ Uptime", value=uptime_str, inline=False)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        
        await ctx.send(embed=embed)
    
    # ========== HELP COMMAND ==========
    @commands.command(name='helpme')
    async def helpme(self, ctx):
        """Display help information"""
        embed = discord.Embed(
            title="📚 AI Discord Bot - Help",
            description="Available commands organized by category",
            color=discord.Color.blue()
        )
        
        # Moderation
        embed.add_field(
            name="🛡️ Moderation",
            value="`!kick` - Kick a member\n`!ban` - Ban a member\n`!unban` - Unban a user\n`!mute` - Mute a member\n`!unmute` - Unmute a member\n`!warn` - Warn a member\n`!warnings` - View warnings\n`!purge` - Delete messages\n`!slowmode` - Set slowmode",
            inline=False
        )
        
        # Server Management
        embed.add_field(
            name="🏢 Server Management",
            value="`!serverinfo` - Server information\n`!roleinfo` - Role information\n`!createrole` - Create a role\n`!deleterole` - Delete a role\n`!giverole` - Give a role\n`!removerole` - Remove a role\n`!listroles` - List all roles",
            inline=False
        )
        
        # Channel Management
        embed.add_field(
            name="📝 Channel Management",
            value="`!createtext` - Create text channel\n`!createvoice` - Create voice channel\n`!createcategory` - Create category\n`!deletechannel` - Delete channel\n`!channelinfo` - Channel info\n`!settopic` - Set topic\n`!clonechannel` - Clone channel\n`!lock` / `!unlock` - Lock/unlock channel",
            inline=False
        )
        
        # Utility
        embed.add_field(
            name="🔧 Utility",
            value="`!ping` - Check latency\n`!botinfo` - Bot information\n`!helpme` - This help message\n`!userinfo` - User information",
            inline=False
        )
        
        embed.set_footer(text=f"Prefix: {ctx.prefix} | Use !helpme <command> for details")
        
        await ctx.send(embed=embed)
    
    # ========== USER INFO ==========
    @commands.command(name='userinfo')
    async def user_info(self, ctx, member: discord.Member = None):
        """Display user information"""
        member = member or ctx.author
        
        embed = discord.Embed(
            title=f"👤 User Information: {member.name}",
            color=member.color
        )
        
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        
        embed.add_field(name="🆔 User ID", value=member.id, inline=True)
        embed.add_field(name="📛 Discriminator", value=member.discriminator, inline=True)
        embed.add_field(name="🤖 Bot", value="Yes" if member.bot else "No", inline=True)
        
        embed.add_field(name="📅 Account Created", value=member.created_at.strftime('%B %d, %Y'), inline=True)
        embed.add_field(name="🏢 Joined Server", value=member.joined_at.strftime('%B %d, %Y') if member.joined_at else "Unknown", inline=True)
        
        roles = [role.name for role in member.roles[1:]]
        roles_str = ', '.join(roles) if roles else "None"
        
        if len(roles_str) > 1024:
            roles_str = roles_str[:1021] + "..."
        
        embed.add_field(name="🎭 Roles", value=roles_str, inline=False)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        
        await ctx.send(embed=embed)
    
    # ========== SERVER LIST ==========
    @commands.command(name='servers')
    @commands.is_owner()
    async def servers(self, ctx):
        """List all servers the bot is in (owner only)"""
        embed = discord.Embed(
            title=f"🌐 Servers ({len(self.bot.guilds)})",
            color=discord.Color.blue()
        )
        
        for guild in self.bot.guilds:
            embed.add_field(
                name=guild.name,
                value=f"👥 {guild.member_count} members\n🆔 {guild.id}",
                inline=False
            )
        
        await ctx.send(embed=embed)
    
    # ========== SAY COMMAND ==========
    @commands.command(name='say')
    @commands.has_permissions(manage_messages=True)
    async def say(self, ctx, *, message: str):
        """Make the bot say something"""
        await ctx.message.delete()
        await ctx.send(message)
    
    # ========== EMBED COMMAND ==========
    @commands.command(name='embed')
    @commands.has_permissions(manage_messages=True)
    async def embed_cmd(self, ctx, title: str, *, message: str):
        """Send an embed message"""
        embed = discord.Embed(
            title=title,
            description=message,
            color=discord.Color.blue()
        )
        embed.set_footer(text=f"Sent by {ctx.author.name}")
        
        await ctx.message.delete()
        await ctx.send(embed=embed)

async def setup(bot):
    """Setup cog"""
    await bot.add_cog(Utility(bot))
