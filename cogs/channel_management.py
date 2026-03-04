"""
Channel Management Cog - Create, delete, and manage channels
"""
import discord
from discord.ext import commands
from datetime import datetime

class ChannelManagement(commands.Cog):
    """Channel management commands"""
    
    def __init__(self, bot):
        self.bot = bot
    
    # ========== CREATE TEXT CHANNEL ==========
    @commands.command(name='createtext')
    @commands.has_permissions(manage_channels=True)
    async def create_text(self, ctx, name: str, *, topic: str = "No topic"):
        """Create a new text channel"""
        try:
            channel = await ctx.guild.create_text_channel(name=name, topic=topic)
            await ctx.send(f"✅ Created text channel {channel.mention}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to create channels.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== CREATE VOICE CHANNEL ==========
    @commands.command(name='createvoice')
    @commands.has_permissions(manage_channels=True)
    async def create_voice(self, ctx, name: str):
        """Create a new voice channel"""
        try:
            channel = await ctx.guild.create_voice_channel(name=name)
            await ctx.send(f"✅ Created voice channel {channel.mention}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to create channels.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== CREATE CATEGORY ==========
    @commands.command(name='createcategory')
    @commands.has_permissions(manage_channels=True)
    async def create_category(self, ctx, name: str):
        """Create a new category"""
        try:
            category = await ctx.guild.create_category(name=name)
            await ctx.send(f"✅ Created category **{category.name}**")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to create categories.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== DELETE CHANNEL ==========
    @commands.command(name='deletechannel')
    @commands.has_permissions(manage_channels=True)
    async def delete_channel(self, ctx, channel: discord.TextChannel = None):
        """Delete a channel (defaults to current channel)"""
        channel = channel or ctx.channel
        
        try:
            await channel.delete()
            if channel != ctx.channel:
                await ctx.send(f"✅ Deleted channel **{channel.name}**.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to delete channels.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== CHANNEL INFO ==========
    @commands.command(name='channelinfo')
    async def channel_info(self, ctx, channel: discord.TextChannel = None):
        """Display channel information"""
        channel = channel or ctx.channel
        
        embed = discord.Embed(
            title=f"📝 Channel Information: #{channel.name}",
            color=discord.Color.blue()
        )
        
        embed.add_field(name="🆔 Channel ID", value=channel.id, inline=True)
        embed.add_field(name="📁 Category", value=channel.category.name if channel.category else "None", inline=True)
        embed.add_field(name="📅 Created", value=channel.created_at.strftime('%B %d, %Y'), inline=True)
        
        if isinstance(channel, discord.TextChannel):
            embed.add_field(name="🐌 Slowmode", value=f"{channel.slowmode_delay}s" if channel.slowmode_delay else "Off", inline=True)
            embed.add_field(name="🔞 NSFW", value="Yes" if channel.is_nsfw() else "No", inline=True)
            embed.add_field(name="📝 Topic", value=channel.topic or "No topic", inline=False)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        
        await ctx.send(embed=embed)
    
    # ========== SET CHANNEL TOPIC ==========
    @commands.command(name='settopic')
    @commands.has_permissions(manage_channels=True)
    async def set_topic(self, ctx, *, topic: str):
        """Set the channel topic"""
        try:
            await ctx.channel.edit(topic=topic)
            await ctx.send(f"✅ Channel topic updated to: {topic}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to edit this channel.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== CLONE CHANNEL ==========
    @commands.command(name='clonechannel')
    @commands.has_permissions(manage_channels=True)
    async def clone_channel(self, ctx, name: str = None):
        """Clone the current channel"""
        try:
            name = name or f"{ctx.channel.name}-clone"
            
            new_channel = await ctx.channel.clone(name=name)
            await ctx.send(f"✅ Cloned channel to {new_channel.mention}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to create channels.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== MOVE CHANNEL ==========
    @commands.command(name='movechannel')
    @commands.has_permissions(manage_channels=True)
    async def move_channel(self, ctx, channel: discord.TextChannel, category: discord.CategoryChannel):
        """Move a channel to a different category"""
        try:
            await channel.edit(category=category)
            await ctx.send(f"✅ Moved {channel.mention} to category **{category.name}**")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to edit channels.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== LIST CHANNELS ==========
    @commands.command(name='listchannels')
    async def list_channels(self, ctx):
        """List all channels in the server"""
        channels = ctx.guild.channels
        
        text_channels = [c for c in channels if isinstance(c, discord.TextChannel)]
        voice_channels = [c for c in channels if isinstance(c, discord.VoiceChannel)]
        categories = [c for c in channels if isinstance(c, discord.CategoryChannel)]
        
        embed = discord.Embed(
            title=f"📋 Channels in {ctx.guild.name}",
            color=discord.Color.blue()
        )
        
        if categories:
            embed.add_field(
                name=f"📁 Categories ({len(categories)})",
                value=', '.join([c.name for c in categories]),
                inline=False
            )
        
        if text_channels:
            embed.add_field(
                name=f"📝 Text Channels ({len(text_channels)})",
                value=', '.join([f"#{c.name}" for c in text_channels[:10]]),
                inline=False
            )
            if len(text_channels) > 10:
                embed.add_field(name="", value=f"...and {len(text_channels) - 10} more", inline=False)
        
        if voice_channels:
            embed.add_field(
                name=f"🔊 Voice Channels ({len(voice_channels)})",
                value=', '.join([c.name for c in voice_channels[:10]]),
                inline=False
            )
            if len(voice_channels) > 10:
                embed.add_field(name="", value=f"...and {len(voice_channels) - 10} more", inline=False)
        
        embed.set_footer(text=f"Total: {len(channels)} channels")
        
        await ctx.send(embed=embed)
    
    # ========== LOCK CHANNEL ==========
    @commands.command(name='lock')
    @commands.has_permissions(manage_channels=True)
    async def lock_channel(self, ctx, channel: discord.TextChannel = None):
        """Lock a channel (prevent @everyone from sending messages)"""
        channel = channel or ctx.channel
        
        try:
            await channel.set_permissions(ctx.guild.default_role, send_messages=False)
            await ctx.send(f"🔒 {channel.mention} has been locked.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to edit channel permissions.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== UNLOCK CHANNEL ==========
    @commands.command(name='unlock')
    @commands.has_permissions(manage_channels=True)
    async def unlock_channel(self, ctx, channel: discord.TextChannel = None):
        """Unlock a channel (allow @everyone to send messages)"""
        channel = channel or ctx.channel
        
        try:
            await channel.set_permissions(ctx.guild.default_role, send_messages=True)
            await ctx.send(f"🔓 {channel.mention} has been unlocked.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to edit channel permissions.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")

async def setup(bot):
    """Setup cog"""
    await bot.add_cog(ChannelManagement(bot))
