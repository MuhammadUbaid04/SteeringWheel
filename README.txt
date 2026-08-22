1. Install vJoy on Windows

Install vJoy.
ALSO INSTALL THIS BY USING CMD 
python -m pip uninstall pyvjoy -y
python -m pip install pyserial
python -m pip install --upgrade pyvjoystick pyserial

After installation:

Open Configure vJoy
Enable vJoy Device 1
Set Number of Axes = 1
Enable X Axis
Set buttons to 0
Click Apply

Then press:

Win + R

and enter:

joy.cpl

You should see vJoy Device.

2. Connect ESP8266

Your potentiometer:

Pot outer pin  → 3.3V
Pot other pin  → GND
Pot center     → A0

Connect the ESP8266 to your PC using USB.

Your ESP8266 should continuously send the steering value.

3. Install Python

On your PC, install Python 3 if you don't already have it.

Then open Command Prompt and run:

pip install pyvjoystick pyserial


4. Find your ESP8266 COM port


You need to change the Python code below to your actual COM port.

5. Python virtual steering-wheel program

Create a file called:

steering_wheel.py  ALSO CHANGE COM PORT RESPECTIVELY IN THIS FILE

6. Run it

Close the Arduino Serial Monitor first.

This is important because Python cannot normally open the COM port while Arduino Serial Monitor has it open.

Then run:

python steering_wheel.py


7. Test the virtual steering wheel

Press:

Win + R

then:

joy.cpl

Select:

vJoy Device → Properties → Test

You should see the X-axis moving when you turn your physical steering wheel.