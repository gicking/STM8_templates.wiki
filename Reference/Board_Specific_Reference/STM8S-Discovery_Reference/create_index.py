#!/usr/bin/python3

'''
 List all *.md files beneath this script
'''

# required modules
import sys
import os
sys.path.insert(0,'../../../../STM8_templates/Tools')
import misc

# name of command index
filename = "Command-Index-STM8S-Discovery.md"

# find all commands below the current folder (='*.md' files starting inside a folder 'Commands') 
commands = []
for file in misc.listFiles('.',".md"):
  name = os.path.splitext(os.path.basename(file))[0]
  folder = os.path.split(os.path.dirname(file))[1]
  if folder == 'Commands':
    commands.append(os.path.splitext(os.path.basename(file))[0])

# sort alphabetically
commands.sort()

# create 
fp = open(filename, "w")
fp.write('\n\n')
for command in commands:
  fp.write('  - ['+command+"()]("+command+")\n")
fp.write('\n\n')
fp.flush()
fp.close()


# optional prompt for return, then close window
if False:
  if (sys.version_info.major == 3):
    input("\npress return to exit ... ")
  else:
    raw_input("\npress return to exit ... ")
  sys.stdout.write('\n\n')

