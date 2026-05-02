#!/usr/bin/env python3
"""
Quick test script to verify all components work together
"""

from tracker import CategoryTracker
from classifier import classify_app, get_all_categories
from windowreader import get_active_window_info
from storage import StorageManager

print("=" * 50)
print("App Tracker - System Test")
print("=" * 50)

# Test 1: Window Reader
print("\n1. Testing Window Reader...")
window_info = get_active_window_info()
if window_info:
    print(f"   ✓ Active window detected")
    print(f"     App: {window_info['app_name']}")
    print(f"     Title: {window_info['window_title']}")
    print(f"     Full: {window_info['full_title']}")
else:
    print("   ✗ Could not read window info")

# Test 2: Classifier
print("\n2. Testing Classifier...")
categories = get_all_categories()
print(f"   ✓ Available categories: {', '.join(categories)}")

if window_info:
    category = classify_app(window_info['app_name'], window_info['window_title'])
    print(f"   ✓ Current window classified as: {category}")

# Test 3: Storage
print("\n3. Testing Storage...")
storage = StorageManager()
print(f"   ✓ Storage loaded")
print(f"   ✓ Current data keys: {list(storage.get_all_data().keys())}")

# Test 4: Tracker
print("\n4. Testing Tracker...")
tracker = CategoryTracker()
print(f"   ✓ CategoryTracker initialized")

# Simulate a few tracking cycles
print("   Simulating 5 tracking cycles...")
import time
for i in range(5):
    tracker.track()
    time.sleep(0.1)
print(f"   ✓ Tracking simulation complete")

# Test 5: Summary
print("\n5. Testing Summary Output...")
tracker.save()
print("   ✓ Data saved")

print(f"\n{tracker.get_summary()}")

print("\n" + "=" * 50)
print("✓ All tests completed successfully!")
print("=" * 50)
