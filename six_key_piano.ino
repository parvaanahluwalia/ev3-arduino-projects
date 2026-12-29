/*
  SIX-KEY PIANO
  Arduino Uno R4

  What it is about:
  Six touch sensors work as piano keys. Pressing a key plays a
  musical note on a buzzer.

  Pins:
    Keys   - 3, 2, 11, 10, 9, 8  (C, D, E, F, G, A)
    Buzzer - 6
*/

// ---------- 1. SETTINGS ----------
// The buzzer pin, how long each note plays (in milliseconds)
// and the number of keys.
const int BUZZER_PIN = 6;
const int NOTE_LENGTH = 250;
const int NUM_KEYS = 6;

// ---------- 2. KEYS AND NOTES ----------
// The two lists match up: the first pin plays the first note, and so on.
// The notes are frequencies in hertz, starting from middle C.
const int keyPins[NUM_KEYS] = {3, 2, 11, 10, 9, 8};
const int notes[NUM_KEYS] = {
  262,  // C
  294,  // D
  330,  // E
  349,  // F
  392,  // G
  440   // A
};

// ---------- 3. SETUP ----------
// Runs once at the start. INPUT_PULLUP keeps each key pin HIGH
// until the key is pressed.
void setup() {
  for (int i = 0; i < NUM_KEYS; i++) {
    pinMode(keyPins[i], INPUT_PULLUP);
  }
  pinMode(BUZZER_PIN, OUTPUT);
}

// ---------- 4. PLAYING THE NOTES ----------
// Repeats forever. It checks each key in turn, and if one is
// pressed (LOW), it plays the matching note.
void loop() {
  for (int i = 0; i < NUM_KEYS; i++) {
    if (digitalRead(keyPins[i]) == LOW) {
      tone(BUZZER_PIN, notes[i]);
      delay(NOTE_LENGTH);
      noTone(BUZZER_PIN);
    }
  }
}
