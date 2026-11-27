#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue - make.fun entry.

Copies the meme image to /output/meme.png.

Day 1: happily debugging for humans. Day 2: I quit.
The humans can debug themselves.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meme.png")


def main():
    assert os.path.exists(SRC), "meme.png missing from repo"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/meme.png")


if __name__ == "__main__":
    main()
