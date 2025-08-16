from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.utils import platform
import schedule

# Android / Desktop TTS
if platform == "android":
    from jnius import autoclass
    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    TextToSpeech = autoclass('android.speech.tts.TextToSpeech')
    activity = PythonActivity.mActivity
else:
    import pyttsx3

def speak(text):
    if platform == "android":
        try:
            tts = TextToSpeech(activity, None)
            tts.speak(text, TextToSpeech.QUEUE_FLUSH, None, None)
        except Exception as e:
            print(f"TTS Error: {e}")
    else:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()

class ReminderApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        self.label = Label(text="Reminder App")
        self.water_btn = Button(text="Start Water Reminder")
        self.study_btn = Button(text="Start Study Reminder")

        self.water_btn.bind(on_press=self.start_water)
        self.study_btn.bind(on_press=self.start_study)

        layout.add_widget(self.label)
        layout.add_widget(self.water_btn)
        layout.add_widget(self.study_btn)

        # Start schedule loop once
        Clock.schedule_interval(self.check_schedule, 1)
        return layout

    def start_water(self, instance):
        schedule.every(1).minutes.do(self.water_reminder)
        self.water_btn.disabled = True  # disable after first click

    def start_study(self, instance):
        schedule.every().day.at("20:10").do(self.study_reminder)
        self.study_btn.disabled = True  # disable after first click

    def water_reminder(self):
        speak("Shubhangi, paani peene ka time ho gaya hai!")
        self.label.text = "Paani peelo!"

    def study_reminder(self):
        speak("Shubhangi, ab padhai ka time ho gaya hai!")
        self.label.text = "Padhai shuru karo!"

    def check_schedule(self, dt):
        schedule.run_pending()

    def on_pause(self):
        return True

if __name__ == '__main__':
    ReminderApp().run()
