adb start-server # start adb

adb shell am broadcast -a com.oculus.vrpowermanager.prox_close # turn off prox sensor for testing
# adb shell am broadcast -a com.oculus.vrpowermanager.automation_disable