input.onButtonPressed(Button.A, function () {
    logging = true
})
let logging = false
radio.setGroup(2)
logging = false
basic.showIcon(IconNames.Happy)
datalogger.setColumnTitles("activity")
datalogger.includeTimestamp(FlashLogTimeStampFormat.Seconds)
loops.everyInterval(1000, function () {
    if (logging) {
        if (ml.isDetected(ml.event.North)) {
            datalogger.log(datalogger.createCV("activity", 1))
            basic.showString("N")
            radio.sendNumber(1)
        } else if (ml.isDetected(ml.event.South)) {
            datalogger.log(datalogger.createCV("activity", 2))
            basic.showString("S")
            radio.sendNumber(2)
        } else if (ml.isDetected(ml.event.East)) {
            datalogger.log(datalogger.createCV("activity", 3))
            basic.showString("E")
            radio.sendNumber(3)
        } else if (ml.isDetected(ml.event.West)) {
            datalogger.log(datalogger.createCV("activity", 4))
            basic.showString("W")
            radio.sendNumber(4)
        }
    }
})
