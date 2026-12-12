#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Entry point for hosts that look for main.py.

The app itself is quiz_system.py; this file only starts it, so platforms that
expect a main.py (Railway, Render and others) find something to run.
"""
from quiz_system import main

if __name__ == "__main__":
    main()
