import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True

bot = commands.Bot(command_prefix="!", intents=intents)

# role map, dynamic just add shit
ROLE_MAP = {
    "1466395894416150590": "Ribbon",
    "1466395872823738518": "Flame",
    "1466395829223821333": "ThumbsUp",
    "1466395732063027295": "ThumbsDown",
}

MESSAGE_ID = None  # will store reaction message ID


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
@commands.has_permissions(administrator=True)
async def roles(ctx):
    global MESSAGE_ID

    msg = await ctx.send("**Pick a role**")
    MESSAGE_ID = msg.id

    for emoji_id in ROLE_MAP:
        emoji = discord.utils.get(ctx.guild.emojis, id=int(emoji_id))
        await msg.add_reaction(emoji)


@bot.event
async def on_raw_reaction_add(payload):
    if payload.user_id == bot.user.id:
        return

    if payload.message_id != MESSAGE_ID:
        return

    emoji_id = payload.emoji.id
    if emoji_id is None:
        return

    role_name = ROLE_MAP.get(str(emoji_id))
    if not role_name:
        return

    guild = bot.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)
    role = discord.utils.get(guild.roles, name=role_name)

    if role:
        await member.add_roles(role)

@bot.event
async def on_raw_reaction_remove(payload):
    if payload.message_id != MESSAGE_ID:
        return

    emoji_id = payload.emoji.id
    if emoji_id is None:
        return

    role_name = ROLE_MAP.get(str(emoji_id))
    if not role_name:
        return

    guild = bot.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)
    role = discord.utils.get(guild.roles, name=role_name)

    if role:
        await member.remove_roles(role)

@bot.command()
async def debug_emojis(ctx): # debuig command, just prints the roles the bot can see (role id)
    print([e.id for e in ctx.guild.emojis])
    await ctx.send("Check your terminal")

bot.run(TOKEN)
