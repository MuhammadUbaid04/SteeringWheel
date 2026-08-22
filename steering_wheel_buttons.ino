#define STEERING_PIN A0

#define RACE_BUTTON  D5   // W
#define BRAKE_BUTTON D2   // S

const int CENTER = 512;
const int DEAD_ZONE = 3;

void setup() {
  Serial.begin(9600);

  pinMode(RACE_BUTTON, INPUT_PULLUP);
  pinMode(BRAKE_BUTTON, INPUT_PULLUP);
}

void loop() {
  int adc = analogRead(STEERING_PIN);
  long steeringValue;

  if (adc >= CENTER - DEAD_ZONE &&
      adc <= CENTER + DEAD_ZONE) {
    steeringValue = 0;
  }
  else if (adc < CENTER) {
    steeringValue = map(
      adc, 0, CENTER - DEAD_ZONE,
      32767, 0
    );
  }
  else {
    steeringValue = map(
      adc, CENTER + DEAD_ZONE, 1023,
      0, -32767
    );
  }

  steeringValue = constrain(steeringValue, -32767, 32767);

  // LOW = pressed, HIGH = released
  int raceButton  = digitalRead(RACE_BUTTON);
  int brakeButton = digitalRead(BRAKE_BUTTON);

  // Format: steering,race,brake
  Serial.print(steeringValue);
  Serial.print(",");
  Serial.print(raceButton == LOW ? 1 : 0);
  Serial.print(",");
  Serial.println(brakeButton == LOW ? 1 : 0);

  delay(10);
}
