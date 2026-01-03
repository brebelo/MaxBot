import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
load_dotenv()


print("lancement du bot Max")
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())


@bot.event
async def on_ready():
    print("Max est pret pour l'aventure!")
    #synchroniser les commandes 
    try:
        synced = await bot.tree.sync()
        print(f"Commandes slash synchronisees : {len(synced)}")
    except Exception as e:
        print(e)




@bot.event
async def on_message(message):
    if message.content == 'Salut Max':
        channel = message.channel
        await channel.send("Comment tu vas ?")
    if message.content == 'test':
        channeltest = bot.get_channel(1456999759511421142)
        await channeltest.send("TestOK")

@bot.tree.command(name="youtube", description="afficher")
async def youtube(interaction: discord.Interaction):
    await interaction.response.send_message("Voici le lien : test_lien")

@bot.tree.command(name="test", description="Tester les embbeded")
async def test(interaction: discord.Interaction):
    embed = discord.Embed(
        title="test titre",
        description="description du truc",
        color=discord.Color.red()
    )
    embed.add_field(name="Python", value="Apprendre le python")
    embed.add_field(name="C", value="Apprendre le C")
    embed.set_footer(text="Pied de page")
    embed.set_image(url="https://static.cnews.fr/sites/default/files/2020_redaction/brok_5f3e9a4f4526b.jpg")
    await interaction.response.send_message(embed=embed)


bot.run(os.getenv('DISCORD_TOKEN'))

