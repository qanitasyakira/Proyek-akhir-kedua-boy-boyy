import discord
from discord.ext import commands
from config import token
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# START COMMAND
@bot.command(name="start")
async def start_command(ctx):
    await ctx.send(
        "👋 **Haii, Welcome to my Science Bot!**\n\n"
        "📚 **Which chapter would you like to learn?**\n"
        "1️⃣ Type: !Biology\n"
        "2️⃣ Type: !Chemistry"
    )

# CHEMISTRY COMMAND
@bot.command(name="Chemistry")
async def chemistry(ctx):
    await ctx.send(
        "🧪 **Chemistry**\n\n"
        "Which material?\n"
        "Type:\n"
        "1️⃣!The_states_of_matter\n"
        "2️⃣ !Atoms_and_elements\n"
        "3️⃣ !Elements,compounds_and_mixtures\n"
    )

# STATES OF MATTER COMMAND
@bot.command(name="The_states_of_matter")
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
        "Sublimation: Solid → Gas\n\n"
        "Now are you interested in doing a quiz to test your understanding?🧐\n"
        "If yes type : !states_quiz"
    )

#ATOMS COMMAND
@bot.command(name="Atoms_and_elements")
async def atoms(ctx):
    await ctx.send("⚛️ Atoms and Elements\n\n"
"🔹 What is an Atom?\n"
"An atom is the smallest particle of an element that still keeps the properties of that element. Atoms are the basic building blocks of all matter.\n\n"
"Each atom has three main parts:\n"
"Protons → Positive charge (+)\n"
"Neutrons → No charge (neutral)\n"
"Electrons → Negative charge (−)\n"
"Protons and neutrons are found in the nucleus (center of the atom). Electrons move around the nucleus in energy levels (shells).\n\n"
"🔹 What is an Element?\n"
"An element is a pure substance made of only one type of atom. Each element has a unique number of protons. This number is called the atomic number. Elements are arranged in the Periodic Table.\n"
"Examples:\n\n"
"Hydrogen (H)\n"
"Oxygen (O)\n"
"Carbon (C)\n"
"Gold (Au)\n\n"
"🔹 Important Terms\n"
"Atomic Number → Number of protons\n"
"Mass Number → Protons + Neutrons\n"
"Isotopes → Atoms of the same element with different numbers of neutrons")
    
#ELEMENT COMMAND
@bot.command(name="Elements,compounds_and_mixtures")
async def atoms(ctx):
    await ctx.send("🧪 Elements, Compounds, and Mixtures\n\n"
"🔹 1️⃣ Element\n"
"An element is a pure substance made of only one type of atom. Cannot be broken down into simpler substances by chemical means. Each element has a unique atomic number. Found in the Periodic Table."
"Examples:\n"
"Hydrogen (H), Oxygen (O), Gold (Au), Iron (Fe)\n\n"
"🔹 2️⃣ Compound\n"
"A compound is a substance formed when two or more different elements chemically combine in a fixed ratio. Atoms are chemically bonded. Has new properties different from the original elements. Can only be separated by chemical reactions.\n"
"Examples:\n"
"Water (H₂O), Carbon dioxide (CO₂), Salt (NaCl)\n\n"
"🔹 3️⃣ Mixture\n"
"A mixture is a combination of two or more substances that are physically combined, not chemically bonded.Each substance keeps its original properties. Can be separated by physical methods (filtration, evaporation, etc.). No fixed ratio.\n"
"Examples:\n"
"Air, Salt water, Salad, Sand and iron filings")

#BIOLOGY MATERIAL  
@bot.command(name="Biology")
async def ez(ctx):
    await ctx.send("🧬 **Biology**\n\n"
        "Which material?\n"
        "Type:\n"
        "1️⃣!Identifying_species\n"
        "2️⃣!Cells\n"
        "3️⃣!Microorganisms\n")
    
@bot.command(name="Identifying_species")
async def sel(ctx):
    await ctx.send("🌍 Identifying Species – Summary\n\n"
"Identifying species means recognizing and classifying living things based on their characteristics so scientists can group them correctly.\n\n"
"1️⃣ What Is a Species?\n"
"A species is a group of organisms that:\n"
"Look similar\n"
"Have similar characteristics\n"
"Can reproduce with each other\n"
"Produce fertile offspring\n"
"For example, humans belong to the species Homo sapiens.\n\n"
"2️⃣ Why Identifying Species Is Important\n"
"Helps scientists study biodiversity\n"
"Prevents confusion between organisms\n"
"Helps protect endangered species\n"
"Organizes living things into groups\n\n"
"3️⃣ Ways to Identify Species\n"
"Scientists use several methods:\n\n"
"🔎 Physical Characteristics (Morphology)\n"
"Body shape\n"
"Size\n"
"Color\n"
"Structure\n\n"
"🧬 Genetic Analysis\n"
"Comparing DNA to see similarities\n\n"
"🌱 Behavior and Habitat\n"
"Where it lives\n"
"How it behaves\n"
"4️⃣ Classification System"
"Living things are grouped using taxonomy. The main levels are:\n"
"Kingdom → Phylum → Class → Order → Family → Genus → Species\n"
"This system was developed by Carl Linnaeus.\n\n"
"'5️⃣ Scientific Names\n"
"Each species has a binomial name (two-part name):\n"
"First word = Genus\n"
"Second word = Species\n"
"Example: Homo sapiens")

#CELLS   
@bot.command(name="Cells")
async def sel(ctx):
    await ctx.send("🧬 Cells\n\n"
"Cells are the smallest unit of life. All living things, from tiny bacteria to humans, are made of cells.\n\n"
"1️⃣ Cell Theory\n"
"The cell theory states that:\n"
"All living things are made of cells.\n"
"Cells are the basic unit of structure and function in living organisms.\n"
"All cells come from pre-existing cells.\n\n"
"2️⃣ Types of Cells\n"
"There are two main types:\n"
"Prokaryotic cells\n"
"Simple and small\n"
"No nucleus\n"
"Example:\n"
"Escherichia coli (bacteria)\n"
"Eukaryotic cells\n"
"Larger and more complex\n"
"Have a nucleus\n"
"Found in plants, animals, fungi, and protists\n\n"
"3️⃣ Main Parts of a Cell\n"
"Cell membrane – Controls what enters and leaves the cell\n"
"Cytoplasm – Jelly-like substance where reactions happen\n"
"Nucleus – Controls cell activities (in eukaryotic cells)\n"
"Mitochondria – Produces energy\n"
"Ribosomes – Make proteins\n"
"Plant cells also have:\n"
"Cell wall – Gives structure and support\n"
"Chloroplasts – Used for photosynthesis\n"
"Large central vacuole – Stores water and nutrients")
 
 #QUESTIONS CODE    
class QuizView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=20)
        self.correct_answer = "C"

    async def check_answer(self, interaction: discord.Interaction, answer: str):
        if answer == self.correct_answer:
            await interaction.response.send_message("✅ Correct!", ephemeral=True)
        else:
            await interaction.response.send_message("❌ Wrong answer!", ephemeral=True)

        self.stop()

    @discord.ui.button(label="A", style=discord.ButtonStyle.primary)
    async def option_a(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.check_answer(interaction, "A")

    @discord.ui.button(label="B", style=discord.ButtonStyle.primary)
    async def option_b(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.check_answer(interaction, "B")

    @discord.ui.button(label="C", style=discord.ButtonStyle.primary)
    async def option_c(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.check_answer(interaction, "C")

    @discord.ui.button(label="D", style=discord.ButtonStyle.primary)
    async def option_d(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.check_answer(interaction, "D")

#QUESTIONS LIST
questions1 = [
    (
        "🧪 **Science Quiz – States of Matter**\n\n"
        "What state of matter has a fixed shape and volume?\n\n"
        "A. Liquid\n"
        "B. Gas\n"
        "C. Solid\n"
        "D. Plasma"
    ),
    (
        "🧪 **Science Quiz – States of Matter**\n\n"
        "When water vapor cools and turns into liquid water on a cold glass, what process is happening?\n"
        "A. Evaporation\n"
        "B. Freezing\n"
        "C. Condensation\n"
        "D. Sublimation"
    ),

    (    "🧪 **Science Quiz – States of Matter**\n\n"
        "Why do gases not have a fixed shape or volume?"
        "A. Their particles are tightly packed\n"
        "B. Their particles vibrate in place\n"
        "C. Their particles are far apart and move freely\n"
        "D. Their particles have strong attraction"
    ),

    ("🧪 **Science Quiz – States of Matter**\n\n"
    "What happens to particles when a substance is heated?\n"
    "A. They stop moving\n"
    "B. They disappear\n"
    "C. They move faster\n"
    "D. They become solid\n"
),
    ("🧪 **Science Quiz – States of Matter**\n\n"
    "Why does increasing temperature usually cause a substance to change from solid → liquid → gas?\n"
    "A. Particles shrink when heated\n"
    "B. Particles dissapear\n"
    "C. Particles gain energy and move faster\n"
    "D. The mass of the substance decreases"

    ),
]

questions2 = [("🧪 **Science Quiz – Atoms and elements**\n\n"
    "What is an atom?\n"
    "A. The largest particle of matter\n"
    "B. A type of molecule\n"
    "C. The smallest particle of an element that keeps its properties\n"
    "D. A chemical reaction"
),
("🧪 **Science Quiz – Atoms and elements**\n\n"
    "Which particles are found in the nucleus of an atom?\n"
"A. Electrons only\n"
"B. Protons only\n"
"C. Protons and neutrons\n"
"D. Neutrons and electrons"

),
("🧪 **Science Quiz – Atoms and elements**\n\n"
    "What are isotopes?\n"
"A. Atoms of different elements\n"
"B. Atoms with no neutrons\n"
"C. Atoms of the same element with different numbers of neutrons\n"
"D. Compounds made of two elements"
)
]

questions3 = [(),]

questions4 = [(),]

questions5 = [(),]

questions6 = [(),]

#QUSTIONS COMMAND

@bot.command(name ="states_quiz")
async def quiz(ctx):
    question = random.choice(questions1)

    view = QuizView()
    await ctx.send(question, view=view)

@bot.command(name ="atoms_quiz")
async def quiz(ctx):
    question = random.choice(questions2)

    view = QuizView()
    await ctx.send(question, view=view)

@bot.command(name ="element_quiz")
async def quiz(ctx):
    question = random.choice(questions1)

    view = QuizView()
    await ctx.send(question, view=view)

@bot.command(name ="cells_quiz")
async def quiz(ctx):
    question = random.choice(questions1)

    view = QuizView()
    await ctx.send(question, view=view)

@bot.command(name ="species_quiz")
async def quiz(ctx):
    question = random.choice(questions1)

    view = QuizView()
    await ctx.send(question, view=view)

@bot.command(name ="microorganisms_quiz")
async def quiz(ctx):
    question = random.choice(questions1)

    view = QuizView()
    await ctx.send(question, view=view)

bot.run(token)