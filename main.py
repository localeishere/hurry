import subprocess
import sys
import os
import traceback

adb = 'adb' # adb path here
debug = False # disables device checks

clear = lambda: os.system('cls' if os.name == 'nt' else 'clear') # clear func

def main():
    clear()
    print('Hurry - Read the Readme\n')
    try:
        # check if adb is installed
        subprocess.run([adb,'version'])
        print('\n') # format for readability
    except FileNotFoundError:
        sys.exit(f'ADB was not found at path "{adb}". Verify that ADB was installed at https://developer.android.com/tools/releases/platform-tools')

    # start adb for later formatting
    try:
        subprocess.run([adb,'start-server'])
    except Exception as e:
        sys.exit('An error has occured while starting the ADB server. Error: ' + str(e))

    # check adb devices
    if not debug:
        devices = subprocess.run([adb,'devices'],capture_output=True,text=True).stdout.strip().splitlines()[1:]
        if len(devices) < 1:
            sys.exit('No ADB devices have been detected.')
        if len(devices) > 1:
            sys.exit('Multiple ADB devices appear to be connected. Devices: ' + str(devices))
        if 'unauthorized' in devices[0]:
            sys.exit('Device is unauthorized. Authorize the device in your headset.')
        print("\n".join(f"{s} ({st})" for s, st in (d.split() for d in devices if d.strip())))
    # start
    while True:
        try:
            hz = int(input('Enter the desired refresh rate for your Quest as an integer (make sure its supported in readme, fps = hz / swap): '))
            if hz < 72 or hz > 240:
                input('Refresh rate must be above 72hz, and up to 240hz. Press enter to continue..')
            swap = int(input('Enter the desired swapInterval (fps = hz / swap): '))
            if swap < 1 or swap > 21: # check valid swaps
                input('Swap must be over 1, and up to 21. Press enter to continue..')
            commands = [
                ["adb", "shell", "setprop", "debug.oculus.refreshRate", str(hz)],
                ["adb", "shell", "setprop", "debug.oculus.swapInterval", str(swap)],
                ["adb", "shell", "setprop", "debug.oculus.phaseSync", "1"],
                ["adb", "shell", "setprop", "debug.oculus.PhaseSyncAdditionalPadding", "100"],
                ["adb", "shell", "setprop", "debug.oculus.PhaseSyncDelayOverride", "100"],
                ["adb", "shell", "setprop", "debug.oculus.PredictionTime", "120"]]
            for i in commands:
                subprocess.run(i)
            print('Job finished! exiting..')
            sys.exit()
        except Exception:
            print('An error has occured while running the main program:\n' + traceback.format_exc()) # print the error if it ever occurs
            sys.exit(1)
if __name__ == '__main__':
    main()