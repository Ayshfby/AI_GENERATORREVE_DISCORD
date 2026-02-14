import discord
from discord.ext import commands
from config import TOKEN
import os
from AIgeneratorpic import generate_picture

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Bot berhasil login sebagai {bot.user}')

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

@bot.command()
async def halo(ctx):
    await ctx.send(f"Halo {ctx.author.mention} 👋")

#jika user mengetik"!info" maka kode akan mengirimkan pesan, kode ini digunakan untuk memberi arahan ttg perintah yang ada
@bot.command(name="info")
async def info(ctx):
    await ctx.send(
        "Berikut adalah perintah yang dapat membantu kamu:\n\n"
        "!new_project - menambah proyek\n"
        "!projects - melihat semua proyek\n"
        "!update_projects - update proyek\n"
        "!skills - hubungkan skill\n"
        "!delete - hapus proyek\n"
    )
    
@bot.command()
async def gambar(ctx, *, prompt):
    await ctx.send("⏳ Membuat gambar...")

    filename = generate_picture (prompt)

    if filename is None:
        await ctx.send("⚠️ Prompt melanggar kebijakan.")
        return

    await ctx.send(file=discord.File(filename))
    os.remove(filename)

bot.run(TOKEN)