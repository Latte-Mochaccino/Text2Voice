from discord.ext import commands
import discord
import requests
import pyttsx3
from googletrans import Translator

translator = Translator()

intents = discord.Intents.default()
intents.message_content = True

engine = pyttsx3.init() 

#$
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def encendido():

    print(f'Tu bot {bot.user} esta en linea')

@bot.command(description='Envía un mensaje de saludo')
async def saludo(ctx):
    """Sends a greeting message."""
    await ctx.send('Hola, qué tal?')

def get_weather(city:str):
    weather_url = f"https://wttr.in/{city}?format=%C"

    temperature_url = f"https://wttr.in/{city}?format=%t"

    response = requests.get(weather_url)

    temperature_response = requests.get(temperature_url)

    if response.status_code == 200 and temperature_response.status_code == 200:
        weather = response.text.strip()
        temperature = temperature_response.text.strip()
        return weather, temperature

    else:
        return "No se pudo obtener el clima en este momento."

def get_facts(type):
    fact_url = f"https://uselessfacts.jsph.pl/{type}.json"
    response = requests.get(fact_url)
    if response.status_code == 200:
        return response.json().get("text")
    else:
        return "No se pudo obtener un hecho interesante."

def speaking(text:str):

    engine.say(text)
    engine.runAndWait()

@bot.command(description='Obtiene el clima de una ciudad')
async def tell_weather(ctx, *, ciudad:str):
    weather, temperature = get_weather(ciudad)
    weather_sp = translator.translate(weather, src='en', dest='es').text
    await ctx.send(f"El clima en {ciudad} es: {weather_sp} con una temperatura de {temperature}")
    tell = speaking(f"El clima en {ciudad} es: {weather_sp} con una temperatura de {temperature}")

@bot.command(description='Obtiene el hecho interesante del día (today) o un hecho aleatorio (random)')
async def tell_fact(ctx, *, type:str):
    fact = get_facts(type)
    fact_sp = translator.translate(fact, src='en', dest='es').text
    await ctx.send(f"Hecho interesante: {fact_sp}")
    tell = speaking(f"Hecho interesante: {fact_sp}")


token = ""

bot.run(token)