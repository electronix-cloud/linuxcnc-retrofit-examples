# Carousel ladder (not included)

**Example only, untested on hardware.** The ClassicLadder file `atc_carousel.clp` is not in this repo:
a carousel's motor, sensors and pocket count are different on every machine. This is what the ladder
has to do with the pins wired in `../hal/atc_example.hal`.

| Pin | Direction | Meaning |
|---|---|---|
| `classicladder.0.in-00` | in | Index request from the G-code (M64 P1) |
| `classicladder.0.in-01` | in | Carousel pocket pulse, one per pocket |
| `classicladder.0.in-02` | in | Carousel home sensor |
| `classicladder.0.s32in-00` | in | Target pocket number (from M68 E0) |
| `classicladder.0.out-00` | out | Carousel motor run |
| `classicladder.0.out-01` | out | In position (read by M66 P1) |

What it must do:

1. Know which pocket is at the change position: count pocket pulses from the home sensor.
2. On an index request, run the motor until the current pocket equals the target, then stop.
3. Set "in position" only while the request is on and the current pocket equals the target.
4. Never run the motor while the drawbar is released or the changer arm is out (add those inputs).
5. Stop the motor and drop "in position" if a pulse is missed or home is not seen within one turn.

The G-code waits up to 30 s for "in position" and aborts with a message if it does not come. Test the
ladder on its own, with the motor slowed down or disconnected, before it runs with the G-code.
