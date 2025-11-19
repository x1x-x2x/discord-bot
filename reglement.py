# ========== IMPORTS ==========
import os
import discord
from discord.ext import commands

# ========== INTENTS & BOT ==========
intents = discord.Intents.default()
intents.message_content = True  # nécessaire pour lire le contenu des messages

bot = commands.Bot(command_prefix="!", intents=intents)


# ========== COMMANDE !reglement ==========
@bot.command()
async def reglement(ctx):
    embed = discord.Embed(
        title="RÈGLEMENT DU SERVEUR",
        description=(
            "1. Respect et politesse\n"
            "Soyez respectueux envers tous les membres. Les insultes, propos discriminatoires ou le harcèlement sont interdits.\n\n"
            "2. Pas de spam ni pub\n"
            "Le spam de messages, d’emojis ou de mentions est interdit.\n"
            "La publicité sans autorisation est strictement interdite.\n\n"
            "3. Canaux\n"
            "Respectez les thèmes des salons et postez au bon endroit.\n\n"
            "4. Contenus interdits\n"
            "Aucun contenu illégal, NSFW (18+), violent ou choquant ne sera toléré.\n\n"
            "5. Vie privée\n"
            "Ne partagez pas d’informations personnelles (adresse, numéro, etc.), ni celles des autres.\n\n"
            "6. Pseudos & avatars\n"
            "Pas de pseudos ni d’avatars offensants ou ressemblant à ceux du staff.\n\n"
            "7. Respect du staff\n"
            "Les décisions du staff doivent être respectées. Problème ? Contactez le staff en privé ou dans le salon dédié.\n\n"
            "8. Commandes\n"
            "Utilisez les commandes bots/giveaways uniquement dans les salons prévus.\n\n"
            "9. Vocal\n"
            "Pas de cris, ni de bruits gênants en vocal, respectez les autres utilisateurs.\n\n"
            "10. Sanctions\n"
            "Le non-respect du règlement entraîne des sanctions : avertissement, mute, kick, ban selon la gravité."
        ),
        color=discord.Color.blue()
    )
    embed.set_image(url="https://media.discordapp.net/attachments/1440068574168485918/1440086593410043994/c3e3b99e78106f79c2a8fb4cc6e1d18e.png?ex=691ce0a7&is=691b8f27&hm=acc82e9646123bbbc88c5aa65835190a7acdf5780c36c946662e432b5bbc3e7b&=&format=webp&quality=lossless")
    embed.set_footer(text="Merci de respecter ces règles pour le bien de tous !")

    await ctx.send(embed=embed)


# ========== COMMANDE !h (hiérarchie) ==========
@bot.command()
async def h(ctx):
    embed = discord.Embed(
        title="Hiérarchie du serveur",
        color=discord.Color.purple(),
        description=(
            "**------<Fondation>------**\n"
            "<@&1439008820218040462>\n\n"
            "**------<Gestion>------**\n"
            "<@&1440071182891225138> (Gère le serveur)\n"
            "<@&1440071233344372776> (Sécurise le serveur)\n\n"
            "**------<Support>------**\n"
            "<@&1440071133452828692> (Modère le serveur)\n"
            "<@&1440071155410014341> (Aide les membres)\n\n"
            "**------<Serveur>------**\n"
            "<@&1440079300303913021> (Niveau 50+)\n"
            "<@&1440079478310043728> (Niveau 20+)\n"
            "<@&1440078756604674078> (Niveau 10+)\n"
            "<@&1440071093783232643> (Membres du serveur)\n\n"
            "**------<Notifications>------**\n"
            "<@&1440071507589201980> (Ping Annonce)\n"
            "<@&1440071542443737272> (Ping Updates)\n"
            "<@&1440071578556694558> (Ping Giveaway)\n\n"
            "**------<Jeu>------**\n"
            "<@&1440359400140443819> (Joueur Valorant)\n"
            "<@&1440359555065188424> (Joueur School)\n"
            "<@&1440359969001050112> (Joueur Brawl Stars)"
        )
    )
    await ctx.send(embed=embed)


# ========== LANCEMENT DU BOT ==========
if __name__ == "__main__":
    TOKEN = os.getenv("DISCORD_TOKEN")  # le token vient d'une variable d'environnement
    if TOKEN is None:
        raise RuntimeError(
            "La variable d'environnement DISCORD_TOKEN n'est pas définie.\n"
            "Définis-la avant de lancer le bot."
        )
    bot.run(TOKEN)
