import asyncio
import discord
from discord import app_commands
from otakugifs import OtakuGIFS
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('TOKEN')

gifs = OtakuGIFS()

REACTIONS = {
    "airkiss", "angrystare", "bite", "bleh", "blush", "brofist",
    "celebrate", "cheers", "clap", "confused", "cool", "cry",
    "cuddle", "dance", "drool", "evillaugh", "facepalm", "handhold",
    "happy", "headbang", "hug", "huh", "kiss", "laugh", "lick",
    "love", "mad", "nervous", "no", "nom", "nosebleed", "nuzzle",
    "nyah", "pat", "peek", "pinch", "poke", "pout", "punch",
    "roll", "run", "sad", "scared", "shout", "shrug", "shy",
    "sigh", "sip", "slap", "sleep", "slowclap", "smack", "smile",
    "smug", "sneeze", "sorry", "stare", "stop", "surprised",
    "sweat", "thumbsup", "tickle", "tired", "wave", "wink",
    "woah", "yawn", "yay", "yes",
}

EVENTS = [{"name": "Cocoa", "date": "January 16", "location": "Sugar Hill Starbucks", "details": "make your own website, get free hot cocoa!"}]


class don_bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


don = don_bot()


@don.event
async def on_ready():
    print(f'Onward Rocinante! Again and again until we reach that unreachable dream!')


@don.tree.command(name='gif', description='send a gif')
@app_commands.describe(reaction='type a reaction')
async def gif(interaction: discord.Interaction, reaction: str):
    reaction = reaction.lower().strip()

    if reaction not in REACTIONS:
        await interaction.response.send_message('Forgive me, noble friend, for my treasury of moving expressions holds no such reaction GIF to answer this moment!', ephemeral=True)
        return

    await interaction.response.defer()

    try:
        get_gif = getattr(gifs, reaction)
        gif_url = await asyncio.to_thread(get_gif, format='GIF')
        await interaction.followup.send(gif_url)
    except Exception:
        await interaction.followup.send("I am unable to bring forth a GIF for thee right now, though our resolve need not falter!", ephemeral=True)


@gif.autocomplete('reaction')
async def reaction_autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
    matches = [name for name in REACTIONS if current.lower() in name.lower()]

    return [app_commands.Choice(name=name, value=name) for name in sorted(matches)[:25]]


@don.tree.command(name='events', description='list upcoming cs club events')
async def events(interaction: discord.Interaction):
    if not EVENTS:
        await interaction.response.send_message("Alas, the calendar of destiny shows no forthcoming festivities or glorious ventures upon its pages!")
        return

    embed = discord.Embed(title="Upcoming", color=discord.Color.dark_red())

    for event in EVENTS:
        embed.add_field(
            name=f"{event['name']} -- {event['date']}",
            value=f"Location: {event['location']}\n{event['details']}",
            inline=False,
        )

    await interaction.response.send_message(embed=embed)


@don.tree.command(name='help', description='show bot commands')
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title='Dad Quixote',
        description='Behold! Laid out before thee is the grand codex of commands at thy disposal!',
        color=discord.Color.purple(),
    )

    embed.add_field(
        name='/gif reaction',
        value='Hark! Let us summon forth a wondrous anime GIF from the realms of animation!',
        inline=False,
    )

    embed.add_field(
        name='/events',
        value='Unveil the grand chronicle of upcoming events and forthcoming spectacles!',
        inline=False,
    )

    embed.add_field(
        name="/help",
        value="Reveals the full register of noble directives at thy disposal!",
        inline=False,
    )

    await interaction.response.send_message(embed=embed, ephemeral=True)

don.run(TOKEN)