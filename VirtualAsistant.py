
### ### ### ### ### ### ### ### ###     Project 1 = Creating an AI Assistant 🤖🤖🤖    ### ### ### ### ### ### ### ### ###

'''
This is My Second Project , which is Made by using Python,
I have created an AI Assistant (zyra) ,which will help u in your Problems..
'''

## Import Required Libraries

import pyttsx3     # It is used for text-to-speech (TTS) conversion — meaning it can convert written text into spoken voice offline (no internet required).
import datetime    # It is used to Know the Current Exact 'Date' and The 'Time' , it follows the 24hrs Rule.
import speech_recognition as sr     # firstly install pyaudio from online(chrome) ,It is used to Take Input in the 🎤Voice format , 'sr = speech_recognition library'.
import wikipedia   # It is used to Do Research from 'Wikipedia website' on Question Asked by the user .
import webbrowser  # It is used to do Research from 'web-browser'


myName = 'Zyra'

engine = pyttsx3.init('sapi5')    # The 'pyttsx3.init()' is Basically used to create an engine object that you can use to make your computer speak.
                                  #'sapi5' stands for 'Speech Application Programming Interface 5', It is Microsoft's built-in TTS engine for Windows.
                                  # When you pass 'sapi5' to init(), you tell pyttsx3 to use Windows default voices.
    
voices = engine.getProperty('voices')  # In this we are checking which voices does our computer had as a Default . (output = EN_US_HIRA)
print(voices)       # (output = EN_US_HIRA) hira naam ki Aurat ka Voice ,hamare Virtual Asistant keliye hamne chuna hai

engine.setProperty('voice',voices[1].id)   # Here we are setting or Selecting which voice we want for our Assistant .
                                           # as voices[1] = hira's voice with US accent

def speak(audio) :              # Declaring and Defining Function for our Assistant Engine to Perform the Task .
    engine.say(audio)           # It will speak what the input is Provided by the user as the Arguments in the Function
    engine.runAndWait()         # It will stop after the Operation Gets Completed .

def wish():
    hour = datetime.datetime.now().hour     # It will store the Current Time(which hour is going)
    if hour>= 0 and hour<=12:
        speak("Good Morning , Mr.Soham")
    elif hour>12 and hour<=18:              # '.strip()' removes all leading and trailing spaces from the string as { " Hell" --> "Hell" }.
        speak("Good Afternoon , Mr.Soham")
    else:
        speak("Good Evening , Mr.Soham")

def hearMe():
    r = sr.Recognizer()     # This creates a Recognizer object from the speech_recognition (sr) library and This object can listen, understand, and recognize spoken audio.

    with sr.Microphone() as source:   # Opens the microphone as a Source from the sr library and starts listening, The with statement automatically handles starting/stopping the microphone.
        print('🎤 Ya , I am Listening...Go on')
        audio = r.listen(source)      # 'r.listen(source)' records the audio you speak until you stop talking and The recorded audio is stored in the variable 'audio'.
    try:
        print('Recognizing...')       # Here we are using Google's Speech Recognition API (free, built into the library) to convert the audio into text.
        query = r.recognize_google(audio, language='en-IN')    # The language='en-IN' specifies Indian English accent for better accuracy.
        print('You Said: ,', query)     # If the recognition is successful, it prints and returns the recognized text (stored in query).
        return query
    except Exception:                 # If something goes wrong (e.g., no internet, unclear speech, or silence), the function catches the error and returns 'None'.
        print('Please , can you repeat...')
        return 'None'
    print(query)
    return query

# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# for takin input in the form of the Speech and Responding it:

'''Every Python file has a built-in variable called '__name__'.
If you run the file directly (e.g., python VirtualAsistant.py), then:
__name__ == "__main__"
If the file is imported into another file (e.g., import VirtualAsistant), then:
__name__ == "myfile"

👉 This means:
Code inside if __name__ == "__main__": will run only when the file is executed directly, not when imported.
This is useful for separating “main program logic” from functions / reusable code.
'''

if __name__ == "__main__":   # explained right its above, ( Runs code only when script is executed directly )
    wish()   # First it will Wish me Good Morning,Afternoon,Evening ; Based on the time .
    speak('I Am Your Ai Assistant , Zyra , How Can i Help You.')   # It is input which we are passing as an Arguement to Upper Function ,It will get Spelled by our AI Assistant "Zyra"
    while True:
        query = hearMe().lower()       # it will convert the whole input given by user which is in the form of speech into a  lowercase to keep one Standard  through the sentence
        if 'wikipedia' in query:       # if the 'wikipedia' word is present in Input ,(eg. as someone asks for 'Elon Musk Wikipedia')
            speak('Searching on Wikipedia...')
            query = query.replace('wikipedia', '')   # It will replace the word wikipedia by '' , cause compiler may get confuse in between the wikipedia library and the word
            result = wikipedia.summary(query, sentences=3)   # It will provide or Generate a summary on the input topic
            speak('According to wikipedia..')
            print(result)          # It will print the result as researched info
            speak(result)          # It will speak it loudly
        elif 'google' in query:           # if the 'google' word is present in Input ,(eg. as someone asks for 'open google')
            webbrowser.open('www.google.com')     # it will open or jump to that web browser or that website DIRECTLY
        elif 'youtube' in query:          # if the 'youtube' word is present in Input ,(eg. as someone asks for 'open youtube')
            webbrowser.open('www.youtube.com')    # it will open or jump to that web browser or that website DIRECTLY
        elif 'whatsapp' in query:         # if the 'whatsapp' word is present in Input ,(eg. as someone asks for 'open whatsapp')
            webbrowser.open('www.whatsapp.com')   # it will open or jump to that web browser or that website DIRECTLY
        elif 'facebook' in query:         # if the 'facebook' word is present in Input ,(eg. as someone asks for 'open facebook')
            webbrowser.open('www.facebook.com')   # it will open or jump to that web browser or that website DIRECTLY
        elif 'instagram' in query:        # if the 'instagram' word is present in Input ,(eg. as someone asks for 'open instagram')
            webbrowser.open('www.instagram.com')  # it will open or jump to that web browser or that website DIRECTLY
        elif 'netflix' in query:          # if the 'netflix' word is present in Input ,(eg. as someone asks for 'open netflix')
            webbrowser.open('www.netflix.com')    # it will open or jump to that web browser or that website DIRECTLY
        elif 'linkedin' in query:         # if the 'linkedin' word is present in Input ,(eg. as someone asks for 'open linkedin')
            webbrowser.open('www.linkedin.com')   # it will open or jump to that web browser or that website DIRECTLY
        elif 'soham' in query:         # if the 'soham' word is present in Input ,(eg. as someone asks for 'who is soham')
            webbrowser.open('https://www.linkedin.com/in/soham-c-pawar/')   # it will open or jump to that web browser or that website DIRECTLY
        elif 'music' in query:        # if the 'music' word is present in Input ,(eg. as someone asks for 'play music')
            webbrowser.open('www.spotify.com')  # it will open or jump to that web browser or that website DIRECTLY
        elif 'game' in query:        # if the 'game' word is present in Input ,(eg. as someone asks for 'open game')
            webbrowser.open('www.poki.com')  # it will open or jump to that web browser or that website DIRECTLY
        elif 'chatgpt' in query:        # if the 'chatgpt' word is present in Input ,(eg. as someone asks for 'open chatgpt')
            webbrowser.open('www.chatgpt.com')  # it will open or jump to that web browser or that website DIRECTLY
        elif 'kit' in query:        # if the 'kit' word is present in Input ,(eg. as someone asks for 'open kit college website')
            webbrowser.open('https://www.kitcoek.in/')  # it will open or jump to that web browser or that website DIRECTLY
        else :
            search = 'https://www.google.com/search?q=' + query   # it will simply search the input on google, directly... (eg. elon musk -->  https://www.google.com/search?q=elon+musk)
            webbrowser.open(search)     # it will open the page directly..


#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# for just converting text input into a speech output (which Zyra will speak loudly):

'''
 'while True:' means the loop never ends on its own — it keeps running forever until you break it or stop the program.
This is perfect for voice assistants, servers, bots, etc. Where you want them to keep listening and responding continuously.
'''

# Here Below We are Creating while loop for , Repeatedly Speaking , by our AI Assistant until we stops him
option = print("Do you want to Hear Your InputText , From Zyra.. : Y or N")

if option == Y :
    while True:
        user_input = input("Enter what you want Zyra to say (type 'exit' to quit): ")
        if user_input.lower() == "exit":             # If want to stop him , just simply give input as "exit"
            speak("Goodbye Soham!")
            break
        elif user_input.strip() == "":               # '.strip()' removes all leading and trailing spaces from the string as { " Hell" --> "Hell" }.
            speak("You didn't type anything!")
            else:
                speak(user_input)                    # It will Spelled the input too.


#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------





