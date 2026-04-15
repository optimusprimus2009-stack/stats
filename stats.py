windows = ""
#ubuntu = "󰕈"
#suse = ""
#raspbian = "󰐿"
#mint = "󰣭"
macos = "󰀵"
#manjaro = ""
linux = "󰌽"
#gentoo = "󰣨"
#fedora = "󰣛"
#alpine = ""
#android = ""
#arch = "󰣇"
#centos = ""
#debian = "󰣚"
#redhat = "󱄛"

import distro, platform
os_type = platform.system()

if os_type == "Windows":
    print(windows)
    
elif os_type == "Linux":
    print(linux)

elif os_type == "Darwin":
    print(macos)

