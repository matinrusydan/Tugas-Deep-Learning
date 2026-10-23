# -*- coding: utf-8 -*-
"""
Helper script to install scs-telemetry.dll into Euro Truck Simulator 2 plugin directory.
"""
import os
import shutil

ETS2_BIN_PATH = r"D:\SteamLibrary\steamapps\common\Euro Truck Simulator 2\bin\win_x64"
SOURCE_DLL = os.path.abspath("telemetry/plugins/scs-telemetry.dll")

def install_plugin():
    if not os.path.exists(ETS2_BIN_PATH):
        print(f"[ERROR] ETS2 bin directory not found at: {ETS2_BIN_PATH}")
        return False
        
    plugins_dir = os.path.join(ETS2_BIN_PATH, "plugins")
    os.makedirs(plugins_dir, exist_ok=True)
    
    target_dll = os.path.join(plugins_dir, "scs-telemetry.dll")
    
    if not os.path.exists(SOURCE_DLL):
        print(f"[ERROR] Source plugin DLL not found at: {SOURCE_DLL}")
        return False
        
    shutil.copy2(SOURCE_DLL, target_dll)
    print(f"[SUCCESS] Installed scs-telemetry.dll to: {target_dll}")
    print(f"File size: {os.path.getsize(target_dll)} bytes")
    print("Now launch ETS2 via Steam. Upon startup, ETS2 will load the plugin and initialize Local\\SCSTelemetry.")
    return True

if __name__ == "__main__":
    install_plugin()
