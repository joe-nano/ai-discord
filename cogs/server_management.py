"""
Server Management Cog - Server info, settings, and administration
"""
import discord
from discord.ext import commands
from datetime import datetime

class ServerManagement(commands.Cog):
    """Server management commands"""
    
    def __init__(self, bot):
        self.bot = bot
    
    # ========== SERVER INFO ==========
    @commands.command(name='serverinfo')
    async def server_info(self, ctx):
        """Display server information"""
        guild = ctx.guild
        
        embed = discord.Embed(
            title=f"📊 Server Information: {guild.name}",
            color=discord.Color.blue()
        )
        
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        
        embed.add_field(name="🆔 Server ID", value=guild.id, inline=True)
        embed.add_field(name="👑 Owner", value=guild.owner.mention if guild.owner else "Unknown", inline=True)
        embed.add_field(name="📅 Created", value=guild.created_at.strftime('%B %d, %Y'), inline=True)
        
        embed.add_field(name="👥 Members", value=guild.member_count, inline=True)
        embed.add_field(name="📝 Channels", value=len(guild.channels), inline=True)
        embed.add_field(name="🎭 Roles", value=len(guild.roles), inline=True)
        
        embed.add_field(name="🚀 Boost Level", value=f"Level {guild.premium_tier}", inline=True)
        embed.add_field(name="⭐ Boosts", value=guild.premium_subscription_count, inline=True)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        embed.timestamp = datetime.now()
        
        await ctx.send(embed=embed)
    
    # ========== ROLE INFO ==========
    @commands.command(name='roleinfo')
    async def role_info(self, ctx, role: discord.Role):
        """Display information about a role"""
        embed = discord.Embed(
            title=f"🎭 Role Information: {role.name}",
            color=role.color
        )
        
        embed.add_field(name="🆔 Role ID", value=role.id, inline=True)
        embed.add_field(name="👥 Members", value=len(role.members), inline=True)
        embed.add_field(name="📅 Created", value=role.created_at.strftime('%B %d, %Y'), inline=True)
        
        embed.add_field(name="🔒 Hoisted", value="Yes" if role.hoist else "No", inline=True)
        embed.add_field(name="📢 Mentionable", value="Yes" if role.mentionable else "No", inline=True)
        embed.add_field(name="🤖 Managed", value="Yes" if role.is_bot_managed() else "No", inline=True)
        
        permissions = [perm for perm, value in role.permissions if value]
        permissions_str = ', '.join(permissions[:10])
        if len(permissions) > 10:
            permissions_str += f" and {len(permissions) - 10} more"
        
        embed.add_field(name="🔑 Permissions", value=permissions_str or "None", inline=False)
        
        embed.set_footer(text=f"Requested by {ctx.author.name}")
        
        await ctx.send(embed=embed)
    
    # ========== CREATE ROLE ==========
    @commands.command(name='createrole')
    @commands.has_permissions(manage_roles=True)
    async def create_role(self, ctx, name: str, color: str = "#000000"):
        """Create a new role with specified name and color"""
        try:
            color = discord.Color.from_str(color)
            role = await ctx.guild.create_role(name=name, color=color)
            await ctx.send(f"✅ Created role **{role.name}** (ID: {role.id})")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to create roles.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== DELETE ROLE ==========
    @commands.command(name='deleterole')
    @commands.has_permissions(manage_roles=True)
    async def delete_role(self, ctx, role: discord.Role):
        """Delete a role"""
        if role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't delete a role higher than or equal to your own!")
            return
        
        if role.is_bot_managed():
            await ctx.send("❌ You can't delete a bot-managed role!")
            return
        
        try:
            await role.delete()
            await ctx.send(f"✅ Deleted role **{role.name}**.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to delete roles.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== GIVE ROLE ==========
    @commands.command(name='giverole')
    @commands.has_permissions(manage_roles=True)
    async def give_role(self, ctx, member: discord.Member, role: discord.Role):
        """Give a role to a member"""
        if role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't give a role higher than or equal to your own!")
            return
        
        try:
            await member.add_roles(role)
            await ctx.send(f"✅ Gave **{role.name}** to **{member.name}**.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to manage roles.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== REMOVE ROLE ==========
    @commands.command(name='removerole')
    @commands.has_permissions(manage_roles=True)
    async def remove_role(self, ctx, member: discord.Member, role: discord.Role):
        """Remove a role from a member"""
        if role.position >= ctx.author.role.position:
            await ctx.send("❌ You can't remove a role higher than or equal to your own!")
            return
        
        try:
            await member.remove_roles(role)
            await ctx.send(f"✅ Removed **{role.name}** from **{member.name}**.")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to manage roles.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    # ========== LIST ROLES ==========
    @commands.command(name='listroles')
    async def list_roles(self, ctx):
        """List all roles in the server"""
        roles = sorted(ctx.guild.roles, key=lambda r: r.position, reverse=True)
        
        embed = discord.Embed(
            title=f"🎭 Roles in {ctx.guild.name}",
            color=discord.Color.blue()
        )
        
        roles_str = ', '.join([role.name for role in roles])
        
        if len(roles_str) > 1024:
            roles_str = roles_str[:1021] + "..."
        
        embed.description = roles_str
        embed.set_footer(text=f"Total: {len(roles)} roles")
        
        await ctx.send(embed=embed)
    
    # ========== SERVER ICON ==========
    @commands.command(name='seticon')
    @commands.has_permissions(manage_guild=True)
    async def set_icon(self, ctx, url: str):
        """Set server icon from URL"""
        try:
            await ctx.guild.edit(icon=await discord.utils.synchronous_only(
                ctx.guild.http.get_cdn_image(url)
            ))
            await ctx.send("✅ Server icon updated!")
        except discord.Forbidden:
            await ctx.send("❌ I don't have permission to change the server icon.")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")

async def setup(bot):
    """Setup cog"""
    await bot.add_cog(ServerManagement(bot))
