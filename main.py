#!/usr/bin/env -S uv run --script

# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "pyttsx3",
# ]
# ///

"""pyttsx3 examples."""

import pyttsx3

engine = pyttsx3.init()  # object creation

# RATE
rate_input = input("Ingresa la velocidad de lectura (1-200) / Enter the reading speed (1-200): ")
rate = engine.getProperty("rate")  # getting details of current speaking rate
engine.setProperty("rate", int(rate_input))  # setting up new voice rate

# VOLUME
volume_input = input("Ingresa el volumen (0-1) / Enter the volume (0-1): ")
volume = engine.getProperty("volume")  # getting to know current volume level (min=0 and max=1)
engine.setProperty("volume", float(volume_input))  # setting up volume level  between 0 and 1

# VOICE
language = int(input("Selecciona el idioma/Select the language (0 para Español, 1 for English): "))

voices = engine.getProperty("voices")  # getting details of current voice
engine.setProperty("voice", voices[language].id)  # changing index, changes voices. 0 for spanish, 1 for english

if language == 0:
    intro = "Ingresa el texto a exponer:"
elif language == 1:
    intro = "Enter the text to be spoken:"

speech_text = input(intro)

engine.say(speech_text)
engine.runAndWait()
engine.stop()

# Saving Voice to a file
# On linux make sure that 'espeak' is installed
engine.save_to_file(speech_text, "test.mp3")
engine.runAndWait()