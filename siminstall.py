import sys 
import os
import subprocess

distro = os.name

print(distro)

match distro:
    case 'nt':
        subprocess.run(['winget','install','--dry-run','vscode'])
    case default:
        print("Not a supported OS")


