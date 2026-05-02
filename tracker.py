import time
from windowreader import get_active_window_info
from classifier import classify_app
from storage import StorageManager
from config import TRACK_INTERVAL, DEBUG, IGNORE_EMPTY_TITLES, MIN_TRACK_TIME

class CategoryTracker:
    def __init__(self):
        self.storage = StorageManager()
        self.last_app = None
        self.last_category = None
        self.start_time = time.time()
        self.last_app_info = None

    def track(self):
        window_info = get_active_window_info()
        
        if window_info is None:
            return
        
        app_name = window_info["app_name"]
        window_title = window_info["window_title"]
        full_title = window_info["full_title"]
        
        if IGNORE_EMPTY_TITLES and not window_title:
            return
        
        category = classify_app(app_name, window_title)
        
        if self.last_category is None:
            self.last_category = category
            self.last_app = app_name
            self.last_app_info = window_info
            self.start_time = time.time()
        
        elif self.last_category != category or self.last_app != app_name:
            duration = time.time() - self.start_time
            
            if duration >= MIN_TRACK_TIME:
                self.storage.add_category_time(self.last_category, duration)
                self.storage.add_app_time(self.last_app, duration, self.last_app_info.get('full_title', ''))
                
                if DEBUG:
                    print(f"Category: {self.last_category:15} App: {self.last_app:20} Time: {duration:7.2f}s")
            
            self.last_category = category
            self.last_app = app_name
            self.last_app_info = window_info
            self.start_time = time.time()
        
        else:
            self.last_app = app_name

    def save(self):
        if self.last_category is not None and self.last_app is not None:
            duration = time.time() - self.start_time
            if duration >= MIN_TRACK_TIME:
                self.storage.add_category_time(self.last_category, duration)
                self.storage.add_app_time(self.last_app, duration, self.last_app_info.get('full_title', ''))
        
        self.storage.save_data()

    def get_summary(self):
        return self.storage.get_summary()

    def reset(self):
        self.storage.reset_data()
        self.last_category = None
        self.last_app = None
        self.start_time = time.time()