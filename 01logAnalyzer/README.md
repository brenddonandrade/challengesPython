 # 1. The Log Analyzer (Focus: Strings, Files and Dictionaries)

This is an absolute classic in testing for Backend and DevOps. The goal is to read an unstructured text file and extract metrics. 

The Scenario: You have a server.log file with lines like: 2025-12-31 10:00:01 [INFO] User123 logged in from IP 192.168.1.1 2025-12-31 10:05:22 [ERROR] Database connection failed 

The Junior Challenge: 

Read the file line by line (without loading everything into RAM at once). 

Use RegEx (regular expressions) or string manipulation (split, strip) to separate date, log level (INFO/ERROR) and message. 

Count how many times each type of error appeared. 

Generate a final report in CSV or JSON. 

Why they ask for this: Tests whether you know how to deal with file I/O, whether you have mastered dictionaries (hash maps) for counting and whether you know how to clean dirty data.
