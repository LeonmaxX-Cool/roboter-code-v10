def on_forever():
    led.plot(1, 2)
    basic.set_led_colors(0xff8000, 0xff0000, 0xff9da5)
basic.forever(on_forever)
