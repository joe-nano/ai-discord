"""
Moderation Cog - Ban, Kick, Mute, Warn, and more
"""
import discord
from discord.ext import commands
from discord import app_commands
import asyncio
from datetime import datetime, timedelta

class Moderation(commands.Cog):
    """Moderation commands for server management"""
    
    def __init__(self, bot):
        self.bot = bot
        self.muted_members = {}  # Track muted members
        self.warnings = {}  # Track warnings per member
    
    # ========== KICK COMMAND ==========
    @commands.command(name='kick')
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason: str = "No reason provided"):
        """Kick a member from the server"""
        if member.role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't kick someone with a higher or equal role!")
            return
        
        try:
            await member.kick(reason=reason)
            await ctx.send(f"✅ **{member.name}** has been kicked.\n📝 Reason: {reason}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to kick this member.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== BAN COMMAND ==========
    @commands.command(name='ban')
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason: str = "No reason provided"):
        """Ban a member from the server"""
        if member.role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't ban someone with a higher or equal role!")
            return
        
        try:
            await member.ban(reason=reason, delete_message_days=0)
            await ctx.send(f"✅ **{member.name}** has been banned.\n📝 Reason: {reason}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to ban this member.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== UNBAN COMMAND ==========
    @commands.command(name='unban')
    @commands.has_permissions(ban_members=True)
    async def unban(self, ctx, user_id: int, *, reason: str = "No reason provided"):
        """Unban a user by ID"""
        try:
            user = await self.bot.fetch_user(user_id)
            await ctx.guild.unban(user, reason=reason)
            await ctx.send(f"✅ **{user.name}** has been unbanned.\n📝 Reason: {reason}")
        except discord.NotFound:
            await ctx.send("❌ User not found.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to unban this member.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== MUTE COMMAND ==========
    @commands.command(name='mute')
    @commands.has_permissions(moderate_members=True)
    async def mute(self, ctx, member: discord.Member, duration: int = 60, *, reason: str = "No reason provided"):
        """Mute a member for specified duration (in minutes)"""
        if member.role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't mute someone with a higher or equal role!")
            return
        
        try:
            duration_seconds = duration * 60
            await member.timeout(timedelta(seconds=duration_seconds), reason=reason)
            
            self.muted_members[member.id] = {
                'expires': datetime.now() + timedelta(seconds=duration_seconds),
                'reason': reason
            }
            
            await ctx.send(f"✅ **{member.name}** has been muted for {duration} minutes.\n📝 Reason: {reason}")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to mute this member.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== UNMUTE COMMAND ==========
    @commands.command(name='unmute')
    @commands.has_permissions(moderate_members=True)
    async def unmute(self, ctx, member: discord.Member):
        """Unmute a member"""
        try:
            await member.timeout(None)
            
            if member.id in self.muted_members:
                del self.muted_members[member.id]
            
            await ctx.send(f"✅ **{member.name}** has been unmuted.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to unmute this member.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== WARN COMMAND ==========
    @commands.command(name='warn')
    @commands.has_permissions(moderate_members=True)
    async def warn(self, ctx, member: discord.Member, *, reason: str = "No reason provided"):
        """Warn a member"""
        if member.id not in self.warnings:
            self.warnings[member.id] = []
        
        self.warnings[member.id].append({
            'reason': reason,
            'timestamp': datetime.now(),
            'moderator': ctx.author.name
        })
        
        warning_count = len(self.warnings[member.id])
        
        await ctx.send(f"⚠️ **{member.name}** has been warned.\n📝 Reason: {reason}\n📊 Total warnings: {warning_count}")
        
        # Auto-action after 3 warnings
        if warning_count >= 3:
            await ctx.send(f"🚨 **{member.name}** has received 3 warnings and will be kicked automatically.")
            await member.kick(reason="Received 3 warnings")
            self.warnings[member.id] = []
    
    # ========== CLEAR WARNINGS ==========
    @commands.command(name='clearwarnings')
    @commands.has_permissions(moderate_members=True)
    async def clear_warnings(self, ctx, member: discord.Member):
        """Clear all warnings for a member"""
        if member.id in self.warnings:
            del self.warnings[member.id]
            await ctx.send(f"✅ All warnings cleared for **{member.name}**.")
        else:
            await ctx.send(f"ℹ️ **{member.name}** has no warnings.")
    
    # ========== PURGE COMMAND ==========
    @commands.command(name='purge')
    @commands.has_permissions(manage_messages=True)
    async def purge(self, ctx, amount: int):
        """Delete a specified number of messages"""
        if amount > 100:
            await ctx.send("❌ Can't purge more than 100 messages at once.")
            return
        
        try:
            deleted = await ctx.channel.purge(limit=amount + 1)
            await ctx.send(f"✅ Deleted {len(deleted) - 1} messages.", delete_after=5)
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to delete messages.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== SLOWMODE COMMAND ==========
    @commands.command(name='slowmode')
    @commands.has_permissions(manage_channels=True)
    async def slowmode(self, ctx, seconds: int):
        """Set slowmode for the channel"""
        if seconds > 21600:
            await ctx.send("❌ Slowmode can't be longer than 6 hours (21600 seconds).")
            return
        
        try:
            await ctx.channel.edit(slowmode_delay=seconds)
            await ctx.send(f"✅ Slowmode set to {seconds} seconds.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to change slowmode.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== WARNINGS LIST ==========
    @commands.command(name='warnings')
    async def warnings_list(self, ctx, member: discord.Member):
        """List all warnings for a member"""
        if member.id not in self.warnings or len(self.warnings[member.id]) == 0:
            await ctx.send(f"ℹ️ **{member.name}** has no warnings.")
            return
        
        embed = discord.Embed(
            title=f"Warnings for {member.name}",
            color=discord.Color.orange()
        )
        
        for i, warning in enumerate(self.warnings[member.id], 1):
            embed.add_field(
                name=f"Warning #{i}",
                value=f"**Reason:** {warning['reason']}\n**By:** {warning['moderator']}\n**Date:** {warning['timestamp'].strftime('%Y-%m-%d %H:%M')}",
                inline=False
            )
        
        await ctx.send(embed=embed)

async def setup(bot):
    """Setup cog"""
    await bot.add_cog(Moderation(bot))
