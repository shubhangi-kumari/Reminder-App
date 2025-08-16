[app]
title = Reminder App
package.name = reminderapp
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.main = code
version = 1.0

# Dependencies
requirements = kivy, schedule, pyjnius, pyttsx3

# Android settings
android.permissions = INTERNET, RECORD_AUDIO
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a

# Debugging
log_level = 2
warn_on_root = 1
