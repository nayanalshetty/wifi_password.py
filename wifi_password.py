import subprocess

data=subprocess.check_output("netsh wlan show profiles", shell=True).decode(errors="ignore")

profile=[]
for line in data.split("\n"):
    if "All User Profile"in line:
        name=line.split(":",1)[1].strip()
        profile.append(name)
print("\nSaved WIFI Network and Password")
print("="*60)
print("Wi-Fi Name".ljust(30),"|Password")
print("-"*60)

for profile in profile:
    cmd=f'netsh wlan show profile name="{profile}" key=clear'
    result=subprocess.check_output(cmd,shell=True).decode(errors="ignore")

    password-"Not Found"
    for line in result.split("\n"):
        if "key content"in line:
            password=line.split(":",1)[1].strip()

            print(profile.ljust(30),"|",password)
print("\n Done")