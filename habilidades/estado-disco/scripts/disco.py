#!/usr/bin/env python3
import shutil
total, usado, libre = shutil.disk_usage("/")
print(f"Libre: {libre / 1e9:.0f} GB de {total / 1e9:.0f} GB ({usado / total:.0%} usado)")
