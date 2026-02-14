import discord
from discord.ext import commands
from config import token

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# START COMMAND
@bot.command(name="start")
async def start_command(ctx):
    await ctx.send(
        "👋 **Haii, Welcome to my Science Bot!**\n\n"
        "📚 **Which chapter would you like to learn?**\n"
        "1️⃣ Type: !biology\n"
        "2️⃣ Type: !chemistry"
    )

# BIOLOGY COMMAND
@bot.command(name="biology")
async def biology(ctx):
    await ctx.send(
        "🧬 **Biology**\n\n"
        "Which material?\n"
        "1️⃣ Chemical\n"
        "2️⃣ Cells"
    )

# CHEMISTRY COMMAND
@bot.command(name="chemistry")
async def chemistry(ctx):
    await ctx.send(
        "🧪 **Chemistry**\n\n"
        "Which material?\n"
        "Type: !states\n"
        "2️⃣ Atoms and elements\n"
        "3️⃣ Elements, compounds and mixtures\n"
        "4️⃣ Physical properties of matter\n"
        "5️⃣ Chemical reactions"
    )

# STATES OF MATTER COMMAND
@bot.command(name="states")
async def states(ctx):
    await ctx.send(
        "🌍 **States of Matter**\n\n"
        "Matter is anything that has mass and takes up space.\n\n"
        "1️⃣ **Solid**\n"
        "- Fixed shape and volume\n"
        "- Particles tightly packed\n"
        "- Example: rock, ice\n\n"
        "2️⃣ **Liquid**\n"
        "- Fixed volume, no fixed shape\n"
        "- Particles can move\n"
        "- Example: water, oil\n\n"
        "3️⃣ **Gas**\n"
        "- No fixed shape and volume\n"
        "- Particles move freely\n"
        "- Example: air, oxygen\n\n"
        "🔄 **Changes of State**\n"
        "Melting: Solid → Liquid\n"
        "Freezing: Liquid → Solid\n"
        "Evaporation: Liquid → Gas\n"
        "Condensation: Gas → Liquid\n"
        "Sublimation: Solid → Gas\n"
    )

bot.run(token)