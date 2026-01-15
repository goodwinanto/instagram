# Instagram Not-Following-Back Checker

This script compares your Instagram/Threads following and followers data
and outputs a list of users who do not follow you back.

## Requirements
- Python 3
- Instagram data export (following.json, followers.json)

## How to use
1. Download your Instagram data
2. Place `following.json` and `followers.json` in the same folder
3. Run:

   python script.py

4. Check `not_following_back.txt`

## Notes
- Usernames are normalized to lowercase
- Works with standard Instagram and Threads export formats
