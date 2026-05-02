

import json
import os
from config import DATA_FILE


class StorageManager:
    def __init__(self, data_file=None):
        self.data_file = data_file or DATA_FILE
        self.data = self._load_data()
    
    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        if "categories" not in data and "apps" not in data:
                            return {"categories": data, "apps": {}}
                        return data if isinstance(data, dict) else {"categories": {}, "apps": {}}
            except (json.JSONDecodeError, IOError):
                return {"categories": {}, "apps": {}}
        return {"categories": {}, "apps": {}}
    
    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    def add_category_time(self, category, seconds):
        if "categories" not in self.data:
            self.data["categories"] = {}
        
        if category not in self.data["categories"]:
            self.data["categories"][category] = 0
        self.data["categories"][category] += seconds
    
    def add_app_time(self, app_name, seconds, full_title=""):
        if "apps" not in self.data:
            self.data["apps"] = {}
        
        if app_name not in self.data["apps"]:
            self.data["apps"][app_name] = {"total": 0, "activities": {}}
        
        if "activities" not in self.data["apps"][app_name]:
            self.data["apps"][app_name]["activities"] = {}
        
        self.data["apps"][app_name]["total"] += seconds
        
        if full_title:
            activity_key = full_title
            if activity_key not in self.data["apps"][app_name]["activities"]:
                self.data["apps"][app_name]["activities"][activity_key] = 0
            self.data["apps"][app_name]["activities"][activity_key] += seconds
    
    def get_category_time(self, category):
        if "categories" not in self.data:
            return 0
        return self.data["categories"].get(category, 0)
    
    def get_app_time(self, app_name):
        if "apps" not in self.data:
            return 0
        app_data = self.data["apps"].get(app_name, {})
        return app_data.get("total", 0) if isinstance(app_data, dict) else 0
    
    def get_all_categories(self):
        return self.data.get("categories", {}).copy()
    
    def get_all_apps(self):
        return self.data.get("apps", {}).copy()
    
    def reset_data(self):
        self.data = {"categories": {}, "apps": {}}
        self.save_data()
    
    def format_time(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours}h {minutes}m {secs}s"
    
    def get_summary(self):
        categories_data = self.get_all_categories()
        apps_data = self.get_all_apps()
        
        lines = []
        
        if categories_data:
            lines.append("\n" + "=" * 50)
            lines.append("CATEGORY USAGE SUMMARY")
            lines.append("=" * 50)
            
            sorted_categories = sorted(categories_data.items(), key=lambda x: x[1], reverse=True)
            total_category_time = sum(categories_data.values())
            
            for category, seconds in sorted_categories:
                percentage = (seconds / total_category_time * 100) if total_category_time > 0 else 0
                formatted_time = self.format_time(seconds)
                lines.append(f"{category.upper():15} {formatted_time:20} ({percentage:5.1f}%)")
            
            lines.append("-" * 50)
            lines.append(f"{'TOTAL':15} {self.format_time(total_category_time):20}")
        
        # App summary
        if apps_data:
            lines.append("\n" + "=" * 80)
            lines.append("APP USAGE SUMMARY (with details)")
            lines.append("=" * 80)
            
            sorted_apps = sorted(apps_data.items(), 
                               key=lambda x: x[1].get("total", 0) if isinstance(x[1], dict) else 0, 
                               reverse=True)
            
            total_app_time = sum(app.get("total", 0) if isinstance(app, dict) else 0 
                               for app in apps_data.values())
            
            for app_name, app_info in sorted_apps:
                if isinstance(app_info, dict):
                    app_time = app_info.get("total", 0)
                    activities = app_info.get("activities", {})
                else:
                    app_time = app_info
                    activities = {}
                
                percentage = (app_time / total_app_time * 100) if total_app_time > 0 else 0
                formatted_time = self.format_time(app_time)
                lines.append(f"\n{app_name.upper():20} {formatted_time:20} ({percentage:5.1f}%)")
                
                if activities:
                    sorted_activities = sorted(activities.items(), key=lambda x: x[1], reverse=True)
                    for activity, activity_time in sorted_activities:
                        activity_percentage = (activity_time / app_time * 100) if app_time > 0 else 0
                        activity_formatted = self.format_time(activity_time)
                        lines.append(f"  ├─ {activity:70} {activity_formatted:15} ({activity_percentage:5.1f}%)")
            
            lines.append("\n" + "-" * 80)
            lines.append(f"{'TOTAL':20} {self.format_time(total_app_time):20}")
        
        if not categories_data and not apps_data:
            return "No data available."
        
        return "\n".join(lines)
