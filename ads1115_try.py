import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import adafruit_ads1x15
from adafruit_ads1x15.ads1x15 import Pin

# אתחול ערוץ I2C
i2c = busio.I2C(board.SCL, board.SDA) #0x48

# יצירת אובייקט ה-ADS
ads = ADS.ADS1115(i2c)

# הגדרת ערוץ הקריאה (A0)
chan = AnalogIn(ads, Pin.A0)
print(f"{'Value':>5} {'Voltage':>5}")

try:
    while True:
        # הדפסת הערך הדיגיטלי (0-32767) והמתח המחושב
        print(f"{chan.value:>5} {chan.voltage:>5.3f}V")
except KeyboardInterrupt:
    print("\nStopped by user")
