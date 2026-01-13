import pyttsx3
engine=pyttsx3.init()
speed=int(input('Eneter a speed range btw 100-300'))
engine.setProperty('rate',speed)
engine.say('Hello Ajeet how are you')
engine.runAndWait()