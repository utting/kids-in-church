set -e
AJ=$(ls /usr/lib/android-sdk/platforms/*/android.jar)
rm -rf out; mkdir -p out/classes
javac --release 8 -nowarn -cp $AJ -d out/classes src/au/family/nativity/Main.java
dalvik-exchange --dex --output=out/classes.dex out/classes
aapt package -f -0 arsc -M AndroidManifest.xml -S res -A assets -I $AJ -F out/u.apk
(cd out && aapt add u.apk classes.dex >/dev/null)
zipalign -f -p 4 out/u.apk out/a.apk
[ -f key.jks ] || keytool -genkeypair -keystore key.jks -storepass nativity -keypass nativity -alias k -keyalg RSA -keysize 2048 -validity 10000 -dname CN=Family
apksigner sign --ks key.jks --ks-pass pass:nativity --out My-Nativity.apk out/a.apk
