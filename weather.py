import sys
import requests
import PyQt5.QtWidgets as qtw
import PyQt5.QtCore as qtc


class weather_app(qtw.QWidget):
    def __init__(self):
        super().__init__()
        self.city_name_textbox = qtw.QLineEdit(self)
        self.city_name_textbox.setObjectName("city_name_textbox")
        self.enter_city_name_pushbutton = qtw.QPushButton("Enter city name", self)
        self.enter_city_name_pushbutton.setObjectName("enter_city_name_pushbutton")
        self.celsius_radio_button = qtw.QRadioButton("Celsius", self)
        self.celsius_radio_button.setObjectName("celsius_radio_button")
        self.fahrenheit_radio_button = qtw.QRadioButton("Fahrenheit", self)
        self.fahrenheit_radio_button.setObjectName("fahrenheit_radio_button")
        self.city_label = qtw.QLabel(self)
        self.city_label.setObjectName("city_label")
        self.temperature_label = qtw.QLabel(self)
        self.temperature_label.setObjectName("temperature_label")
        self.humidity_label = qtw.QLabel("Humidity", self)
        self.humidity_label.setObjectName("humidity_label")
        self.humidity_label.hide()
        self.humidity_number_label = qtw.QLabel(self)
        self.humidity_number_label.setObjectName("humidity_number_label")
        self.pressure_label = qtw.QLabel("Pressure", self)
        self.pressure_label.setObjectName("pressure_label")
        self.pressure_label.hide()
        self.pressure_number_label = qtw.QLabel(self)
        self.pressure_number_label.setObjectName("pressure_number_label")
        self.wind_speed_label = qtw.QLabel("Wind speed", self)
        self.wind_speed_label.setObjectName("wind_speed_label")
        self.wind_speed_label.hide()
        self.wind_speed_number_label = qtw.QLabel(self)
        self.wind_speed_number_label.setObjectName("wind_speed_number_label")
        self.weather_emoji_label = qtw.QLabel(self)
        self.weather_emoji_label.setObjectName("weather_emoji_label")
        self.weather_description_label = qtw.QLabel(self)
        self.weather_description_label.setObjectName("weather_description_label")
        self.enter_city_name_pushbutton.clicked.connect(self.get_weather_data)
        self.city_name_textbox.returnPressed.connect(self.get_weather_data)
        self.initUI()
        

    def initUI(self):
    
        self.setGeometry(600,300,450,500)
        vbox = qtw.QVBoxLayout()
        other_stats_Hbox = qtw.QHBoxLayout()
        other_stats_number_Hbox = qtw.QHBoxLayout()
        enter_city_Hbox = qtw.QHBoxLayout()
        unit_Hbox = qtw.QHBoxLayout()
        enter_city_Hbox.addWidget(self.city_name_textbox, stretch=5)
        enter_city_Hbox.addWidget(self.enter_city_name_pushbutton, stretch=1)

        vbox.addLayout(enter_city_Hbox, stretch = 10)
        vbox.addLayout(unit_Hbox)
        vbox.addWidget(self.city_label, stretch = 1)
        vbox.addWidget(self.temperature_label, stretch = 1)
        vbox.addWidget(self.weather_emoji_label, stretch = 50)
        vbox.addLayout(other_stats_Hbox, stretch = 1)
        vbox.addLayout(other_stats_number_Hbox, stretch = 1)
        vbox.addWidget(self.weather_description_label, stretch = 10)

        other_stats_Hbox.addWidget(self.pressure_label)
        other_stats_Hbox.addWidget(self.wind_speed_label)
        other_stats_Hbox.addWidget(self.humidity_label)

        other_stats_number_Hbox.addWidget(self.pressure_number_label)
        other_stats_number_Hbox.addWidget(self.wind_speed_number_label)
        other_stats_number_Hbox.addWidget(self.humidity_number_label)

        unit_Hbox.addWidget(self.celsius_radio_button)
        unit_Hbox.addWidget(self.fahrenheit_radio_button)

 
        self.setLayout(vbox)

        self.city_label.setAlignment(qtc.Qt.AlignCenter)   
        self.temperature_label.setAlignment(qtc.Qt.AlignCenter)
        self.weather_emoji_label.setAlignment(qtc.Qt.AlignCenter)
        self.weather_description_label.setAlignment(qtc.Qt.AlignCenter)
        self.setStyleSheet("""
                           
        QLineEdit#city_name_textbox{
            font-size:30px;
            font-family:Georgia;
            font-style:italic;
                            }
                           
        QPushButton#enter_city_name_pushbutton{
            font-size:15px;
                           }
        QLabel#city_label{
            font-size:25px;
            font-family:Georgia;
            font-weight:bold;
            font-style:italic;
                           }
        QLabel#temperature_label{
            font-size:40px;
                           }
        QLabel#humidity_label{
            font-size:20px; 
                           }

        QLabel#humidity_number_label{
            font-size:20px; 
                           }
        
        QLabel#wind_speed_label{
            font-size:20px; 
                           }
                           
        QLabel#wind_speed_number_label{
            font-size:20px; 
                           }

        QLabel#pressure_label{
            font-size:20px; 
                           }


        QLabel#pressure_number_label{
            font-size:20px; 
                           }

        QLabel#weather_emoji_label{
            font-size:90px;
            font-family:Segoe UI emoji; 
                           }                   
        QLabel#weather_description_label{
            font-size:30px;
            font-weight:bold;                   
                           }
                
        QRadioButton#celsius_radio_button{
            font-size:15px;
                           }
                           
        QRadioButton#fahrenheit_radio_button{
            font-size:15px;
                    }                   
                           """)
        

    def get_weather_data(self):

        city_name = self.city_name_textbox.text()
        try:
            request = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid=a5664d6b3810d3d72cfdd123c04fb293")
            request.raise_for_status()
            data = request.json()
            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError:
            if request.status_code == 400:
                self.display_error(f"Error {request.status_code} Bad request")
            elif request.status_code == 401:
                self.display_error(f"Error {request.status_code} Unauthorized access")
            elif request.status_code == 402:
                self.display_error(f"Error {request.status_code} Payment Required")
            elif request.status_code == 403:
                self.display_error(f"Error {request.status_code} forbidden")
            elif request.status_code == 404:
                self.display_error(f"Error {request.status_code} Not found")
            elif request.status_code == 429:
                self.display_error(f"Error {request.status_code} Too many requests")
            elif request.status_code == 500:
                self.display_error(f"Error {request.status_code} Internal server Error")
            elif request.status_code == 502:
                self.display_error(f"Error {request.status_code} Bad Gateway")
            elif request.status_code == 503:
                self.display_error(f"Error {request.status_code} Service Unavailable")
            elif request.status_code == 504:
                self.display_error(f"Error {request.status_code} Gateway Timeout")
            else:
                self.display_error(f"Error {request.status_code}")
        except requests.exceptions.RequestException:
            self.display_error(f"An exception occured")



    def display_weather(self, data):
        if self.fahrenheit_radio_button.isChecked():
             temperature = f"{round((data["main"]["temp"] - 273.15) * 9 / 5 + 32)}°F"
        else:
            temperature = f"{round(data["main"]["temp"] - 273.15)}°C"

        description = data["weather"][0]["description"]
        wind_speed = round(data["wind"]["speed"])
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        city_name = data["name"]
        self.city_label.setText(city_name)
        self.temperature_label.setText(temperature)
        self.humidity_label.show()
        self.humidity_number_label.setText(f"{humidity}%")
        self.pressure_label.show()
        self.pressure_number_label.setText(f"{pressure} mb")
        self.wind_speed_label.show()
        self.wind_speed_number_label.setText(f"{wind_speed} km/h")
        self.weather_description_label.setText(description)
        self.weather_emoji_label.setText(self.get_weather_emoji(data["weather"][0]["id"]))
        

    def display_error(self, message):
        self.pressure_label.setText("")
        self.pressure_number_label.setText("")
        self.wind_speed_label.setText("")
        self.wind_speed_number_label.setText("")
        self.humidity_label.setText("")
        self.humidity_number_label.setText("")
        self.weather_description_label.setText("")
        self.city_label.setText("")
        self.temperature_label.setText(message)
        self.weather_emoji_label.setText("")


    @staticmethod
    def get_weather_emoji(weather_code = int):
        if 200 <= weather_code < 250:
            return "⛈️"
        elif 300 <= weather_code <350:
            return "💧"
        elif 500 <= weather_code < 550:
            return "🌧️"
        elif 600 <= weather_code < 650:
            return "🌨️"
        elif weather_code == 701 or weather_code == 721 or weather_code == 741:
            return "🌫️"
        elif weather_code == 701 or weather_code == 731 or weather_code == 751 or weather_code == 761 or weather_code == 771:
            return "💨"
        elif weather_code == 762:
            return "🌋"
        elif weather_code == 781:
            return "🌪️"
        elif weather_code == 800:
            return "☀️"
        else:
            return "☁️"


if __name__ == "__main__":
    app = qtw.QApplication(sys.argv)
    weather = weather_app()
    weather.show()
    sys.exit(app.exec_())
