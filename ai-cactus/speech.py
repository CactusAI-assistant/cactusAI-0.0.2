# Раскомментируйте ту часть кода которая подойдет для вашей ОС
# (расскомементируйте код после "КАКТУС 0.0.2 - РЕЧЬ НА ... Распознавание голоса + синтез речи")
# Так же заранее возьмите нужные зависимости (requirements_windows/mac) которые подойдут для вашей ОС ПК

# #    КАКТУС 0.0.2 - РЕЧЬ НА macOS и Linux
# #     Распознавание голоса + синтез речи

# import subprocess
# import speech_recognition as sr
# from config import SPEECH_LANGUAGE, LISTEN_TIMEOUT, LISTEN_PHRASE_LIMIT


# def speak(text: str) -> None:
#     """Произносит текст через встроенную команду macOS say."""
#     print(f"[Кактус]: {text}")
#     subprocess.run(["say", "-v", VOICE, text])


# def listen() -> str:
#     """
#     Слушает микрофон и возвращает распознанную строку (нижний регистр).
#     При ошибке возвращает пустую строку "".
#     """
#     recognizer = sr.Recognizer()
#     recognizer.pause_threshold = 0.8

#     with sr.Microphone() as source:
#         print("\n[Слушаю...]")
#         recognizer.adjust_for_ambient_noise(source, duration=0.5)

#         try:
#             audio = recognizer.listen(
#                 source,
#                 timeout=LISTEN_TIMEOUT,
#                 phrase_time_limit=LISTEN_PHRASE_LIMIT,
#             )
#             text = recognizer.recognize_google(audio, language=SPEECH_LANGUAGE)
#             print(f"[Ты]: {text}")
#             return text.lower().strip()

#         except sr.WaitTimeoutError:
#             print("[!] Тайм-аут - команда не услышана.")
#         except sr.UnknownValueError:
#             print("[!] Не удалось распознать речь.")
#         except sr.RequestError as e:
#             print(f"[!] Ошибка SR: {e}")
#             subprocess.run(["say", "-v", VOICE, "Ошибка подключения к сервису распознавания."])
#     return ""

# ---------------------------------------------------------

# #        КАКТУС 0.0.2 - РЕЧЬ НА WINDOWS
# #    Кроссплатформенный голос + распознавание

# import speech_recognition as sr
# import platform
# import asyncio
# import edge_tts
# import pygame
# import tempfile
# import os

# from config import SPEECH_LANGUAGE, LISTEN_TIMEOUT, LISTEN_PHRASE_LIMIT

# SYSTEM = platform.system()

# # Звуки голоса из пакета Pygame
# pygame.mixer.init()


# def speak(text: str) -> None:
#     print(f"[Кактус]: {text}")

#     if SYSTEM == "Windows":
#         asyncio.run(_speak_windows(text))

#     elif SYSTEM == "Darwin":
#         os.system(f'say "{text}"')

#     else:
#         os.system(f'espeak "{text}"')


# async def _speak_windows(text: str):
#     import time
#     voice = "ru-RU-DmitryNeural"

#     tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
#     path = tmp_file.name
#     tmp_file.close()

#     tts = edge_tts.Communicate(text, voice)
#     await tts.save(path)

#     pygame.mixer.music.load(path)
#     pygame.mixer.music.play()

#     while pygame.mixer.music.get_busy():
#         await asyncio.sleep(0.1)

#     time.sleep(0.2)

#     try:
#         os.remove(path)
#     except PermissionError:
#         pass


# def listen() -> str:
#     recognizer = sr.Recognizer()
#     recognizer.pause_threshold = 0.6
#     recognizer.non_speaking_duration = 0.4

#     with sr.Microphone() as source:
#         print("\n[Слушаю...]")
#         recognizer.adjust_for_ambient_noise(source, duration=0.5)

#         try:
#             audio = recognizer.listen(
#                 source,
#                 timeout=LISTEN_TIMEOUT,
#                 phrase_time_limit=LISTEN_PHRASE_LIMIT,
#             )

#             text = recognizer.recognize_google(audio, language=SPEECH_LANGUAGE)
#             print(f"[Ты]: {text}")
#             return text.lower().strip()

#         except sr.WaitTimeoutError:
#             print("[!] Тайм-аут")
#         except sr.UnknownValueError:
#             print("[!] Не понял речь")
#         except sr.RequestError as e:
#             print("[!] SR error:", e)
#             speak("Ошибка подключения к сервису распознавания")

#     return ""