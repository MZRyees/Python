import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("Your name is Muhammad Zaki Ryees and you are a studeent having some experience in python programming and you become a better prgrammer in future. Than you!")
engine.runAndWait()