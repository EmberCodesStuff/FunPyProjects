# might not work 

from tkinter import *
import requests
from PIL import Image, ImageTk
import io

window = Tk()
window.title("Cloud Chaser (Weather App)")
window.configure(bg = "steelblue")
  
def Celcius(kelvin):
    return kelvin - 273.15

def findWeather():
    location = (prompt.get()).lower()
    api = "https://api.openweathermap.org/data/2.5/weather?q="+location+"&appid=cf68af6b1720ee2d0fb9db397e7632d2"
    response = requests.get(api)
    data = response.json() 
    if data.get("cod") == 200:
        main = data["main"]
        weather = data["weather"][0]  
        
        icon = weather["icon"]        
        imageLink = f"https://openweathermap.org/img/wn/{icon}@2x.png"

        temperature = round(Celcius(main["temp"]), 2)
        minTemperature = round(Celcius(main["temp_min"]), 2)
        maxTemperature = round(Celcius(main["temp_max"]), 2)
        pressure = main["pressure"]
        humidity = main["humidity"]
        
        try:
          imageResponse = requests.get(imageLink)
          imageResponse.raise_for_status()
          pilImage = Image.open(io.BytesIO(imageResponse.content))
          tkImage = ImageTk.PhotoImage(pilImage)
          if tkImage:
            image.configure(image = tkImage)
            image.image_ref = tkImage
          else:
            print("Image failed to load")
            window.destroy()
            
        except requests.exceptions.RequestException as e:
          print(f"Error fetching image from URL: {e}")
          window.destroy()
          
        details.configure(text = f"Temperature: {temperature}°C\nMinimum Temperature: {minTemperature}°C\nMaximum Temperature: {maxTemperature}°C\nPressure: {pressure} hPa\nHumidity: {humidity}%")
    else:
        errorMessage = data.get("message", "Unknown error occurred")
        prompt.configure(text = f"Error fetching weather for {location}: {errorMessage}")
        window.destroy()
        
    
title = Label(text = "Cloud Chaser (Weather App)",
              font = ("Helvetica",
                      25,
                      "bold"),
              width = 25,
              bg = "powderblue",
              fg = "steelblue")

promptText = Label(text = "Enter the name of a city",
                  font = ("Helvetica"),
                  anchor = "w",
                  fg = "powderblue",
                  bg = "steelblue")

prompt = Entry(font = ("Helvetica",
                       20),
               width = 72,
               bg = "powderblue",
               fg = "steelblue")

findWeatherButton = Button(text = "Find Weather",
                           font = ("Helvetica"),
                           width = 60,
                           bg = "powderblue",
                           fg = "steelblue",
                           command = findWeather)

details = Label(font = ("Helvetica",
                      16),
                width = 50,
                bg = "powderblue",
                fg = "steelblue")

image = Label(bg = "steelblue")

title.pack()

promptText.pack(anchor = "w", pady = 10)
prompt.pack(ipady = 10)
findWeatherButton.pack(pady = 10)

details.pack(ipady = 60)
image.pack(pady = 10)

window.geometry('495x535')
window.mainloop()
