# Chỉnh dự án Android vừa được tạo: khóa màn hình dọc + cho phép ký bản release bằng biến môi trường
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
if 'screenOrientation' not in s:
    s = s.replace('android:name=".MainActivity"', 'android:name=".MainActivity"\n            android:screenOrientation="portrait"', 1)
open(p, 'w', encoding='utf-8').write(s)

p = 'android/app/build.gradle'
s = open(p, encoding='utf-8').read()
marker = "    buildTypes {\n        release {\n"
if marker in s and 'KEYSTORE_FILE' not in s:
    s = s.replace(marker, """    signingConfigs {
        release {
            if (System.getenv("KEYSTORE_FILE")) {
                storeFile file(System.getenv("KEYSTORE_FILE"))
                storePassword System.getenv("KEYSTORE_PASSWORD")
                keyAlias System.getenv("KEY_ALIAS")
                keyPassword System.getenv("KEY_PASSWORD")
            }
        }
    }
    buildTypes {
        release {
            if (System.getenv("KEYSTORE_FILE")) {
                signingConfig signingConfigs.release
            }
""", 1)
    open(p, 'w', encoding='utf-8').write(s)
else:
    print('Bo qua phan ky release (khong tim thay vi tri chen)')
