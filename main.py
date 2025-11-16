radio.set_group(2)
logging = False
basic.show_icon(IconNames.NO)
datalogger.set_column_titles("activity")
datalogger.include_timestamp(FlashLogTimeStampFormat.SECONDS)

def on_every_interval():
    if logging:
        if ml.is_detected(ml.event.north):
            datalogger.log(datalogger.create_cv("activity", 1))
            basic.show_leds("""
                . . # . .
                . # # # .
                # . # . #
                . . # . .
                . . # . .
                """)
            radio.send_number(1)
        elif ml.is_detected(ml.event.south):
            datalogger.log(datalogger.create_cv("activity", 2))
            basic.show_leds("""
                . . # . .
                . . # . .
                # . # . #
                . # # # .
                . . # . .
                """)
            radio.send_number(2)
        elif ml.is_detected(ml.event.east):
            datalogger.log(datalogger.create_cv("activity", 3))
            basic.show_leds("""
                . . # . .
                . . . # .
                # # # # #
                . . . # .
                . . # . .
                """)
            radio.send_number(3)
        elif ml.is_detected(ml.event.west):
            datalogger.log(datalogger.create_cv("activity", 4))
            basic.show_leds("""
                . . # . .
                . # . . .
                # # # # #
                . # . . .
                . . # . .
                """)
            radio.send_number(4)
loops.every_interval(1000, on_every_interval)
