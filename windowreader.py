

import win32gui
import win32process
import psutil


def get_active_window_info():
    try:
        hwnd = win32gui.GetForegroundWindow()
        window_title = win32gui.GetWindowText(hwnd)
        
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        process = psutil.Process(pid)
        app_name = process.name().replace(".exe", "").lower()

        if window_title:
            full_title = f"{app_name} | {window_title}"
        else:
            full_title = app_name
        
        return {
            "app_name": app_name,
            "window_title": window_title,
            "full_title": full_title
        }
    except Exception as e:
        return None


def get_current_app():
    
    info = get_active_window_info()
    return info["app_name"] if info else None


def get_current_title():
    
    info = get_active_window_info()
    return info["full_title"] if info else None
