import discord
from discord.ext import commands
import os
from flask import Flask
from threading import Thread

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Flask setup
app = Flask('')

@app.route('/')
def home():
    return "Bot is Alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Owner command
@bot.command()
async def owner(ctx):
    owner_id = 1405171821887750286
    await ctx.send(f"👑 The owner of this bot is <@{owner_id}>")

# Kick command
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.kick(reason=reason)
    await ctx.send(f"👢 Kicked {member.mention} | Reason: {reason}")

# Ban command
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.ban(reason=reason)
    await ctx.send(f"⛔ Banned {member.mention} | Reason: {reason}")

# Unban command
@bot.command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, *, username):
    banned_users = await ctx.guild.bans()
    name, discriminator = username.split("#")
    for ban_entry in banned_users:
        user = ban_entry.user
        if (user.name, user.discriminator) == (name, discriminator):
            await ctx.guild.unban(user)
            await ctx.send(f"✅ Unbanned {user.mention}")
            return

# Clear messages command
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🗑 Cleared {amount} messages", delete_after=5)

@bot.event
async def on_ready():
    print(f"✅ {bot.user} is online!")

TOKEN = os.getenv("TOKEN")
keep_alive()
bot.run(TOKEN)