# My Nativity

A silent Nativity scene for a three year old. Touch a figure to see it do something funny.
No ads, links or internet permission. Android 7.0 or later.

Touch the shepherd to follow him to a valley with his flock, two friends by a fire and a wolf.
Touch the signpost there to come back.

Each wise man takes his gift to the manger once. Touch the camel to get the gifts back.

![The scene](preview.png)

## Install
Copy `My-Nativity.apk` to the device, open it and allow installing from that source.
Use app pinning to keep little fingers in the app.

## Change it
- `gen.py` + `page.html` draw the scene into `assets/index.html` (run `python3 gen.py`)
- `assets/app.js` holds the stable animations
- `valley.py` draws the valley and `assets/valley.js` animates it, including the walk there and back
- `src/` is the small Android wrapper

## Build (Ubuntu 24.04)
    sudo apt install aapt apksigner zipalign dalvik-exchange android-sdk-platform-23 default-jdk-headless
    cd nativity && bash build.sh

`build.sh` signs with `key.jks`, creating one if it is missing. The key is not in the repo.
To install a new build over the supplied APK you need the original key; otherwise uninstall first.
